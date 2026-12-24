#!/usr/bin/env python3
"""Run this eval suite by the manual headless method.

`claude plugin eval` takes its cases only from below the plugin, and this directory
is kept outside it (evals/README.md, path A). This script runs the *same* case
files through plain `claude -p`, the method docs/trigger-eval-v0.3.0.md (commit 400af13) used by hand,
so the suite is reproducible today and produces a comparable record.

What it does and does not do:

  * It reads `<case>/prompt.md` and `<case>/graders/*.md` exactly as the CLI does.
  * It grades the mechanical grader types itself: `tool_used`, `regex`, `file_exists`.
  * It CANNOT grade `llm` or `baseline` graders -- those need a judge model. It records
    each one as `manual` and writes its rubric to `summary.md` in the results
    directory, for a human to score by hand.
  * Each run happens in a fresh temporary working directory, so `file_exists` and
    `target: files` mean the same thing they mean under the real runner.
  * A case whose `case.yaml` names a `context: scaffold_script:` gets that bash script
    run in the directory before the run, as `claude plugin eval --scaffold` does, so a
    case can hand the model real material: a repository to review, a report and its
    records. The report each spawned agent hands back is kept beside the last message.
  * With `--arm both` it runs each case twice, with and without `--plugin-dir`, which
    is the manual equivalent of `--ablation with-without`.
  * With `--crowd N` it also loads a generated filler plugin of N ordinary-looking
    skills. Claude Code gives the skill listing a budget (1% of the context window by
    default) and drops descriptions, least-used first (usage counts, decayed by
    recency), when it overflows; a clean eval environment rarely overflows, so a
    trigger that passes there can still lose its description on a machine with many
    skills. The crowd arm measures that. Usage counts live in the Claude config and
    headless runs update them too, so a fresh config dir also means no usage
    history, and the filler plugin is loaded first, so ties in the ranking do not
    favour this plugin. Each crowd run writes a --debug-file and the report records
    what the CLI logged: whether the listing went over budget, and which plugins
    loaded. A run that fails to start is reported as FAILED, never scored as "did
    not fire".
  * Every run gets a fresh, empty CLAUDE_CONFIG_DIR with the account's connectors
    off, so it loads this plugin and nothing else of the user's: no installed
    plugins, no CLAUDE.md, no mail, drive or document connector. --disallowedTools
    names tools and cannot do this: a run in the user's own config once wrote a
    document into the signed-in account through a connector. The sign-in is passed
    as CLAUDE_CODE_OAUTH_TOKEN (the current access token, or ANTHROPIC_API_KEY when
    set); the credentials file is never copied. `--own-config` turns this off. Each
    result records the connectors the session listed (`mcp_servers`).
    `--budget-fraction F` sets skillListingBudgetFraction for the run, to force an
    overflow regardless of the model's context window.

Usage:

    python3 evals/run-manual.py --case 'trigger-*' --runs 1
    python3 evals/run-manual.py --case 'behavior-deviation-log-*' --arm both
    python3 evals/run-manual.py --case 'trigger-*' --crowd 60 --budget-fraction 0.002
    python3 evals/run-manual.py --list

Stdlib only, Python 3.8+. No PyYAML: the frontmatter in this suite is deliberately
restricted to plain scalars, flow lists, and the one nested `focus:` mapping.
"""

import argparse
import fnmatch
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))

# The model and effort of a judging run, and the model that plays the user and judges.
with open(os.path.join(HERE, "engine.json"), encoding="utf-8") as _record:
    ENGINE = json.load(_record)

# A console that cannot encode a character (an old Windows code page) must not end
# a batch with an exception.
for _stream in (sys.stdout, sys.stderr):
    _reconfigure = getattr(_stream, "reconfigure", None)
    if _reconfigure is not None:
        try:
            _reconfigure(errors="replace")
        except ValueError:
            pass

# Everything `claude -p` might reach for that these cases do not grant. Passed to
# --disallowedTools so a case's allowed_tools list means the same thing it means
# under `claude plugin eval`.
DENYABLE = [
    "Bash", "Edit", "Write", "NotebookEdit", "WebFetch", "WebSearch",
    "Agent", "Task", "Workflow", "AskUserQuestion", "Artifact",
]


# --------------------------------------------------------------------------- io

def read(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def split_frontmatter(text, where):
    """Return (frontmatter dict, body). Mirrors the CLI's prose-.md reader."""
    text = text.lstrip("\ufeff")
    if not text.startswith("---"):
        return {}, text
    match = re.match(r"^---[ \t]*\n(.*?)\n---[ \t]*\n?", text, re.DOTALL)
    if not match:
        raise ValueError("%s: unterminated frontmatter" % where)
    return parse_frontmatter(match.group(1), where), text[match.end():]


def parse_frontmatter(block, where):
    """Minimal YAML subset: `key: scalar`, `key: [a, b]`, and one nested mapping."""
    out = {}
    pending = None
    for raw in block.split("\n"):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw[:1] in " \t":
            if pending is None:
                raise ValueError("%s: unexpected indented line %r" % (where, raw))
            key, _, value = raw.strip().partition(":")
            out[pending][key.strip()] = scalar(value.strip())
            continue
        key, sep, value = raw.partition(":")
        if not sep:
            raise ValueError("%s: not a key/value line: %r" % (where, raw))
        key, value = key.strip(), value.strip()
        if value == "":
            out[key] = {}
            pending = key
        else:
            out[key] = scalar(value)
            pending = None
    return out


def scalar(value):
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        if not inner:
            return []
        return [scalar(part.strip()) for part in inner.split(",")]
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    low = value.lower()
    if low in ("true", "false"):
        return low == "true"
    try:
        return int(value)
    except ValueError:
        pass
    try:
        return float(value)
    except ValueError:
        return value


# ------------------------------------------------------------------ case model

BODY_KEY = {"llm": "criteria", "baseline": "criteria", "regex": "pattern"}

# The legal `prompt.md` frontmatter keys, shared by the loader and `--verify` so a key
# the one accepts cannot be a traceback in the other.
TOP_KEYS = {"schema_version", "name", "description", "tags", "plugins", "runs",
            "expected_outcome"}
EXEC_KEYS = {"model", "max_turns", "timeout_seconds", "allowed_tools",
             "artifact_publish", "growthbook_overrides", "append_system_prompt", "env"}
# `case.yaml` keys this suite uses; the CLI reads the same file beside `prompt.md`.
CASE_YAML_KEYS = {"schema_version", "name", "expected_outcome", "context"}
CONTEXT_KEYS = {"scaffold_script"}


def load_case(case_dir):
    prompt_path = os.path.join(case_dir, "prompt.md")
    front, body = split_frontmatter(read(prompt_path), prompt_path)
    yaml_path = os.path.join(case_dir, "case.yaml")
    case_yaml = parse_frontmatter(read(yaml_path), yaml_path) if os.path.exists(yaml_path) else {}
    unknown = set(front) - TOP_KEYS - EXEC_KEYS
    if unknown:
        raise ValueError("%s: unknown frontmatter key(s) %s" % (prompt_path, sorted(unknown)))

    graders = []
    graders_dir = os.path.join(case_dir, "graders")
    for name in sorted(os.listdir(graders_dir)) if os.path.isdir(graders_dir) else []:
        if not name.endswith(".md"):
            continue
        path = os.path.join(graders_dir, name)
        gfront, gbody = split_frontmatter(read(path), path)
        if "type" not in gfront:
            raise ValueError('%s: frontmatter must include "type:"' % path)
        grader = dict(gfront)
        grader["name"] = name[:-3]
        key = BODY_KEY.get(grader["type"])
        if key and key not in grader and gbody.strip():
            grader[key] = gbody.strip()
        graders.append(grader)
    if not graders:
        raise ValueError("%s: no graders" % case_dir)

    return {
        "name": os.path.basename(case_dir),
        "dir": case_dir,
        "description": front.get("description", ""),
        "tags": front.get("tags", []),
        "prompt": body.strip(),
        "runs": int(front.get("runs", 3)),
        "max_turns": int(front.get("max_turns", 10)),
        "timeout_seconds": int(front.get("timeout_seconds", 300)),
        "allowed_tools": front.get("allowed_tools", []),
        "model": front.get("model"),
        "append_system_prompt": front.get("append_system_prompt"),
        "case_yaml": case_yaml,
        "scaffold_script": (case_yaml.get("context") or {}).get("scaffold_script")
        if isinstance(case_yaml.get("context"), dict) else None,
        "graders": graders,
    }


def discover(case_glob, tag):
    cases = []
    for entry in sorted(os.listdir(HERE)):
        case_dir = os.path.join(HERE, entry)
        if not os.path.isdir(case_dir) or entry in ("results", "mocks", "__pycache__"):
            continue
        if not os.path.exists(os.path.join(case_dir, "prompt.md")):
            continue
        if case_glob and not fnmatch.fnmatch(entry, case_glob):
            continue
        case = load_case(case_dir)
        if tag and tag not in case["tags"]:
            continue
        cases.append(case)
    return cases


def plugin_root():
    """Return the generated plugin beside the repository's evals/ directory."""
    root = os.path.join(os.path.dirname(HERE), "plugins", "unknowns")
    if os.path.isfile(os.path.join(root, ".claude-plugin", "plugin.json")):
        return root
    raise SystemExit("generated plugin not found at %s; run python3 tools/package.py" % root)


# ------------------------------------------------------------------- execution

def snapshot(root):
    seen = set()
    for base, dirs, files in os.walk(root):
        # a scaffolded repository's git internals are not output the run created
        dirs[:] = [name for name in dirs if name != ".git"]
        for name in files:
            seen.add(os.path.relpath(os.path.join(base, name), root).replace(os.sep, "/"))
    return seen


def run_scaffold(case, sandbox):
    """Run the case's scaffold script in the sandbox, as `claude plugin eval --scaffold` does."""
    if not case.get("scaffold_script"):
        return
    script = os.path.join(case["dir"], str(case["scaffold_script"]))
    bash = shutil.which("bash")
    if bash is None:
        raise SystemExit("%s: its scaffold script needs bash on PATH" % case["name"])
    proc = subprocess.run([bash, os.path.abspath(script)], cwd=sandbox,
                          capture_output=True, text=True)
    if proc.returncode != 0:
        raise SystemExit("%s: scaffold script failed (exit %d): %s"
                         % (case["name"], proc.returncode, proc.stderr.strip()[-500:]))


# Filler skills for --crowd: plausible, unrelated work, some sharing trigger words
# ("plan", "review", "test", "explain") with this plugin so the listing competes
# the way a real one does. Names are prefixed so they never collide.
CROWD_TOPICS = [
    ("sprint-plan", "Plan a sprint from a backlog: size tickets, pick a goal, and draft the sprint board. Use when the user says plan the sprint or sprint planning."),
    ("pr-review", "Review a pull request for style, naming and obvious bugs, and draft review comments. Use on review this PR or code review."),
    ("test-writer", "Write unit tests for a function or module using the project's test framework. Use when asked to add tests or improve coverage."),
    ("explain-code", "Explain what a piece of code does, line by line, for a newcomer. Use on explain this code or what does this do."),
    ("release-notes", "Draft release notes from merged pull requests and commit messages. Use on write release notes or changelog draft."),
    ("sql-helper", "Write or optimize SQL queries and explain query plans. Use when the user asks for a query, index advice or a slow query fix."),
    ("api-docs", "Generate API reference docs from route handlers and types. Use on document this API or generate API docs."),
    ("refactor", "Refactor code for readability without changing behavior: extract functions, rename, simplify. Use on refactor this or clean up."),
    ("bug-triage", "Triage a bug report: reproduce, find the likely module, and propose a fix plan. Use on triage this bug or investigate this issue."),
    ("dockerize", "Write a Dockerfile and compose file for the project. Use on containerize this app or add Docker."),
    ("ci-setup", "Set up a CI pipeline for lint, test and build. Use on add CI or set up GitHub Actions."),
    ("perf-profile", "Profile slow code paths and suggest optimizations. Use on this is slow, profile this, or performance review."),
    ("migration", "Plan and write a database migration with a rollback. Use on add a migration or change the schema."),
    ("security-scan", "Scan code for common security issues and explain each. Use on security review or check for vulnerabilities."),
    ("commit-msg", "Write a conventional commit message from the staged diff. Use on write a commit message."),
    ("onboarding", "Write an onboarding guide for a codebase: setup, architecture tour, first tasks. Use on onboarding doc or explain the codebase to a new hire."),
    ("design-doc", "Draft a design doc with context, goals, options and a recommendation. Use on write a design doc or RFC."),
    ("meeting-notes", "Turn a meeting transcript into notes with decisions and action items. Use on summarize this meeting."),
    ("regex-helper", "Write and explain a regular expression with test cases. Use on write a regex."),
    ("i18n", "Extract user-facing strings and set up translations. Use on internationalize or add translations."),
]


def crowd_plugin(count, into):
    """Write a throwaway plugin with `count` filler skills; returns its root."""
    root = os.path.join(into, "crowd-plugin")
    if os.path.isdir(root):
        # a reused --out must not keep fillers from an earlier, larger crowd
        shutil.rmtree(root)
    os.makedirs(os.path.join(root, ".claude-plugin"), exist_ok=True)
    with open(os.path.join(root, ".claude-plugin", "plugin.json"), "w",
              encoding="utf-8") as handle:
        json.dump({"name": CROWD_PLUGIN_NAME, "version": "0.0.0",
                   "description": "Filler skills for the crowded-listing eval arm."},
                  handle)
    for index in range(count):
        slug, text = CROWD_TOPICS[index % len(CROWD_TOPICS)]
        name = "crowd-%02d-%s" % (index, slug)
        folder = os.path.join(root, "skills", name)
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "SKILL.md"), "w", encoding="utf-8") as handle:
            handle.write("---\nname: %s\ndescription: %s\n---\n\n%s\n"
                         % (name, json.dumps(text), text))
    return root


LISTING_OVER = re.compile(
    r"Skill listing over budget: (\d+) skills, (\d+) chars > (\d+) budget")
LISTING_LINE = re.compile(r"Skill listing[^\n]*")
INLINE_PLUGIN = re.compile(r"Loaded inline plugin from path: (\S+)")
CROWD_PLUGIN_NAME = "evalcrowd"


def listing_report(debug_file):
    """What the CLI logged about the skill listing and the plugins it loaded."""
    try:
        text = read(debug_file)
    except OSError:
        return {"debug_log": False}
    over = LISTING_OVER.search(text)
    return {
        "debug_log": True,
        "over_budget": bool(over),
        "skills": int(over.group(1)) if over else None,
        "chars": int(over.group(2)) if over else None,
        "budget_chars": int(over.group(3)) if over else None,
        # the CLI's own lines about the listing, whole, as it wrote them
        "listing_lines": sorted(set(line.strip() for line in LISTING_LINE.findall(text))),
        # every plugin the CLI loaded, including synced or managed ones that still
        # load with an empty config dir (and this plugin and the filler plugin)
        "plugins_loaded": sorted(set(INLINE_PLUGIN.findall(text))),
    }


def crowd_loaded(listing):
    """True when the CLI logged the filler plugin as loaded. A crowd run without it
    did not test a crowded listing: on 2026-11-24 a relative --out left the filler
    path unresolved from the run's temporary cwd, and every run listed 28 skills."""
    return CROWD_PLUGIN_NAME in ((listing or {}).get("plugins_loaded") or [])


HANDBACK_STUB = re.compile(r'delivered to you as a message from "([0-9a-f]+)" \(its SubagentHandback call\)')


def handback_report(text, config_dir=None):
    """Return the report a spawned agent handed back, when the tool result is only a stub.

    Since Claude Code 2.1.31x an agent can hand its report back through a
    SubagentHandback call; the caller's tool result then only points at it. The
    report itself stays in the agent's transcript under the config dir's projects/.
    """
    match = HANDBACK_STUB.search(text or "")
    if not match:
        return text
    base = config_dir or os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(
        os.path.expanduser("~"), ".claude")
    pattern = os.path.join(base, "projects", "*", "*", "subagents",
                           "agent-%s.jsonl" % match.group(1))
    report = None
    for path in glob.glob(pattern):
        for line in read(path).splitlines():
            try:
                event = json.loads(line)
            except ValueError:
                continue
            message = event.get("message")
            if not isinstance(message, dict) or not isinstance(message.get("content"), list):
                continue
            for block in message["content"]:
                if (isinstance(block, dict) and block.get("type") == "tool_use"
                        and block.get("name") == "SubagentHandback"):
                    report = str((block.get("input") or {}).get("message") or "")
    return report if report else text


def sandbox_dir(prefix):
    """A fresh directory for a run's cwd, outside any `.claude` folder.

    Claude Code treats a path under a `.claude` folder as a sensitive location and refuses
    file writes there unless the user's own settings allow them, and some shells point
    TMP into `~/.claude`. In a fresh config a run in such a cwd cannot write at all, so
    every case that must create a file would fail for a reason that is not the skill's.
    """
    def under_claude(path):
        parts = os.path.normpath(os.path.abspath(path)).replace("\\", "/").lower().split("/")
        return ".claude" in parts

    base = tempfile.gettempdir()
    if under_claude(base):
        local = os.environ.get("LOCALAPPDATA")
        for candidate in ([os.path.join(local, "Temp")] if local else []) + [
                "/tmp", "/var/tmp", os.path.expanduser("~")]:
            if os.path.isdir(candidate) and not under_claude(candidate) \
                    and os.access(candidate, os.W_OK):
                base = candidate
                break
    return tempfile.mkdtemp(prefix=prefix, dir=base)


def login_token():
    """(access token, expiry in ms) of the signed-in account, read from the Claude config."""
    base = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(
        os.path.expanduser("~"), ".claude")
    try:
        with open(os.path.join(base, ".credentials.json"), encoding="utf-8") as handle:
            oauth = json.load(handle).get("claudeAiOauth") or {}
    except (OSError, ValueError, AttributeError):
        return None, None
    return oauth.get("accessToken") or None, oauth.get("expiresAt")


def isolated_env(config_dir):
    """Environment for a run that stays out of the signed-in account.

    A fresh config dir leaves out the user's installed plugins, their skills, hooks and
    CLAUDE.md, and ENABLE_CLAUDEAI_MCP_SERVERS=false leaves out the account's connectors
    (mail, drive, documents), which --disallowedTools does not name. The sign-in goes in
    as a token in the environment. The credentials file is never copied: a copy
    refreshes on its own and can end the main login.
    """
    env = {key: value for key, value in os.environ.items() if key != "CLAUDE_CONFIG_DIR"}
    token, _expires = login_token()
    env["CLAUDE_CONFIG_DIR"] = config_dir
    env["ENABLE_CLAUDEAI_MCP_SERVERS"] = "false"
    if token and not env.get("ANTHROPIC_API_KEY") and not env.get("CLAUDE_CODE_OAUTH_TOKEN"):
        env["CLAUDE_CODE_OAUTH_TOKEN"] = token
    return env


def check_sign_in():
    """Stop before the first isolated run when it could not sign in."""
    if os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("CLAUDE_CODE_OAUTH_TOKEN"):
        return
    token, expires = login_token()
    if not token:
        raise SystemExit("no sign-in for an isolated run: set ANTHROPIC_API_KEY or "
                         "CLAUDE_CODE_OAUTH_TOKEN, or pass --own-config")
    if expires:
        minutes = int((float(expires) / 1000 - time.time()) / 60)
        if minutes < 30:
            raise SystemExit("the login token expires in %d minute(s) and an isolated run "
                             "cannot refresh it: open a normal Claude Code session, then "
                             "run again" % minutes)
        print("sign-in token valid for %d more minute(s); a run that starts later "
              "fails to start" % minutes)


def parse_stream(stdout, config_dir=None):
    """Read a run's stream-json output.

    `last_message` is what graders read: the result event's text, or else the
    last assistant text. `reply_texts` keeps every text block of the reply
    itself, in order, leaving out text from inside a spawned agent, so a run
    that drafts a document and then sends a short note keeps its draft.
    """
    parsed = {"events": [], "tool_calls": [], "last_message": "", "reply_texts": [],
              "agent_reports": [], "model": None, "mcp_servers": None,
              "plugin_errors": None, "result_error": False}
    agent_ids = set()
    for line in stdout.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            event = json.loads(line)
        except ValueError:
            continue
        parsed["events"].append(event)
        if event.get("type") == "system" and isinstance(event.get("model"), str):
            parsed["model"] = event["model"]
        if event.get("type") == "system" and isinstance(event.get("mcp_servers"), list):
            # what the session could reach beyond its tools: [] in an isolated run
            parsed["mcp_servers"] = [str(server.get("name")) for server in event["mcp_servers"]
                                     if isinstance(server, dict)]
        if event.get("type") == "system" and isinstance(event.get("plugin_errors"), list):
            parsed["plugin_errors"] = event["plugin_errors"]
        if event.get("type") == "result" and event.get("is_error") is True:
            parsed["result_error"] = True
        if event.get("type") == "result" and isinstance(event.get("result"), str):
            parsed["last_message"] = event["result"]
        message = event.get("message")
        # Not every stream-json event carries a message object: some newer
        # CLI events put a plain string under "message". Skip those.
        if not isinstance(message, dict):
            continue
        for block in message.get("content", []) or []:
            if not isinstance(block, dict):
                continue
            if block.get("type") == "tool_use":
                parsed["tool_calls"].append({
                    "name": block.get("name", ""),
                    "input": block.get("input", {}),
                })
                if block.get("name") in ("Agent", "Task") and not event.get("parent_tool_use_id"):
                    agent_ids.add(block.get("id"))
            elif block.get("type") == "tool_result" and block.get("tool_use_id") in agent_ids:
                # what a spawned agent handed back, before the caller rewrote it
                content = block.get("content")
                if isinstance(content, list):
                    content = "\n".join(part.get("text", "") for part in content
                                        if isinstance(part, dict))
                parsed["agent_reports"].append(handback_report(str(content or ""), config_dir))
            elif block.get("type") == "text" and message.get("role") == "assistant":
                text = block.get("text", "")
                parsed["last_message"] = text or parsed["last_message"]
                if text.strip() and not event.get("parent_tool_use_id"):
                    parsed["reply_texts"].append(text)
    return parsed


def run_once(case, with_plugin, root, claude_bin, crowd_root=None, budget_fraction=None,
             own_config=False):
    sandbox = sandbox_dir("unknowns-eval-")
    isolated = bool(crowd_root) or not own_config
    config_dir = tempfile.mkdtemp(prefix="unknowns-eval-config-") if isolated else None
    try:
        run_scaffold(case, sandbox)
        before = snapshot(sandbox)
        cmd = [claude_bin, "-p", case["prompt"],
               "--output-format", "stream-json", "--verbose",
               "--max-turns", str(case["max_turns"])]
        if case["model"]:
            cmd += ["--model", case["model"]]
        if case.get("effort"):
            cmd += ["--effort", case["effort"]]
        if case["append_system_prompt"]:
            cmd += ["--append-system-prompt", case["append_system_prompt"]]
        if crowd_root:
            # first, so listing-order ties go to the fillers, not to this plugin
            cmd += ["--plugin-dir", crowd_root]
        if with_plugin:
            cmd += ["--plugin-dir", root]
        if budget_fraction is not None:
            cmd += ["--settings", json.dumps({"skillListingBudgetFraction": budget_fraction})]
        env = isolated_env(config_dir) if config_dir else dict(os.environ)
        debug_file = None
        if crowd_root:
            # the CLI's own word on the listing, instead of the model's report
            debug_file = os.path.join(config_dir, "eval-debug.log")
            cmd += ["--debug-file", debug_file]
        if case["allowed_tools"]:
            cmd += ["--allowedTools"] + list(case["allowed_tools"])
        denied = [tool for tool in DENYABLE if tool not in case["allowed_tools"]]
        if denied:
            cmd += ["--disallowedTools"] + denied

        started = time.time()
        timed_out = False
        try:
            # The CLI writes UTF-8 whatever the locale is; text=True alone would decode
            # it with the locale's encoding and fail on a Korean reply.
            proc = subprocess.run(cmd, cwd=sandbox, capture_output=True, encoding="utf-8",
                                  errors="replace", timeout=case["timeout_seconds"], env=env)
            stdout, stderr, code = proc.stdout, proc.stderr, proc.returncode
        except subprocess.TimeoutExpired:
            stdout, stderr, code = "", "timed out after %ds" % case["timeout_seconds"], -1
            timed_out = True

        parsed = parse_stream(stdout, config_dir)
        events, tool_calls = parsed["events"], parsed["tool_calls"]
        result_error = parsed["result_error"]

        listing = listing_report(debug_file) if debug_file else None
        # a run that could not start (no sign-in in a fresh config dir, a bad flag)
        # makes no tool calls either; it must not be scored as "did not fire". Its
        # message may still be text ("Not logged in"), so the message is not the test.
        failed = not timed_out and not tool_calls and (code != 0 or result_error)
        # a crowd run whose filler plugin did not load is void, not a trigger miss
        crowd_missing = bool(crowd_root) and not crowd_loaded(listing)
        failed = failed or crowd_missing

        created = sorted(snapshot(sandbox) - before)
        file_text = {}
        for rel in created:
            try:
                with open(os.path.join(sandbox, rel), encoding="utf-8") as handle:
                    file_text[rel] = handle.read()
            except (OSError, UnicodeDecodeError):
                file_text[rel] = ""

        return {
            "arm": ("with" if with_plugin else "without") + ("+crowd" if crowd_root else ""),
            "exit_code": code,
            "timed_out": timed_out,
            "failed": failed,
            "crowd_missing": crowd_missing,
            "listing": listing,
            "plugin_errors": parsed["plugin_errors"],
            "model": parsed["model"],
            "mcp_servers": parsed["mcp_servers"],
            "effort": case.get("effort"),
            "stderr": stderr[-2000:],
            "duration_seconds": round(time.time() - started, 1),
            "last_message": parsed["last_message"],
            "reply_texts": parsed["reply_texts"],
            "agent_reports": parsed["agent_reports"],
            "tool_calls": tool_calls,
            "files_created": created,
            "file_text": file_text,
            "trace": json.dumps(events, ensure_ascii=False),
        }
    finally:
        shutil.rmtree(sandbox, ignore_errors=True)
        if config_dir:
            shutil.rmtree(config_dir, ignore_errors=True)


# --------------------------------------------------------------------- grading

def flags_to_re(flags):
    out = 0
    for char in str(flags or ""):
        out |= {"i": re.I, "m": re.M, "s": re.S}.get(char, 0)
    return out


def target_text(target, run):
    if isinstance(target, dict):
        return run["file_text"].get(target.get("path", ""), "")
    if target == "trace":
        return run["trace"]
    if target == "files":
        return "\n".join(run["files_created"])
    return run["last_message"]


def glob_to_re(pattern):
    out, index = "^", 0
    while index < len(pattern):
        char = pattern[index]
        if char == "*":
            if pattern[index + 1:index + 2] == "*":
                if pattern[index + 2:index + 3] == "/":
                    out += "(?:.*/)?"
                    index += 3
                    continue
                out += ".*"
                index += 2
                continue
            out += "[^/]*"
        elif char == "?":
            out += "."
        elif char in ".+^${}()|[]\\":
            out += "\\" + char
        else:
            out += char
        index += 1
    return re.compile(out + "$")


def grade(grader, run):
    kind = grader["type"]
    if kind == "tool_used":
        wanted = grader["tool"]
        pattern = grader.get("input_match")
        count = 0
        for call in run["tool_calls"]:
            if call["name"] != wanted:
                continue
            if pattern and not re.search(str(pattern),
                                         json.dumps(call["input"], ensure_ascii=False)):
                continue
            count += 1
        low = int(grader.get("min", 1))
        high = grader.get("max")
        high = float("inf") if high is None else int(high)
        ok = low <= count <= high
        return ok, "%s called %dx (expected %s..%s)" % (
            wanted, count, low, "inf" if high == float("inf") else high)

    if kind == "regex":
        text = target_text(grader.get("target", "last_message"), run)
        found = re.findall(str(grader["pattern"]), text, flags_to_re(grader.get("flags")))
        mode = str(grader.get("match", "contains"))
        if mode == "contains":
            return bool(found), "found %d matches (expected >=1)" % len(found)
        if mode == "not_contains":
            return not found, "found %d matches (expected 0)" % len(found)
        if mode.startswith("count:"):
            want = int(mode.split(":", 1)[1])
            return len(found) == want, "found %d matches (expected %d)" % (len(found), want)
        return False, 'unknown match mode "%s"' % mode

    if kind == "file_exists":
        rx = glob_to_re(str(grader["path"]))
        present = any(rx.match(rel) for rel in run["files_created"])
        want = grader.get("exists", True)
        return present == want, "%s %s (expected %s)" % (
            grader["path"], "exists" if present else "missing",
            "present" if want else "absent")

    return None, "needs a judge model"


def is_display_only(grader):
    """`tool: Skill` with no `arm:` is reported but excluded from the score."""
    return grader["type"] == "tool_used" and grader.get("tool") == "Skill" \
        and "arm" not in grader


def score_run(case, run):
    if run.get("timed_out") or run.get("failed"):
        why = "run timed out" if run.get("timed_out") else (
            "run failed (exit %s): %s" % (run.get("exit_code"),
                                          (run.get("stderr") or "").strip()[-200:]))
        # A run that never finished produced no tool calls and no files. Grading it
        # would score every "did not fire" assertion as a pass and every "fired"
        # assertion as a fail — a measurement artifact indistinguishable from the
        # real result. Report it as an error instead.
        return {"graders": [{"name": g["name"], "type": g["type"],
                             "weight": float(g.get("weight", 1)),
                             "display_only": is_display_only(g), "passed": None,
                             "not_graded": True,
                             "criteria": g.get("criteria", ""),
                             "explanation": why + " — not graded"}
                            for g in case["graders"]],
                "mechanical_score": None, "manual_graders": 0,
                "timed_out": bool(run.get("timed_out")), "failed": bool(run.get("failed"))}
    results, earned, total, manual = [], 0.0, 0.0, 0
    for grader in case["graders"]:
        passed, why = grade(grader, run)
        display_only = is_display_only(grader)
        weight = float(grader.get("weight", 1))
        entry = {"name": grader["name"], "type": grader["type"], "weight": weight,
                 "display_only": display_only, "explanation": why}
        if passed is None:
            entry["passed"] = None
            entry["criteria"] = grader.get("criteria", "")
            manual += 1
        else:
            entry["passed"] = bool(passed)
            if not display_only:
                total += weight
                if passed:
                    earned += weight
        results.append(entry)
    return {"graders": results,
            "mechanical_score": (earned / total) if total else None,
            "manual_graders": manual}


# -------------------------------------------------------------------- verify

GRADER_KEYS = {
    "regex": {"type", "name", "target", "pattern", "flags", "match", "weight", "arm"},
    "tool_order": {"type", "name", "before", "after", "weight", "arm"},
    "tool_used": {"type", "name", "tool", "input_match", "min", "max", "weight", "arm"},
    "file_exists": {"type", "name", "path", "exists", "weight", "arm"},
    "llm": {"type", "name", "criteria", "focus", "weight", "arm"},
    "baseline": {"type", "name", "baseline_file", "criteria", "weight", "arm"},
}
DIR_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._@+-]*$")


def skill_descriptions(root):
    """The folded `description:` of every skill, straight off disk."""
    out = {}
    skills_dir = os.path.join(root, "skills")
    for name in sorted(os.listdir(skills_dir)) if os.path.isdir(skills_dir) else []:
        path = os.path.join(skills_dir, name, "SKILL.md")
        if not os.path.exists(path):
            continue
        match = re.match(r"^---\n(.*?)\n---\n", read(path), re.DOTALL)
        if not match:
            continue
        keep, inside = [], False
        for line in match.group(1).split("\n"):
            if line.startswith("description:"):
                inside = True
                continue
            if inside:
                if line[:1].strip():
                    break
                keep.append(line.strip())
        out[name] = " ".join(keep)
    return out


def verify(root):
    """Structural self-check. Costs nothing: no model is called."""
    problems = []
    descriptions = skill_descriptions(root)
    cases = discover(None, None)
    if not cases:
        problems.append("no cases found")

    for case in cases:
        name = case["name"]
        if not DIR_NAME.match(name):
            problems.append("%s: directory name is not a legal case slug" % name)
        front, _ = split_frontmatter(read(os.path.join(case["dir"], "prompt.md")), name)
        stray = set(front) - TOP_KEYS - EXEC_KEYS
        if stray:
            problems.append("%s: prompt.md has unknown key(s) %s" % (name, sorted(stray)))
        if not case["prompt"]:
            problems.append("%s: empty prompt" % name)
        if "TODO: describe what the agent should do" in case["prompt"]:
            problems.append("%s: prompt is still the blank init template" % name)
        if case["runs"] < 3:
            problems.append("%s: runs < 3 (the suite floor)" % name)
        if not [g for g in case["graders"] if not is_display_only(g)]:
            problems.append("%s: every grader is display-only; needs an outcome grader" % name)
        if os.path.exists(os.path.join(case["dir"], "case.yaml")):
            case_yaml = case["case_yaml"]
            stray = set(case_yaml) - CASE_YAML_KEYS
            if stray:
                problems.append("%s: case.yaml has unknown key(s) %s" % (name, sorted(stray)))
            if case_yaml.get("name") not in (None, name):
                problems.append("%s: case.yaml name %r is not the folder name"
                                % (name, case_yaml.get("name")))
            context = case_yaml.get("context")
            if context is not None and not isinstance(context, dict):
                problems.append("%s: case.yaml context must be a mapping" % name)
            elif context:
                stray = set(context) - CONTEXT_KEYS
                if stray:
                    problems.append("%s: case.yaml context has unknown key(s) %s"
                                    % (name, sorted(stray)))
        if case["scaffold_script"]:
            case_root = os.path.realpath(case["dir"])
            script = os.path.realpath(os.path.join(case["dir"], str(case["scaffold_script"])))
            if os.path.commonpath([case_root, script]) != case_root:
                problems.append("%s: scaffold script %r is outside the case"
                                % (name, case["scaffold_script"]))
            elif not os.path.isfile(script):
                problems.append("%s: scaffold script %r is missing"
                                % (name, case["scaffold_script"]))

        for grader in case["graders"]:
            label = "%s/%s" % (name, grader["name"])
            kind = grader["type"]
            if kind not in GRADER_KEYS:
                problems.append("%s: unknown grader type %r" % (label, kind))
                continue
            stray = set(grader) - GRADER_KEYS[kind]
            if stray:
                problems.append("%s: unknown key(s) %s" % (label, sorted(stray)))
            if kind == "regex":
                if not str(grader.get("pattern", "")).strip():
                    problems.append("%s: regex grader has no pattern" % label)
                else:
                    try:
                        re.compile(str(grader["pattern"]))
                    except re.error as err:
                        problems.append("%s: bad pattern (%s)" % (label, err))
                if not re.match(r"^[dgimsuvy]*$", str(grader.get("flags", ""))):
                    problems.append("%s: flags must be JS RegExp flags" % label)
            if kind in ("llm", "baseline") and not str(grader.get("criteria", "")).strip():
                problems.append("%s: rubric is empty" % label)
            if kind == "tool_used":
                if "tool" not in grader:
                    problems.append("%s: tool_used needs `tool:`" % label)
                if grader.get("input_match"):
                    try:
                        re.compile(str(grader["input_match"]))
                    except re.error as err:
                        problems.append("%s: bad input_match (%s)" % (label, err))

        match = re.match(r"^trigger-(en|ko)-(.+)$", name)
        if match:
            skill = match.group(2)
            if skill not in descriptions:
                problems.append("%s: no skills/%s/SKILL.md" % (name, skill))
                continue
            # The case names the one phrase it exercises, as `description: "... : '<phrase>'"`.
            # Reading it from there rather than scanning every quoted string in the skill
            # description keeps the check off the phrases a description quotes as ANTI-triggers.
            declared = re.search(r":\s*'([^']+)'\s*$", str(case["description"]).strip())
            if not declared:
                problems.append(
                    "%s: description must end with the trigger phrase the case "
                    "exercises, in the form: '<phrase>'" % name)
            else:
                phrase = declared.group(1)
                # English phrases must be quoted in the description: containment is
                # how they match. Korean phrases must NOT be — descriptions are
                # English-only as of 0.5.1, and these cases exist precisely to prove
                # the phrase still fires without being written there.
                if match.group(1) == "en":
                    quoted = re.findall(r'"([^"]+)"', descriptions[skill])
                    # Since 1.0.0 the word "unknowns" is quoted in the unknowns skill's
                    # description only: a function's case entered by the word goes through it.
                    if phrase.lower() == "unknowns" and "unknowns" in descriptions:
                        quoted = quoted + re.findall(r'"([^"]+)"', descriptions["unknowns"])
                    if phrase.lower() not in [q.lower() for q in quoted]:
                        problems.append(
                            "%s: phrase %r is no longer quoted in skills/%s/SKILL.md (%s)"
                            % (name, phrase, skill, " | ".join(quoted)))
                elif re.search(r"[가-힣]", descriptions[skill]):
                    problems.append(
                        "%s: skills/%s/SKILL.md carries Korean again — descriptions "
                        "are English-only, and this case's whole point is that the "
                        "phrase fires without it" % (name, skill))
                if phrase.lower() not in re.sub(r"\s+", " ", case["prompt"]).lower():
                    problems.append(
                        "%s: prompt no longer contains its declared phrase %r"
                        % (name, phrase))
            if not any(g["type"] == "tool_used"
                       and g.get("input_match") == "unknowns:" + skill
                       for g in case["graders"]):
                problems.append("%s: no trigger indicator for unknowns:%s" % (name, skill))

        if name.startswith("neg-") or "negative" in case["tags"]:
            # a guard on any tool (a skill or an agent), under any case name
            guards = [g for g in case["graders"] if g["type"] == "tool_used"
                      and ("arm" in g or g.get("max") == 0)]
            for guard in guards:
                if guard.get("min") != 0 or guard.get("max") != 0 or guard.get("arm") != "both":
                    problems.append("%s/%s: a must-NOT-fire guard needs min: 0, max: 0, "
                                    "arm: both" % (name, guard["name"]))

    for problem in problems:
        print("FAIL  " + problem)
    print("\n%d case(s), %d grader(s), %d problem(s)"
          % (len(cases), sum(len(c["graders"]) for c in cases), len(problems)))
    return 1 if problems else 0


# ------------------------------------------------------------------------ main

def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--case", help="glob over case directory names")
    parser.add_argument("--tag", help="only cases carrying this tag")
    parser.add_argument("--runs", type=int, help="override each case's runs")
    parser.add_argument("--timeout", type=int,
                        help="override each case's timeout_seconds; raise it when "
                             "running batches in parallel, since contention pushes "
                             "wall time up and a timeout is not a result")
    parser.add_argument("--arm", choices=["with", "without", "both"], default="with",
                        help="'both' is the manual equivalent of --ablation with-without")
    parser.add_argument("--plugin-dir", help="plugin root (default: repository plugins/unknowns/)")
    parser.add_argument("--crowd", type=int, default=0, metavar="N",
                        help="also load a generated plugin of N filler skills, to test "
                             "triggering when the skill listing overflows its budget; "
                             "each such run uses a fresh, empty CLAUDE_CONFIG_DIR")
    parser.add_argument("--budget-fraction", type=float, metavar="F",
                        help="skillListingBudgetFraction for the run (default budget is "
                             "0.01 of the context window); small values force overflow")
    parser.add_argument("--model", default=ENGINE["model"],
                        help="model under test when a case sets none (default: %(default)s, the model evals/engine.json records; 'default' leaves the CLI default)")
    parser.add_argument("--effort", default=ENGINE["effort"],
                        help="effort level of the model under test (default: %(default)s, the effort evals/engine.json records; 'default' leaves the CLI default)")
    parser.add_argument("--claude", default="claude", help="claude binary")
    parser.add_argument("--own-config", action="store_true",
                        help="run in your own Claude config instead of a fresh one: the account's connectors and your installed plugins are loaded and the run can use them")
    parser.add_argument("--out", help="results directory (default: evals/results/manual-<ts>)")
    parser.add_argument("--list", action="store_true", help="list matching cases and exit")
    parser.add_argument("--verify", action="store_true",
                        help="structural self-check only; calls no model, costs nothing")
    args = parser.parse_args()

    if args.verify:
        return verify(os.path.abspath(args.plugin_dir or plugin_root()))

    cases = discover(args.case, args.tag)
    if not cases:
        raise SystemExit("no cases matched")

    if args.list:
        for case in cases:
            print("%-46s runs=%d  %s" % (case["name"], case["runs"],
                                         ",".join(str(t) for t in case["tags"])))
        print("\n%d case(s)" % len(cases))
        return 0

    root = os.path.abspath(args.plugin_dir or plugin_root())
    if shutil.which(args.claude) is None and not os.path.exists(args.claude):
        raise SystemExit("claude binary not found: %s" % args.claude)
    # resolved, so an npm install on Windows (claude.cmd) is found by subprocess too
    claude_bin = shutil.which(args.claude) or args.claude

    # absolute, so the filler plugin written under it resolves from each run's temporary cwd
    out_dir = os.path.abspath(args.out or os.path.join(
        HERE, "results", "manual-" + time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())))
    os.makedirs(out_dir, exist_ok=True)

    arms = ["with", "without"] if args.arm == "both" else [args.arm]
    if args.crowd > 0 or not args.own_config:
        check_sign_in()
    crowd_root = None
    if args.crowd > 0:
        # kept beside the results, so a run can be re-created with the same crowd
        crowd_root = crowd_plugin(args.crowd, out_dir)
    report = {"method": "manual (claude -p, stream-json)",
              "plugin_dir": root, "arms": arms, "crowd_skills": args.crowd,
              "budget_fraction": args.budget_fraction,
              "isolated_config": bool(crowd_root) or not args.own_config,
              "effort": None if args.effort == "default" else args.effort,
              "model": None if args.model == "default" else args.model,
              "started_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
              "cases": []}

    def save_report():
        # after every run, so a batch that stops early keeps what it paid for
        # written beside the file and moved over it, so a stop mid-write keeps the last one
        target = os.path.join(out_dir, "manual-result.json")
        with open(target + ".part", "w", encoding="utf-8") as handle:
            json.dump(report, handle, ensure_ascii=False, indent=2)
        os.replace(target + ".part", target)

    for case in cases:
        if args.timeout:
            case["timeout_seconds"] = args.timeout
        case["effort"] = None if args.effort == "default" else args.effort
        if not case["model"] and args.model != "default":
            case["model"] = args.model
        runs = args.runs or case["runs"]
        print("\n=== %s (%d run(s) x %d arm(s))" % (case["name"], runs, len(arms)))
        entry = {"name": case["name"], "description": case["description"],
                 "tags": case["tags"], "runs": []}
        report["cases"].append(entry)
        for arm in arms:
            for index in range(runs):
                run = run_once(case, arm == "with", root, claude_bin, crowd_root,
                               args.budget_fraction, args.own_config)
                scored = score_run(case, run)
                run.pop("trace", None)
                run.update(scored)
                entry["runs"].append(run)
                save_report()
                shown = "TIMEOUT" if scored.get("timed_out") else "FAILED" if scored.get("failed") else (
                    "n/a" if scored["mechanical_score"] is None
                    else "%.2f" % scored["mechanical_score"])
                print("  [%-7s run %d] mechanical=%s  manual=%d  %ds"
                      % (arm, index + 1, shown, scored["manual_graders"],
                         run["duration_seconds"]))
                listing = run.get("listing")
                if listing:
                    print("      listing: %s%s" % (
                        ("over budget, %s skills, %s > %s chars"
                         % (listing["skills"], listing["chars"], listing["budget_chars"]))
                        if listing.get("over_budget") else
                        ("within budget" if listing.get("debug_log") else "no debug log"),
                        ("; plugins loaded: %s" % ", ".join(listing["plugins_loaded"]))
                        if listing.get("plugins_loaded") else ""))
                    if run.get("crowd_missing"):
                        print("      void: the filler plugin did not load")
                if run.get("plugin_errors"):
                    print("      plugin errors: %s" % json.dumps(run["plugin_errors"])[:300])
                for grader in scored["graders"]:
                    mark = "SKIP" if grader.get("not_graded") else \
                        {True: "PASS", False: "FAIL", None: "JUDGE"}[grader["passed"]]
                    note = " (display-only)" if grader["display_only"] else ""
                    print("      %-5s %-34s %s%s"
                          % (mark, grader["name"], grader["explanation"], note))

    save_report()

    lines = ["# Manual eval run", "",
             "- method: `claude -p` + stream-json (see evals/README.md)",
             "- plugin dir: `%s`" % os.path.relpath(root, os.path.dirname(HERE) or "."),
             "- arms: %s" % ", ".join(arms),
             "- config: %s" % (
                 "the user's own (connectors and installed plugins loaded)"
                 if args.own_config and not crowd_root
                 else "fresh CLAUDE_CONFIG_DIR per run, account connectors off"),
             "- crowd: %d filler skills%s" % (
                 args.crowd,
                 (", skillListingBudgetFraction %s" % args.budget_fraction)
                 if args.budget_fraction is not None else ""), "",
             "| case | arm | mechanical | graders needing a judge |",
             "|---|---|---|---|"]
    for case in report["cases"]:
        for run in case["runs"]:
            shown = ("TIMEOUT" if run.get("timed_out") else "FAILED" if run.get("failed")
                     else "n/a" if run["mechanical_score"] is None
                     else "%.2f" % run["mechanical_score"])
            listing = run.get("listing") or {}
            if listing.get("over_budget"):
                shown += " (listing over budget: %s skills)" % listing["skills"]
            lines.append("| %s | %s | %s | %d |"
                         % (case["name"], run["arm"], shown, run["manual_graders"]))
    lines += ["", "## Rubrics still to score by hand", ""]
    for case in report["cases"]:
        pending = [g for run in case["runs"] for g in run["graders"]
                   if g["passed"] is None and not g.get("not_graded")]
        for grader in {g["name"]: g for g in pending}.values():
            mark = " [weight 0: reported, not scored]" if grader.get("weight") == 0 else ""
            lines += ["### %s / %s%s" % (case["name"], grader["name"], mark), "",
                      grader.get("criteria", ""), ""]
    with open(os.path.join(out_dir, "summary.md"), "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")

    print("\nwrote %s" % out_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""The single-turn runner's scaffold: `case.yaml` names a script that lays input files into the run."""
import contextlib
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("run_manual", ROOT / "evals" / "run-manual.py")
rm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rm)

CAN_RUN_BASH = os.name != "nt" and shutil.which("bash") is not None


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


class RepositorySuiteTest(unittest.TestCase):
    def test_repository_cases_verify(self):
        # The structural check of the single-turn suite; no model is called.
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = rm.verify(str(ROOT / "plugins" / "unknowns"))
        self.assertEqual(code, 0, out.getvalue()[-2000:])
        self.assertEqual(len(rm.discover(None, None)), 133)

    def test_a_run_that_failed_is_marked_not_graded(self):
        case = rm.load_case(str(ROOT / "evals" / "trigger-en-quiz"))
        scored = rm.score_run(case, {"failed": True, "exit_code": 1, "stderr": "boom"})
        self.assertIsNone(scored["mechanical_score"])
        self.assertTrue(scored["graders"])
        for grader in scored["graders"]:
            self.assertIsNone(grader["passed"])
            self.assertTrue(grader["not_graded"], grader["name"])


FAKE_CLI = """#!/bin/sh
# Stands in for the CLI: a Korean reply as UTF-8, then failure from run $FAIL_FROM on.
n=$(cat "$COUNT_FILE" 2>/dev/null || echo 0); n=$((n + 1)); echo "$n" > "$COUNT_FILE"
if [ "$n" -ge "$FAIL_FROM" ]; then echo "boom" >&2; exit 1; fi
cat "$REPLY_FILE"
"""
REPLY = "\ud55c\uad6d\uc5b4 \ub2f5 \u2014 ok"


@unittest.skipUnless(CAN_RUN_BASH, "the fake CLI is a shell script")
class BatchSurvivesTest(unittest.TestCase):
    """A whole batch through main(), with a fake CLI: no model is called."""
    CASE = "behavior-blindspot-ends-with-improved-prompt"

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="batch-test-")
        self.fake = os.path.join(self.tmp, "claude")
        write(self.fake, FAKE_CLI)
        os.chmod(self.fake, 0o755)
        events = [{"type": "assistant", "message": {"content": [{"type": "text", "text": REPLY}]}},
                  {"type": "result", "result": REPLY, "total_cost_usd": 0}]
        with open(os.path.join(self.tmp, "reply.jsonl"), "w", encoding="utf-8", newline="\n") as handle:
            handle.write("".join(json.dumps(event, ensure_ascii=False) + "\n" for event in events))

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def batch(self, fail_from, runs):
        # A console and a locale that are not UTF-8: the prompt of CASE is ASCII, so the
        # only non-ASCII text is the reply read from the CLI and the dash this script prints.
        out = os.path.join(self.tmp, "out-%d" % fail_from)
        env = dict(os.environ, PYTHONIOENCODING="ascii", LC_ALL="C", PYTHONCOERCECLOCALE="0",
                   COUNT_FILE=os.path.join(self.tmp, "count-%d" % fail_from),
                   REPLY_FILE=os.path.join(self.tmp, "reply.jsonl"), FAIL_FROM=str(fail_from))
        env.pop("PYTHONUTF8", None)
        done = subprocess.run([sys.executable, "-X", "utf8=0", str(ROOT / "evals" / "run-manual.py"),
                               "--case", self.CASE, "--runs", str(runs), "--own-config",
                               "--claude", self.fake, "--out", out],
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
        return done, out

    def test_a_failed_run_does_not_cost_the_runs_before_it(self):
        prompt = (ROOT / "evals" / self.CASE / "prompt.md").read_bytes()
        prompt.decode("ascii")
        done, out = self.batch(fail_from=2, runs=2)
        self.assertEqual(done.returncode, 0, done.stderr.decode("utf-8", "replace")[-800:])
        with open(os.path.join(out, "manual-result.json"), encoding="utf-8") as handle:
            runs = json.load(handle)["cases"][0]["runs"]
        self.assertEqual(len(runs), 2)
        self.assertEqual(runs[0]["last_message"], REPLY)
        self.assertFalse(runs[0].get("failed"))
        self.assertTrue(runs[1]["failed"])
        self.assertIn(b"SKIP", done.stdout)
        self.assertFalse(os.path.exists(os.path.join(out, "manual-result.json.part")))

    def test_rubrics_of_runs_that_failed_are_not_listed_for_a_person(self):
        done, out = self.batch(fail_from=1, runs=1)
        self.assertEqual(done.returncode, 0, done.stderr.decode("utf-8", "replace")[-800:])
        with open(os.path.join(out, "summary.md"), encoding="utf-8") as handle:
            summary = handle.read()
        self.assertIn("## Rubrics still to score by hand", summary)
        self.assertNotIn("### ", summary)
        done, out = self.batch(fail_from=9, runs=1)
        with open(os.path.join(out, "summary.md"), encoding="utf-8") as handle:
            self.assertIn("### " + self.CASE, handle.read())


class ScaffoldTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="scaffold-test-")
        self.case_dir = os.path.join(self.tmp, "sample-case")
        self.sandbox = os.path.join(self.tmp, "sandbox")
        os.makedirs(self.sandbox)
        write(os.path.join(self.case_dir, "prompt.md"), "---\nruns: 3\n---\n\nReview this.\n")
        write(os.path.join(self.case_dir, "graders", "says-hi.md"), "---\ntype: regex\n---\n\nhi\n")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def case_yaml(self, text):
        write(os.path.join(self.case_dir, "case.yaml"), text)
        return rm.load_case(self.case_dir)

    def test_case_yaml_names_the_scaffold_script(self):
        case = self.case_yaml('schema_version: "1.1"\nname: sample-case\n'
                              'context:\n  scaffold_script: place-files.sh\n')
        self.assertEqual(case["scaffold_script"], "place-files.sh")

    def test_no_case_yaml_means_no_scaffold(self):
        case = rm.load_case(self.case_dir)
        self.assertIsNone(case["scaffold_script"])
        rm.run_scaffold(case, self.sandbox)
        self.assertEqual(rm.snapshot(self.sandbox), set())

    @unittest.skipUnless(CAN_RUN_BASH, "needs bash outside Windows")
    def test_scaffold_lays_files_and_git_history_into_the_sandbox(self):
        write(os.path.join(self.case_dir, "files", "a.txt"), "one\n")
        write(os.path.join(self.case_dir, "place-files.sh"),
              '#!/usr/bin/env bash\nset -eu\ncp -R "$(dirname "$0")/files/." .\n'
              'git init -q && git add -A\n'
              'git -c user.name=t -c user.email=t@example.invalid commit -qm base\n')
        case = self.case_yaml("context:\n  scaffold_script: place-files.sh\n")
        rm.run_scaffold(case, self.sandbox)
        self.assertTrue(os.path.isdir(os.path.join(self.sandbox, ".git")))
        # git internals are never reported as files the run created
        self.assertEqual(rm.snapshot(self.sandbox), {"a.txt"})

    @unittest.skipUnless(CAN_RUN_BASH, "needs bash outside Windows")
    def test_a_failing_scaffold_stops_the_run(self):
        write(os.path.join(self.case_dir, "place-files.sh"), "#!/usr/bin/env bash\nexit 3\n")
        case = self.case_yaml("context:\n  scaffold_script: place-files.sh\n")
        with self.assertRaises(SystemExit) as raised:
            rm.run_scaffold(case, self.sandbox)
        self.assertIn("scaffold script failed (exit 3)", str(raised.exception))

    def verify_problems(self):
        old = rm.HERE
        rm.HERE = self.tmp
        try:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rm.verify(str(ROOT / "plugins" / "unknowns"))
        finally:
            rm.HERE = old
        return [line for line in out.getvalue().splitlines() if line.startswith("FAIL")]

    def test_verify_flags_a_missing_script(self):
        self.case_yaml("context:\n  scaffold_script: nowhere.sh\n")
        problems = self.verify_problems()
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("scaffold script 'nowhere.sh' is missing", problems[0])

    def test_verify_flags_a_script_outside_the_case(self):
        write(os.path.join(self.tmp, "elsewhere.sh"), "true\n")
        self.case_yaml("context:\n  scaffold_script: ../elsewhere.sh\n")
        problems = self.verify_problems()
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("is outside the case", problems[0])

    def test_verify_flags_unknown_keys_and_a_wrong_name(self):
        self.case_yaml("name: other-case\nfixture: files\n")
        problems = "\n".join(self.verify_problems())
        self.assertIn("case.yaml has unknown key(s) ['fixture']", problems)
        self.assertIn("is not the folder name", problems)

    def test_verify_accepts_a_present_script(self):
        write(os.path.join(self.case_dir, "place-files.sh"), "true\n")
        self.case_yaml('schema_version: "1.1"\nname: sample-case\n'
                       'context:\n  scaffold_script: place-files.sh\n')
        self.assertEqual(self.verify_problems(), [])

    def test_prompt_md_rejects_a_fixture_key(self):
        # the CLI fails to load a case whose prompt.md carries a key it does not know
        write(os.path.join(self.case_dir, "prompt.md"), "---\nruns: 3\nfixture: files\n---\n\nx\n")
        with self.assertRaises(ValueError):
            rm.load_case(self.case_dir)

    @unittest.skipUnless(CAN_RUN_BASH, "needs an executable script outside Windows")
    def test_agent_reports_are_kept(self):
        # a stand-in for `claude -p`: the caller spawns an agent, whose own tool call and
        # result carry a parent id, and the agent's report comes back to the caller
        events = [
            {"type": "assistant", "message": {"role": "assistant", "content": [
                {"type": "tool_use", "id": "t1", "name": "Agent", "input": {"subagent_type": "r"}}]}},
            {"type": "user", "parent_tool_use_id": "t1", "message": {"role": "user", "content": [
                {"type": "tool_result", "tool_use_id": "t9", "content": "inner tool output"}]}},
            {"type": "user", "message": {"role": "user", "content": [
                {"type": "tool_result", "tool_use_id": "t1",
                 "content": [{"type": "text", "text": "criterion 3: missing"}]}]}},
            {"type": "result", "result": "summary for the user"},
        ]
        fake = os.path.join(self.tmp, "fake-claude")
        write(fake, "#!/bin/sh\ncat <<'EOF'\n%s\nEOF\n" % "\n".join(json.dumps(e) for e in events))
        os.chmod(fake, 0o755)
        run = rm.run_once(rm.load_case(self.case_dir), True, self.tmp, fake)
        self.assertEqual(run["agent_reports"], ["criterion 3: missing"])
        self.assertEqual(run["last_message"], "summary for the user")


if __name__ == "__main__":
    unittest.main()

"""The model and effort of a judging run are one record, evals/engine.json; no model is called."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EVALS = ROOT / "evals"
# runner -> how many of its options default to the record's model
RUNNERS = {"run-manual.py": 1, "run-multiturn.py": 3}
# documents that say which model and effort the texts target
TARGET_DOCS = ("AGENTS.md", ".claude/rules/skill-writing.md", "docs/skill-authoring-guide.md")


class EngineRecordTest(unittest.TestCase):
    def test_every_default_of_both_runners_follows_the_record(self):
        with tempfile.TemporaryDirectory(prefix="unknowns-engine-") as folder:
            record = {"model": "model-from-record", "effort": "effort-from-record"}
            (Path(folder) / "engine.json").write_text(json.dumps(record), encoding="utf-8")
            for runner, models in RUNNERS.items():
                shutil.copy(EVALS / runner, folder)
                shown = subprocess.run([sys.executable, str(Path(folder) / runner), "--help"],
                                       capture_output=True, text=True, encoding="utf-8", check=True,
                                       env={**os.environ, "COLUMNS": "500"}).stdout
                self.assertEqual(shown.count("default: model-from-record"), models, runner)
                self.assertEqual(shown.count("default: effort-from-record"), 1, runner)

    def test_no_runner_names_a_model_itself(self):
        for runner in RUNNERS:
            source = (EVALS / runner).read_text(encoding="utf-8")
            self.assertEqual(re.findall(r"claude-(?:opus|sonnet|haiku|fable|mythos)-[\d-]+", source), [], runner)

    def test_the_documents_name_the_target_the_record_holds(self):
        record = json.loads((EVALS / "engine.json").read_text(encoding="utf-8"))
        target = "%s at effort %s" % (record["model"], record["effort"])
        for name in TARGET_DOCS:
            self.assertIn(target, (ROOT / name).read_text(encoding="utf-8"), name)


if __name__ == "__main__":
    unittest.main()

"""Every script a person runs from a console must survive one that cannot encode its text.

An old Windows console (cp437, cp949) raises on a dash or an arrow unless the stream
replaces what it cannot encode. Of the four `--help` texts only the skill-zip helper's
holds a non-ASCII character, so for the other three this file checks that the setup is
in the source; tests/test_eval_scaffold.py runs a failed run-manual batch on an ASCII
console, and tests/test_multiturn_evals.py holds run-multiturn's messages to ASCII.
No model is called.
"""
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ("tools/package.py", "scripts/build-skill-zips.py",
           "evals/run-manual.py", "evals/run-multiturn.py")


class ConsoleTest(unittest.TestCase):
    def test_help_prints_on_an_ascii_console(self):
        env = dict(os.environ, PYTHONIOENCODING="ascii")
        env.pop("PYTHONUTF8", None)
        for script in SCRIPTS:
            with self.subTest(script=script):
                result = subprocess.run([sys.executable, str(ROOT / script), "--help"],
                                        capture_output=True, env=env)
                self.assertEqual(result.returncode, 0, result.stderr[-600:])

    def test_the_packager_is_ascii(self):
        # AGENTS.md: the packager's console messages are ASCII. The whole file is, which
        # is the simplest way to hold every message it can print.
        (ROOT / "tools" / "package.py").read_bytes().decode("ascii")

    def test_each_script_sets_replace_on_its_streams(self):
        for script in SCRIPTS:
            with self.subTest(script=script):
                text = (ROOT / script).read_text(encoding="utf-8")
                self.assertIn('reconfigure(errors="replace")', text)


if __name__ == "__main__":
    unittest.main()

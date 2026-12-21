"""run-manual.py keeps every text of the reply, not only the last one; no model is called."""
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("run_manual_stream", ROOT / "evals" / "run-manual.py")
MANUAL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MANUAL)


def stream(*events):
    return "\n".join(json.dumps(event) for event in events)


def text(value, parent=None):
    event = {"type": "assistant", "message": {"role": "assistant",
                                              "content": [{"type": "text", "text": value}]}}
    if parent:
        event["parent_tool_use_id"] = parent
    return event


class ReplyTextsTest(unittest.TestCase):
    def test_a_draft_followed_by_a_note_is_kept(self):
        # 2026-12-21: a buy-in run drafted its document, then sent a note about a
        # hung command; only the note reached manual-result.json.
        out = stream(
            {"type": "system", "subtype": "init", "model": "claude-opus-5-5", "mcp_servers": []},
            text("# Buy-in doc\n\nNobody else has checked them."),
            {"type": "assistant", "message": {"role": "assistant", "content": [
                {"type": "tool_use", "id": "agent-1", "name": "Agent", "input": {"prompt": "check"}}]}},
            text("a spawned agent's own words", parent="agent-1"),
            text("One housekeeping note: a command hung."),
            {"type": "result", "is_error": False, "result": "One housekeeping note: a command hung."},
        )
        parsed = MANUAL.parse_stream(out)
        self.assertEqual(parsed["last_message"], "One housekeeping note: a command hung.")
        self.assertEqual(parsed["reply_texts"], ["# Buy-in doc\n\nNobody else has checked them.",
                                                 "One housekeeping note: a command hung."])
        self.assertEqual(parsed["model"], "claude-opus-5-5")
        self.assertEqual([call["name"] for call in parsed["tool_calls"]], ["Agent"])

    def test_a_plain_string_message_is_skipped(self):
        parsed = MANUAL.parse_stream(stream({"type": "system", "message": "note"}, text("reply")))
        self.assertEqual(parsed["reply_texts"], ["reply"])
        self.assertEqual(parsed["last_message"], "reply")


if __name__ == "__main__":
    unittest.main()

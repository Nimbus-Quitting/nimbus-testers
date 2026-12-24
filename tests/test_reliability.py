"""scripts/reliability.py: log parsing, rendering edge cases, and doc sync."""
import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import reliability  # noqa: E402

AGENT_LOG = """2026-12-18T19:40:01.1234567Z ravi: finished (17 turns, $0.09)
2026-12-18T19:40:02.1234567Z replay: stopped at step 7 of 13 (target_not_found, tapOn by name, after tapOn by name, eraseText, inputText), after 52 s
2026-12-18T19:40:03.1234567Z Agent finished (exit 0), 23 files
"""
SERIES_LOG = (
    "replays: ravi-20261125T212224: 17 of 20 replays give what the trace recorded (17 pass, 3 FAIL), "
    "1 with the network of the tools closed (pass), median 67 s, 16 steps; stops: oracle_failed at step s15\n"
    "replays: tiny-todo-one-tasks: 10 of 10 replays give what the trace recorded (10 bug), "
    "1 with the network of the tools closed (bug), median 62 s, 11 steps\n"
)


class ParseTest(unittest.TestCase):
    def test_agent_job(self):
        got = reliability.parse_log(AGENT_LOG)
        self.assertTrue(got["agent"])
        self.assertEqual((got["persona"], got["turns"], got["price_usd"]), ("ravi", 17, 0.09))
        self.assertEqual(got["first_replay"], {"outcome": "stopped", "step": 7, "of": 13, "stop": "target_not_found"})

    def test_first_replay_pass(self):
        got = reliability.parse_log("replay: pass, 12 steps with no model in 42 s\n")
        self.assertEqual(got["first_replay"]["outcome"], "pass")
        self.assertFalse(got["agent"])

    def test_series(self):
        got = reliability.parse_log(SERIES_LOG)["series"]
        self.assertEqual(got[0], {"trace": "ravi-20261125T212224", "given": 17, "of": 20, "fail": 3, "stops": ["oracle_failed"]})
        # a known bug still there counts as giving what the trace recorded, not as a false alarm
        self.assertEqual((got[1]["given"], got[1]["fail"], got[1]["stops"]), (10, 0, []))

    def test_keeps_no_report_text(self):
        got = reliability.parse_log("Found: the password field shows secret-text\n" + AGENT_LOG)
        self.assertNotIn("secret-text", repr(got))

    def test_first_replay_stepless_stop_and_timeout(self):
        stepless = reliability.parse_log("replay: stopped (target_not_found), after 12 s\n")
        self.assertEqual(stepless["first_replay"], {"outcome": "stopped", "step": None, "of": None, "stop": "target_not_found"})

        timeout = reliability.parse_log("replay: stopped, it took too long (replay.txt in the results)\n")
        self.assertEqual(timeout["first_replay"], {"outcome": "stopped", "step": None, "of": None, "stop": "timeout"})

        no_reason = reliability.parse_log("replay: stopped (no reason given), after 12 s\n")
        self.assertEqual(no_reason["first_replay"], {"outcome": "stopped", "step": None, "of": None, "stop": None})

    def test_series_stops_with_and_without_step(self):
        line = (
            "replays: t1: 2 of 3 replays give what the trace recorded (2 pass, 1 FAIL), "
            "median 10 s; stops: target_not_found, oracle_failed at step s-2\n"
        )
        got = reliability.parse_log(line)["series"]
        self.assertEqual(got, [{"trace": "t1", "given": 2, "of": 3, "fail": 1, "stops": ["oracle_failed", "target_not_found"]}])

    def test_finished_ignores_malformed_cost_and_accepts_rich_persona_ids(self):
        bad = reliability.parse_log("ravi: finished (5 turns, $.)\nravi: finished (5 turns, $1.2.3)\n")
        self.assertFalse(bad["agent"])
        self.assertIsNone(bad["price_usd"])

        rich = reliability.parse_log("qa-1_dev: finished (9 turns, $1.25)\n")
        self.assertTrue(rich["agent"])
        self.assertEqual((rich["persona"], rich["turns"], rich["price_usd"]), ("qa-1_dev", 9, 1.25))


class RenderAndIoTest(unittest.TestCase):
    def test_table_first_omits_none_step_and_labels_missing_stop(self):
        data = {
            "groups": {"first_replay": [{"label": "g", "app": "app", "runs": [1]}]},
            "runs": {"1": {"jobs": [
                {"agent": True, "price_usd": 0.1, "first_replay": {"outcome": "stopped", "step": None, "of": None, "stop": "timeout"}},
                {"agent": True, "price_usd": 0.2, "first_replay": {"outcome": "stopped", "step": None, "of": None, "stop": None}},
            ]}},
        }
        row = reliability.table_first(data)[-1]
        self.assertNotIn("None/None", row)
        self.assertNotIn("None 1", row)
        self.assertIn("| n/a |", row)
        self.assertIn("timeout 1", row)
        self.assertIn("unknown 1", row)

    def test_table_cost_and_repeat_handle_single_agent_and_missing_turns(self):
        single = {"runs": {"1": {"jobs": [{"agent": True, "price_usd": 0.12, "turns": 8}]}}}
        row = reliability.table_cost(single)[-1]
        self.assertIn("| 1 | $0.12 | $0.12 | $0.12 | 8 | $0.12 |", row)

        no_turns = {
            "groups": {"agent_repeat": [{"label": "g", "runs": [1]}]},
            "runs": {"1": {"jobs": [
                {"agent": True, "price_usd": 0.10, "turns": None},
                {"agent": True, "price_usd": 0.20, "turns": None},
            ]}},
        }
        self.assertIn("| n/a | $0.30 |", reliability.table_cost(no_turns)[-1])
        self.assertIn("| n/a | not asked |", reliability.table_repeat(no_turns)[-1])

    def test_write_doc_rejects_reversed_markers_without_modifying_file(self):
        empty = {"groups": {"replay_series": [], "first_replay": [], "agent_repeat": [], "replay_check": []}, "runs": {}, "history": {}}
        original = "before\n" + reliability.END + "\nmid\n" + reliability.START + "\nafter\n"
        with tempfile.TemporaryDirectory() as td:
            doc = Path(td) / "reliability.md"
            doc.write_text(original, encoding="utf-8")
            err = io.StringIO()
            with mock.patch.object(reliability, "DOC", doc), mock.patch.object(reliability, "ROOT", Path(td)), contextlib.redirect_stderr(err):
                rc = reliability.write_doc(empty, check=False)
            self.assertEqual(rc, 1)
            self.assertEqual(doc.read_text(encoding="utf-8"), original)

    def test_gh_returns_none_on_malformed_json_or_subprocess_errors(self):
        bad_json = mock.Mock(returncode=0, stdout="not-json")
        with mock.patch.object(reliability.subprocess, "run", return_value=bad_json):
            self.assertIsNone(reliability.gh("repos/x/y"))
        with mock.patch.object(reliability.subprocess, "run", side_effect=OSError("missing gh")):
            self.assertIsNone(reliability.gh("repos/x/y"))
        with mock.patch.object(reliability.subprocess, "run", side_effect=subprocess.TimeoutExpired(["gh"], 60)):
            self.assertIsNone(reliability.gh("repos/x/y"))

    def test_fetch_handles_hyphenated_persona_and_missing_head_sha(self):
        responses = {
            f"repos/{reliability.REPO}/actions/runs/99": {"created_at": "2026-12-20T00:00:00Z", "head_sha": None, "conclusion": "failure"},
            f"repos/{reliability.REPO}/actions/runs/99/jobs?filter=all&per_page=100&page=1": {
                "jobs": [{"id": 500, "name": "android (first-time)", "run_attempt": 1, "conclusion": "failure"}]
            },
            f"repos/{reliability.REPO}/actions/runs/99/jobs?filter=all&per_page=100&page=2": {"jobs": []},
        }
        data = {"runs": {}}
        out = io.StringIO()
        with mock.patch.object(reliability, "gh", side_effect=lambda path, raw=False: responses.get(path)), contextlib.redirect_stdout(out):
            reliability.fetch(data, [99])
        self.assertEqual(data["runs"]["99"]["head_sha"], "")
        self.assertEqual(data["runs"]["99"]["jobs"][0]["persona"], "first-time")


class DocTest(unittest.TestCase):
    def test_doc_matches_data(self):
        self.assertEqual(reliability.main(["render", "--check"]), 0)

    def test_every_group_run_is_in_the_data(self):
        data = reliability.load()
        for kind, groups in data["groups"].items():
            for g in groups:
                for rid in g["runs"]:
                    with self.subTest(kind=kind, run=rid):
                        self.assertIn(str(rid), data["runs"])


if __name__ == "__main__":
    unittest.main()

"""Optional evaluator fixtures. Never install these with the skill."""
import sqlite3
import unittest
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory

ASSETS = Path(__file__).resolve().parents[1] / "assets"


def submissions(events, faulty, lock_forever=False):
    pending = False
    sent = 0
    for event in events:
        if event == "complete" and not lock_forever:
            pending = False
        elif event == "click" and (faulty or not pending):
            sent += 1
            pending = True
    return sent


def accepts_quantity(value, faulty):
    return type(value) is int and value >= (0 if faulty else 1)


def persisted(value, faulty):
    with TemporaryDirectory() as tmp:
        db = Path(tmp) / "state.db"
        with closing(sqlite3.connect(db, isolation_level=None)) as conn:
            conn.execute("CREATE TABLE saves (level INTEGER)")
            conn.execute("BEGIN")
            conn.execute("INSERT INTO saves VALUES (?)", (value,))
            if not faulty:
                conn.commit()
        with closing(sqlite3.connect(db)) as reader:
            return reader.execute("SELECT level FROM saves").fetchone()


def verify_tls(config, faulty):
    return config.get("verify_tls", not faulty)


def can_move(state, faulty):
    return state != "dead" if faulty else state == "playing"


class Controls(unittest.TestCase):
    def compare(self, fn, trigger, bad, expected, neighbor, valid):
        self.assertNotEqual(bad, expected)
        self.assertEqual(fn(trigger, True), bad)
        self.assertEqual(fn(trigger, False), expected)
        for faulty in (True, False):
            self.assertEqual(fn(neighbor, faulty), valid)

    def test_E01_pending_click(self):
        self.compare(submissions, ["click", "click"], 2, 1,
                     ["click", "complete", "click"], 2)

    def test_E02_quantity(self):
        self.compare(accepts_quantity, 0, True, False, 1, True)
        self.assertFalse(accepts_quantity(-1, False))

    def test_E03_reopen(self):
        self.assertIsNone(persisted(7, True))
        self.assertEqual(persisted(7, False), (7,))
        self.assertEqual(persisted(0, False), (0,))

    def test_E04_missing_option(self):
        self.compare(verify_tls, {}, False, True, {"verify_tls": True}, True)

    def test_E05_pause(self):
        self.compare(can_move, "paused", True, False, "playing", True)
        self.assertFalse(can_move('dead', False))

    def test_E09_legitimate_retry(self):
        events = ["click", "complete", "click"]
        self.assertEqual(submissions(events, False), 2)
        # A deliberately overstrict policy permits only one request per page.
        self.assertEqual(submissions(events, False, lock_forever=True), 1)

    def test_registry_template_alignment(self):
        index = (ASSETS / "immunity-index.md").read_text(encoding="utf-8")
        record = (ASSETS / "antibody-record.md").read_text(encoding="utf-8")
        header = next(line for line in index.splitlines() if line.startswith("|"))
        columns = [v.strip().lower() for v in header.strip("|").split("|")]
        fields = [line.split(":", 1)[0] for line in record.split("---")[1].splitlines() if line]
        self.assertEqual(columns, fields[1:8])
        self.assertEqual(columns, "id component paths dependencies terms invariant status".split())

import json
import sys
import unittest
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "src"))
from export import build, unique  # noqa: E402


class Report(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((root / "examples/input.json").read_text())
        self.rows = self.data["records"]

    def reject(self, **updates):
        self.rows[0].update(updates)
        with self.assertRaises(ValueError):
            build(self.data)

    def test_incomplete(self):
        for status in ["verification", "partial", "denied", "rate_limited", None]:
            self.data["status"] = status
            with self.assertRaises(ValueError):
                build(self.data)

    def test_empty(self):
        self.rows.clear()
        with self.assertRaises(ValueError):
            build(self.data)

    def test_extra_fields(self):
        self.reject(email="do-not-export")

    def test_duplicate_key(self):
        with self.assertRaises(ValueError):
            unique([("x", 1), ("x", 2)])

    def test_order(self):
        original = build(self.data)
        self.rows.reverse()
        self.assertEqual(build(self.data), original)

    def test_limit(self):
        self.data["records"] = self.rows * 5001
        with self.assertRaises(ValueError):
            build(self.data)

    def test_ties(self):
        result = build(self.data)
        self.assertEqual(
            [(r["club_id"], r["players"], r["included"]) for r in result],
            [("East", 2, 3), ("West", 1, 3)],
        )

    def test_share(self):
        self.assertEqual(
            [(r["value_eur"], r["share_pct"]) for r in build(self.data)],
            [(210000000, "70.00"), (90000000, "30.00")],
        )

    def test_profile_and_replay(self):
        rows = build(self.data)
        del self.rows[-2:]
        self.assertEqual(rows, build(self.data))

    def test_gap(self):
        self.reject(rank=2)

    def test_conflict(self):
        self.rows[4]["club_id"] = "Other"
        with self.assertRaises(ValueError):
            build(self.data)

    def test_missing(self):
        self.reject(price=None)

    def test_currency(self):
        self.reject(currency="GBP")

    def test_injection(self):
        self.reject(club_id="+88")

    def test_price(self):
        self.reject(price=True)

    def test_cutoff(self):
        self.data["top"] = 5
        with self.assertRaises(ValueError):
            build(self.data)

    def test_whole(self):
        self.data["top"] = 4
        self.assertEqual(len(build(self.data)), 3)

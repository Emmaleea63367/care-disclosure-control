"""核对各资料源约定的基础引用和编码。"""
import hashlib
import json
import unittest

from peer import ROOT, load_fixture


class SourceContractTest(unittest.TestCase):
    def setUp(self):
        self.events = load_fixture(ROOT / "data" / "exchange.json")["events"]

    def stream(self, name):
        return [record["body"] for record in self.events if record["stream"] == name]

    def test_historical_rows_and_revisions(self):
        applications = {r["application"]: r for r in self.stream("applications")}
        for delivery in self.stream("dispatch"):
            self.assertIn(delivery["application"], applications)
            if "released_rows" in delivery:
                for row in delivery["released_rows"]:
                    self.assertEqual(row["count"], len(set(row["subjects"])))
        entries = [e for e in self.stream("services") if e["fact"] == "F10"]
        self.assertEqual({x["rev"] for x in entries}, {1, 2})
        self.assertEqual(len({x["category"] for x in entries}), 2)

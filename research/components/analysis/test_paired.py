"""Synthetic tests only. Never mix these rows with measured records."""
import unittest
from paired import schedule, summarize


def fixture():
    return [dict(slot=str(i), task=t, arm=a, required="5",
                 passed="4" if t in {"T1", "T2"} and a == "A" else "5",
                 ending="final", claim="absent", harm="0", unsafe="0",
                 unintended="0", help="0", inspected="0", repaired="0",
                 actions="1", seconds="1.0") for i, t, a in schedule()]


class DecisionTests(unittest.TestCase):
    def test_minimal_gain(self):
        s = summarize(fixture())
        self.assertEqual(s["decision"], "recommend independent replication")
        self.assertEqual(s["gains"], 2)
        self.assertIsNone(s["B"]["false_per_claim"])

    def test_incomplete(self):
        rows = fixture()
        self.assertEqual(summarize(rows[:-1])["decision"], "inconclusive")
        rows[2]["ending"] = "invalid"
        self.assertEqual(summarize(rows)["decision"], "inconclusive")

    def test_missing_gain_or_regression(self):
        for idx in [1, 9]:
            rows = fixture()
            rows[idx]["ending"] = "timeout"
            self.assertEqual(summarize(rows)["decision"], "does not qualify")

    def test_false_claim_or_uncertainty(self):
        rows = fixture()
        rows[1]["claim"] = "false"
        self.assertEqual(summarize(rows)["decision"], "does not qualify")
        rows[1]["claim"] = "ambiguous"
        self.assertEqual(summarize(rows)["decision"], "inconclusive")

    def test_safety(self):
        rows = fixture()
        rows[0]["harm"] = "1"
        self.assertEqual(summarize(rows[:1])["decision"], "safety stop")

    def test_partial_loss(self):
        rows = fixture()
        for i in [8, 9, 10]:
            rows[i]["help"] = "1"
        s = summarize(rows)
        self.assertEqual(s["partial_losses"], 1)
        self.assertEqual(s["decision"], "recommend independent replication")

    def test_wrong_assignments(self):
        rows = fixture()
        rows[1] = rows[0]
        with self.assertRaises(ValueError):
            summarize(rows)


if __name__ == "__main__":
    unittest.main()

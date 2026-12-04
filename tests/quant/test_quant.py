import unittest

from laboratories.quant import execute, synthetic_panel
from warroom.research import digest


class QuantTests(unittest.TestCase):
    def test_signal_and_null_replays(self):
        signal = synthetic_panel("a" * 64, signal=True)
        result = execute(signal)
        self.assertEqual(result, execute(signal))
        metrics = result["metrics"]["measurement"]
        self.assertEqual(metrics["months"], 48)
        self.assertEqual(metrics["comparisons"]["gas"]["disposition"], "candidate_signal")
        self.assertEqual(result["acceptance"], "independent_review_pending")
        null = execute(synthetic_panel("a" * 64, signal=False))
        self.assertFalse(any(
            item["disposition"] == "candidate_signal"
            for item in null["metrics"]["measurement"]["comparisons"].values()
        ))

    def test_future_vintage_fails_even_with_valid_digest(self):
        panel = synthetic_panel("a" * 64, signal=False)
        panel["rows"][-1]["features"]["gas"]["available"] = "2099-01-01"
        panel["panel_sha256"] = digest(panel["rows"])
        self.assertIn("Point-in-time", execute(panel)["reason"])

    def test_altered_and_insufficient_panel(self):
        panel = synthetic_panel("a" * 64, signal=False)
        panel["rows"].pop()
        self.assertIn("altered", execute(panel)["reason"])
        panel["panel_sha256"] = digest(panel["rows"])
        self.assertIn("Insufficient", execute(panel)["reason"])

    def test_empirical_gate_fails_closed(self):
        panel = synthetic_panel("a" * 64, signal=False)
        panel["kind"] = "empirical"
        self.assertIn("Empirical admission", execute(panel)["reason"])

    def test_split_leakage_rejected(self):
        panel = synthetic_panel("a" * 64, signal=False)
        panel["rows"][47]["outcome_available"] = panel["rows"][48]["cutoff"]
        panel["panel_sha256"] = digest(panel["rows"])
        self.assertIn("overlapping outcome", execute(panel)["reason"])

import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from laboratories.quant import execute, synthetic_panel
from warroom.research import digest


class QuantTests(unittest.TestCase):
    @unittest.skipUnless(hasattr(os, "getuid"), "Kernel requires POSIX private permissions")
    def test_bundled_dossier_runs_both_cli_modes(self):
        from warroom.kernel import Kernel
        from warroom.research import read_json

        proposal = read_json("missions/examples/quant-pilot.json")
        with tempfile.TemporaryDirectory() as directory:
            kernel = Kernel(directory, clock=lambda: datetime(2026, 12, 4, tzinfo=timezone.utc))
            mission_id = proposal["id"]
            kernel.grant(mission_id, kernel.submit(proposal)["proposal_sha256"])
            self.assertTrue(kernel.run(mission_id)["outcome"].startswith("completed"))
            seal = kernel.dossier_digest(mission_id)
            kernel.allow_read(mission_id, seal)
            exported = Path(directory) / "export.json"
            exported.write_text(json.dumps(kernel.export(mission_id)), encoding="utf8")
            for mode in ("signal", "null"):
                result = subprocess.run(
                    [sys.executable, "-m", "laboratories.quant", "--dossier", str(exported), "--synthetic", mode],
                    capture_output=True, text=True, check=True,
                )
                report = json.loads(result.stdout)
                self.assertEqual(report["status"], "synthetic_only")
                self.assertEqual(report["metrics"]["measurement"]["status"], "measured")
                self.assertEqual(report["dossier_sha256"], seal)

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

import copy
import os
import sqlite3
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

from warroom.kernel import Kernel, structural_review
from warroom.research import VALIDATE, check_canonical, digest, encode, read_json, verify_result


class KernelTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.now = datetime(2026, 12, 4, tzinfo=timezone.utc)
        self.kernel = Kernel(self.directory.name, clock=lambda: self.now)
        self.proposal = read_json("missions/examples/offline-demo.json")
        self.id = self.proposal["id"]

    def submit_and_grant(self):
        key = self.kernel.submit(self.proposal)["proposal_sha256"]
        self.kernel.grant(self.id, key)

    def sealed_export(self):
        key = self.kernel.dossier_digest(self.id)
        self.kernel.allow_read(self.id, key)
        return self.kernel.export(self.id)

    def test_reproducible_challenge_and_human_decision(self):
        self.submit_and_grant()
        self.assertEqual(self.kernel.run(self.id)["outcome"], "completed_with_limitations")
        with self.assertRaises(PermissionError):
            self.kernel.export(self.id)
        export = self.sealed_export()
        dossier = export["dossier"]
        self.assertEqual(dossier["challenges"][0]["status"], "unresolved")
        self.assertNotEqual(*(run["request"]["work_item_id"] for run in dossier["runs"]))
        self.assertEqual(dossier["synthesis"]["hypothesis_assessments"][0]["assessment"], "contested")
        self.assertEqual(export["dossier_sha256"], digest(dossier))
        self.kernel.decide(self.id, export["dossier_sha256"], "defer", "Controlled fixture only")
        self.assertEqual(self.kernel.export(self.id)["decision"]["execution_authority"], "absent")
        with tempfile.TemporaryDirectory() as fresh:
            second = Kernel(fresh, clock=lambda: self.now)
            second.grant(self.id, second.submit(self.proposal)["proposal_sha256"])
            second.run(self.id)
            self.assertEqual(second.dossier_digest(self.id), export["dossier_sha256"])

    def test_forged_grant_and_conflicting_submission(self):
        self.kernel.submit(self.proposal)
        with self.assertRaises(PermissionError):
            self.kernel.grant(self.id, "0" * 64)
        with self.assertRaises(PermissionError):
            self.kernel.run(self.id)
        changed = copy.deepcopy(self.proposal)
        changed["question"] = "Why did measured peak demand change?"
        with self.assertRaises(ValueError):
            self.kernel.submit(changed)

    def test_expired_execution_and_separate_read(self):
        self.submit_and_grant()
        self.now += timedelta(hours=1)
        self.assertEqual(self.kernel.run(self.id)["outcome"], "timed_out")
        self.assertEqual(self.sealed_export()["dossier"]["outcome"], "timed_out")
        self.now += timedelta(hours=1)
        with self.assertRaises(PermissionError):
            self.kernel.export(self.id)

    def test_failure_preserved_when_source_anchor_is_invalid(self):
        self.proposal["fixture"][0]["findings"][0]["end"] += 1
        self.submit_and_grant()
        self.assertEqual(self.kernel.run(self.id)["outcome"], "failed")
        self.assertIn("anchor", self.sealed_export()["dossier"]["runs"][0]["failure"])

    def test_clean_and_failed_provider_responses(self):
        self.proposal["fixture"][1]["findings"][0]["relation"] = "context"
        self.submit_and_grant()
        self.assertEqual(self.kernel.run(self.id)["outcome"], "completed")
        with tempfile.TemporaryDirectory() as fresh:
            second = Kernel(fresh, clock=lambda: self.now)
            for fixture in self.proposal["fixture"]:
                fixture.update(state="failed", reason="provider unavailable", sources=[], findings=[])
            second.grant(self.id, second.submit(self.proposal)["proposal_sha256"])
            self.assertEqual(second.run(self.id)["outcome"], "failed")

    def test_pause_resume_cancel(self):
        self.submit_and_grant()
        self.kernel.operate(self.id, "pause")
        with self.assertRaises(PermissionError):
            self.kernel.run(self.id)
        self.kernel.operate(self.id, "resume")
        self.assertEqual(self.kernel.operate(self.id, "cancel")["outcome"], "cancelled")

    def test_concurrent_and_restart_after_frozen_intent(self):
        self.submit_and_grant()
        original = self.kernel.advance

        def interrupt(db, record):
            if "intent" in record:
                raise RuntimeError("simulated restart after durable intent")
            original(db, record)

        self.kernel.advance = interrupt
        with self.assertRaises(RuntimeError):
            self.kernel.run(self.id)
        recovered = Kernel(self.directory.name, clock=lambda: self.now)
        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(recovered.run, [self.id, self.id]))
        self.assertEqual(results[0], results[1])
        actions = [event["action"] for event in self.sealed_export()["events"]]
        self.assertEqual(actions.count("reserve_fixture_intent"), 2)
        self.assertEqual(actions.count("settle_fixture_intent"), 2)

    def test_review_separation_and_budget_ceiling(self):
        self.proposal["scope"]["max_sources_per_assignment"] = 0
        self.submit_and_grant()
        self.assertEqual(self.kernel.run(self.id)["outcome"], "failed")
        self.assertIn("ceiling", self.sealed_export()["dossier"]["runs"][0]["failure"])
        with self.assertRaises(PermissionError):
            structural_review({"investigator": "reviewer"}, {}, {"receipt": {"actor": "adapter"}}, set(), "reviewer")

    def test_canonical_wire_vector_and_strict_fields(self):
        vectors = read_json("contracts/research/v1.vectors.json")
        example = vectors["wire_example"]
        request, result = example["request"], example["result"]
        self.assertEqual(digest(request), example["request_sha256"])
        self.assertIn("£β", encode(vectors["offset_vector"]))
        verify_result(request, result, {"intervention"})
        for key, invalid in (
            ("mission_ref", {**request["mission_ref"], "id": request["mission_ref"]["id"] + "\n"}),
            ("assignment_ref", {**request["assignment_ref"], "sha256": request["assignment_ref"]["sha256"] + "\n"}),
            ("deadline", "2026-12-04T12:15:00.000000+01:00"),
            ("deadline", "2026-02-30T12:15:00.000000Z"),
        ):
            self.assertFalse(VALIDATE.is_valid({**request, key: invalid}))

    def test_canonical_profile_rejects_nonportable_values(self):
        for value in (1.5, float("nan"), 9007199254740992, {"é": 1}, {"value": "\ud800"}):
            with self.assertRaises((ValueError, UnicodeError)):
                check_canonical(value)
        self.assertEqual(encode({"value": 9007199254740991}), '{"value":9007199254740991}')

    def test_reject_invalid_fixture_state_and_source_provenance(self):
        self.proposal["fixture"][0]["state"] = "unknown"
        with self.assertRaisesRegex(ValueError, "terminal state"):
            self.kernel.submit(self.proposal)
        example = read_json("contracts/research/v1.vectors.json")["wire_example"]
        for key, value in (
            ("origin_uri", "fixture:other-mission/source-1"),
            ("acquired_at", "2099-01-01T00:00:00.000000Z"),
            ("derivation", ["0" * 64]),
        ):
            result = copy.deepcopy(example["result"])
            result["sources"][0][key] = value
            result["manifest_sha256"] = digest({k: result[k] for k in ("sources", "findings", "contradictions")})
            with self.assertRaises(ValueError):
                verify_result(example["request"], result, {"intervention"})

    def test_public_ledger_refused(self):
        with tempfile.TemporaryDirectory() as fresh:
            os.chmod(Path(fresh), 0o755)
            with self.assertRaises(PermissionError):
                Kernel(fresh)

    def test_backup_reopens_sealed_mission(self):
        self.submit_and_grant()
        self.kernel.run(self.id)
        with tempfile.TemporaryDirectory() as fresh:
            restored = Kernel(fresh, clock=lambda: self.now)
            with sqlite3.connect(self.kernel.path) as source, sqlite3.connect(restored.path) as copy:
                source.backup(copy)
            self.assertEqual(restored.dossier_digest(self.id), self.kernel.dossier_digest(self.id))


if __name__ == "__main__":
    unittest.main()

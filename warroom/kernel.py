"""Transactional, fixture-only institutional workflow."""

import json
import os
import re
import sqlite3
import stat
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path

from jsonschema import ValidationError

from .research import digest, encode, fixture_result, sha, verify_result

FIXTURE_FIELDS = {"state", "reason", "sources", "findings", "contradictions"}
MISSION_FIELDS = {"id", "question", "hypotheses", "protocol", "fixture", "scope"}
HYPOTHESIS_FIELDS = {"id", "statement", "falsifier"}
SCOPE_FIELDS = {"max_sources_per_assignment", "grant_seconds", "allow_limited"}


def utc(value):
    return value.isoformat(timespec="microseconds").replace("+00:00", "Z")


def validate_proposal(proposal):
    if not isinstance(proposal, dict) or set(proposal) != MISSION_FIELDS:
        raise ValueError("Invalid mission fields")
    if not isinstance(proposal["id"], str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,95}", proposal["id"]):
        raise ValueError("Invalid mission ID")
    if not isinstance(proposal["question"], str) or not 8 <= len(proposal["question"]) <= 2000:
        raise ValueError("Invalid research question")
    hypotheses = proposal["hypotheses"]
    if not isinstance(hypotheses, list) or not 2 <= len(hypotheses) <= 8:
        raise ValueError("Register two to eight competing hypotheses")
    for hypothesis in hypotheses:
        if (
            not isinstance(hypothesis, dict) or set(hypothesis) != HYPOTHESIS_FIELDS
            or any(not isinstance(value, str) or not value.strip() for value in hypothesis.values())
            or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}", hypothesis["id"])
        ):
            raise ValueError("Every hypothesis needs a distinct ID, statement and falsifier")
    if len({item["id"] for item in hypotheses}) != len(hypotheses):
        raise ValueError("Duplicate hypothesis")
    protocol = proposal["protocol"]
    if (
        not isinstance(protocol, dict) or set(protocol) != {"method", "controls", "criterion"}
        or any(not isinstance(value, str) or not value.strip() for value in protocol.values())
    ):
        raise ValueError("A frozen experimental protocol requires method, controls and criterion")
    fixture = proposal["fixture"]
    if not isinstance(fixture, list) or len(fixture) != 2:
        raise ValueError("Two isolated fixture responses are required")
    for payload in fixture:
        if not isinstance(payload, dict) or set(payload) != FIXTURE_FIELDS:
            raise ValueError("Invalid fixture record")
        if payload["state"] not in ("completed", "limited", "failed", "cancelled"):
            raise ValueError("Unsupported fixture terminal state")
        if not isinstance(payload["reason"], str) or not payload["reason"].strip():
            raise ValueError("Fixture reason is required")
        if any(not isinstance(payload[key], list) or len(payload[key]) > 100 for key in ("sources", "findings", "contradictions")):
            raise ValueError("Fixture exceeds record bounds")
    scope = proposal["scope"]
    if (
        not isinstance(scope, dict) or set(scope) != SCOPE_FIELDS
        or type(scope["max_sources_per_assignment"]) is not int
        or not 0 <= scope["max_sources_per_assignment"] <= 100
        or type(scope["grant_seconds"]) is not int or not 1 <= scope["grant_seconds"] <= 86400
        or type(scope["allow_limited"]) is not bool
    ):
        raise ValueError("Invalid local fixture scope")
    if len(encode(proposal).encode("utf-8")) > 1_000_000:
        raise ValueError("Proposal exceeds the local size ceiling")
    return digest(proposal)


def structural_review(assignment, request, result, hypotheses, reviewer):
    if reviewer in {assignment["investigator"], result["receipt"]["actor"]}:
        raise PermissionError("Producer cannot certify its own result")
    verify_result(request, result, hypotheses)
    return {
        "actor": reviewer, "assignment_id": assignment["id"], "result_sha256": digest(result),
        "verdict": "fixture_integrity_pass", "coverage": "Correlation, budget, digests, offsets and references",
        "kind": "automated_fixture_check",
    }


class Kernel:
    def __init__(self, directory, *, clock=None):
        self.clock = clock or (lambda: datetime.now(timezone.utc))
        self.operator = f"local-uid-{os.getuid()}"
        directory = Path(directory)
        directory.mkdir(mode=0o700, parents=True, exist_ok=True)
        info = directory.lstat()
        if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o077:
            raise PermissionError("Ledger directory must be private and owned by the local operator")
        self.path = directory / "ledger.sqlite3"
        try:
            fd = os.open(self.path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        except FileExistsError:
            info = self.path.lstat()
            if not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o077:
                raise PermissionError("Ledger must be a private regular file owned by the local operator")
        else:
            os.close(fd)
        with self.transaction() as db:
            db.execute("CREATE TABLE IF NOT EXISTS mission (id TEXT PRIMARY KEY, record TEXT NOT NULL)")
            db.execute(
                "CREATE TABLE IF NOT EXISTS event (mission_id TEXT NOT NULL, sequence INTEGER NOT NULL, "
                "record TEXT NOT NULL, PRIMARY KEY (mission_id, sequence))"
            )

    @contextmanager
    def transaction(self):
        db = sqlite3.connect(self.path, timeout=5)
        try:
            db.execute("BEGIN IMMEDIATE")
            yield db
            db.commit()
        except BaseException:
            db.rollback()
            raise
        finally:
            db.close()

    def load(self, db, mission_id):
        row = db.execute("SELECT record FROM mission WHERE id = ?", (mission_id,)).fetchone()
        if row is None:
            raise ValueError("Mission not found")
        return json.loads(row[0])

    def save(self, db, record, action, detail=None):
        mission_id = record["proposal"]["id"]
        record["sequence"] += 1
        event = {
            "sequence": record["sequence"], "action": action, "detail": detail,
            "actor": self.operator, "timestamp": utc(self.clock()),
        }
        db.execute("INSERT INTO event VALUES (?, ?, ?)", (mission_id, event["sequence"], encode(event)))
        db.execute(
            "INSERT INTO mission VALUES (?, ?) ON CONFLICT(id) DO UPDATE SET record=excluded.record",
            (mission_id, encode(record)),
        )
        return self.summary(record)

    def summary(self, record):
        return {key: record[key] for key in ("state", "outcome", "sequence", "proposal_sha256")}

    def submit(self, proposal):
        proposal_sha = validate_proposal(proposal)
        with self.transaction() as db:
            row = db.execute("SELECT record FROM mission WHERE id = ?", (proposal["id"],)).fetchone()
            if row:
                prior = json.loads(row[0])
                if prior["proposal_sha256"] != proposal_sha:
                    raise ValueError("Mission ID already binds a different proposal")
                return self.summary(prior)
            record = {
                "proposal": proposal, "proposal_sha256": proposal_sha, "sequence": 0,
                "state": "awaiting_authorization", "outcome": None, "runs": [],
                "grant": None, "read_grant": None, "decision": None, "dossier": None,
            }
            return self.save(db, record, "submit", proposal_sha)

    def grant(self, mission_id, proposal_sha):
        with self.transaction() as db:
            record = self.load(db, mission_id)
            if record["state"] != "awaiting_authorization" or proposal_sha != record["proposal_sha256"]:
                raise PermissionError("Grant must bind the currently pending proposal")
            now = self.clock()
            record["grant"] = {
                "issuer": self.operator, "proposal_sha256": proposal_sha, "issued_at": utc(now),
                "expires": utc(now + timedelta(seconds=record["proposal"]["scope"]["grant_seconds"])),
            }
            record["state"] = "authorized"
            return self.save(db, record, "grant", record["grant"])

    def admit(self, record):
        grant = record["grant"]
        if (
            not grant or grant["issuer"] != self.operator
            or grant["proposal_sha256"] != record["proposal_sha256"]
            or utc(self.clock()) >= grant["expires"]
        ):
            raise PermissionError("A current local execution grant is required")

    def run(self, mission_id):
        while True:
            with self.transaction() as db:
                record = self.load(db, mission_id)
                if record["state"] in {"awaiting_decision", "terminal"}:
                    return self.summary(record)
                if record["state"] not in {"authorized", "active"}:
                    raise PermissionError("Mission is not authorized to run")
                try:
                    self.admit(record)
                except PermissionError:
                    return self.seal(db, record, "timed_out")
                if record["state"] == "authorized":
                    record["state"] = "active"
                    record["assignments"] = [
                        {"id": f"assignment-{number}", "investigator": f"fixture-investigator-{number}",
                         "independence_group": f"fixture-group-{number}"}
                        for number in (1, 2)
                    ]
                    self.save(db, record, "plan", record["assignments"])
                elif len(record["runs"]) == len(record["assignments"]):
                    return self.seal(db, record)
                else:
                    self.advance(db, record)

    def advance(self, db, record):
        index = len(record["runs"])
        proposal = record["proposal"]
        assignment = record["assignments"][index]
        if "intent" not in record:
            work_id = digest([proposal["id"], assignment["id"], record["proposal_sha256"]])
            record["intent"] = {
                "version": 1, "operation": "submit", "work_item_id": work_id,
                "mission_ref": {"id": proposal["id"], "revision": 1, "sha256": record["proposal_sha256"]},
                "assignment_ref": {"id": assignment["id"], "revision": 1, "sha256": digest(assignment)},
                "objective_refs": [{"id": "objective", "revision": 1, "sha256": sha(proposal["question"])}],
                "authorization_ref": {"id": "grant", "revision": 1, "sha256": digest(record["grant"])},
                "questions": [proposal["question"]],
                "scope": {
                    "actions": ["fixture.read"], "providers": ["fixture"], "resources": [work_id],
                    "classification": "internal", "compartment": "local", "egress": [],
                    "retention": "local-dossier", "output_rights": "fixture",
                },
                "budget": {
                    "max_seconds": proposal["scope"]["grant_seconds"], "max_search_calls": 0,
                    "max_fetches": 0, "max_sources": proposal["scope"]["max_sources_per_assignment"],
                    "max_llm_tokens": 0, "max_usd_micros": 0,
                },
                "deadline": record["grant"]["expires"],
            }
            record["intent_at"] = utc(self.clock())
            self.save(db, record, "reserve_fixture_intent", digest(record["intent"]))
            return

        request = record.pop("intent")
        timestamp = record.pop("intent_at")
        run = {"assignment": assignment, "request": request}
        try:
            result = fixture_result(request, proposal["fixture"][index], timestamp)
            review = structural_review(
                assignment, request, result, {item["id"] for item in proposal["hypotheses"]}, "fixture-verifier"
            )
            run.update(result=result, review=review)
        except (ValidationError, ValueError) as error:
            run["failure"] = error.message if isinstance(error, ValidationError) else str(error)
        record["runs"].append(run)
        self.save(db, record, "settle_fixture_intent", {"work_item_id": request["work_item_id"], "accepted": "result" in run})

    def seal(self, db, record, forced=None):
        proposal = record["proposal"]
        results = [run["result"] for run in record["runs"] if "result" in run]
        states = [item["state"] for item in results]
        challenges = []
        assessments = []
        for result in results:
            for item in result["contradictions"]:
                challenges.append({"job_id": result["job_id"], **item, "status": "unresolved"})
        for hypothesis in proposal["hypotheses"]:
            evidence = [
                {"job_id": result["job_id"], "finding_id": item["id"], "relation": item["relation"]}
                for result in results for item in result["findings"] if item["hypothesis_id"] == hypothesis["id"]
            ]
            relations = {item["relation"] for item in evidence} & {"supports", "opposes"}
            assessment = "insufficient"
            if relations == {"supports", "opposes"}:
                assessment = "contested"
            elif relations:
                assessment = {"supports": "candidate_support", "opposes": "candidate_opposition"}[next(iter(relations))]
            assessments.append({"hypothesis_id": hypothesis["id"], "assessment": assessment, "evidence_refs": evidence})
            if assessment == "contested":
                challenges.append({"hypothesis_id": hypothesis["id"], "evidence_refs": evidence, "status": "unresolved"})
        if forced:
            outcome = forced
        elif len(states) != 2 or all(state in {"failed", "cancelled"} for state in states):
            outcome = "failed"
        elif states != ["completed", "completed"] or challenges:
            outcome = "completed_with_limitations" if proposal["scope"]["allow_limited"] else "failed"
        else:
            outcome = "completed"
        record["outcome"] = outcome
        record["state"] = "awaiting_decision" if outcome.startswith("completed") else "terminal"
        record["dossier"] = {
            "proposal_sha256": record["proposal_sha256"], "objective": proposal["question"],
            "hypotheses": proposal["hypotheses"], "protocol": proposal["protocol"],
            "assignments": record.get("assignments", []), "grant": record["grant"],
            "pending_intent": record.pop("intent", None), "runs": record["runs"], "challenges": challenges,
            "outcome": outcome,
            "synthesis": {
                "observations": [{"job_id": item["job_id"], "state": item["state"]} for item in results],
                "hypothesis_assessments": assessments,
                "recommendation": "defer_empirical_judgment",
                "uncertainty": "Synthetic adapter and automated integrity checks. Independent scientific acceptance is pending.",
            },
        }
        return self.save(db, record, "seal", digest(record["dossier"]))

    def operate(self, mission_id, action):
        with self.transaction() as db:
            record = self.load(db, mission_id)
            state = record["state"]
            if action == "status":
                return self.summary(record)
            if action == "pause" and state in {"authorized", "active"}:
                record["paused_from"] = state
                record["state"] = "paused"
            elif action == "resume" and state == "paused":
                self.admit(record)
                record["state"] = record.pop("paused_from")
            elif action == "cancel" and state not in {"terminal", "awaiting_decision"}:
                return self.seal(db, record, "cancelled")
            else:
                raise ValueError("Operation is invalid in the current state")
            return self.save(db, record, action)

    def decide(self, mission_id, dossier_sha, disposition, rationale):
        if disposition not in {"accept_for_followup", "reject", "defer"} or not rationale.strip():
            raise ValueError("A valid decision and rationale are required")
        with self.transaction() as db:
            record = self.load(db, mission_id)
            if record["state"] != "awaiting_decision" or digest(record["dossier"]) != dossier_sha:
                raise PermissionError("Decision must bind the awaiting dossier")
            record["decision"] = {
                "operator": self.operator, "dossier_sha256": dossier_sha, "disposition": disposition,
                "rationale": rationale, "timestamp": utc(self.clock()), "execution_authority": "absent",
            }
            record["state"] = "terminal"
            return self.save(db, record, "decide", record["decision"])

    def dossier_digest(self, mission_id):
        with self.transaction() as db:
            record = self.load(db, mission_id)
            if record["dossier"] is None:
                raise ValueError("Dossier is not sealed")
            return digest(record["dossier"])

    def allow_read(self, mission_id, dossier_sha):
        with self.transaction() as db:
            record = self.load(db, mission_id)
            if record["dossier"] is None or digest(record["dossier"]) != dossier_sha:
                raise PermissionError("Read authorization must bind a sealed dossier")
            record["read_grant"] = {
                "dossier_sha256": dossier_sha, "operator": self.operator,
                "expires": utc(self.clock() + timedelta(hours=1)),
            }
            return self.save(db, record, "grant_dossier_read", record["read_grant"])

    def export(self, mission_id):
        with self.transaction() as db:
            record = self.load(db, mission_id)
            grant = record["read_grant"]
            if (
                not grant or grant["operator"] != self.operator or utc(self.clock()) >= grant["expires"]
                or grant["dossier_sha256"] != digest(record["dossier"])
            ):
                raise PermissionError("A separate current dossier read grant is required")
            self.save(db, record, "export", grant["dossier_sha256"])
            events = db.execute(
                "SELECT record FROM event WHERE mission_id = ? ORDER BY sequence", (mission_id,)
            )
            return {
                "dossier": record["dossier"], "dossier_sha256": grant["dossier_sha256"],
                "decision": record["decision"], "events": [json.loads(row[0]) for row in events],
            }

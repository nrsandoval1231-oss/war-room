"""Shared offline research adapter profile and deterministic test adapter."""

import hashlib
import json
from datetime import datetime
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "contracts/research/v1.schema.json").read_text())
FORMAT = FormatChecker()


@FORMAT.checks("date-time", raises=ValueError)
def check_utc_timestamp(value):
    if not isinstance(value, str):
        return True
    datetime.fromisoformat(value)
    return value.endswith("Z")


VALIDATE = Draft202012Validator(SCHEMA, format_checker=FORMAT)


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def digest(value):
    return sha(encode(value))


def read_json(path):
    def unique_pairs(pairs):
        result = dict(pairs)
        if len(result) != len(pairs):
            raise ValueError("Duplicate JSON key")
        return result

    def invalid_constant(value):
        raise ValueError(f"Invalid JSON constant: {value}")

    with Path(path).open(encoding="utf-8") as stream:
        if Path(path).stat().st_size > 1_000_000:
            raise ValueError("Input exceeds the 1 MB local size limit")
        return json.load(stream, object_pairs_hook=unique_pairs, parse_constant=invalid_constant)


def fixture_result(request, record, timestamp):
    """Materialize a frozen response. The adapter performs no discovery or I/O."""
    VALIDATE.validate(request)
    sources = record["sources"]
    findings = record["findings"]
    contradictions = record["contradictions"]
    manifest = {"sources": sources, "findings": findings, "contradictions": contradictions}
    return {
        "version": 1, "operation": "result", "mission_ref": request["mission_ref"],
        "assignment_ref": request["assignment_ref"], "job_id": request["work_item_id"],
        "reason_code": {"completed": "ok", "limited": "coverage", "failed": "provider", "cancelled": "cancelled"}[record["state"]],
        "request_sha256": digest(request), "state": record["state"], "reason": record["reason"],
        "manifest_sha256": digest(manifest), **manifest,
        "receipt": {
            "kind": "offline_fixture", "actor": "fixture-adapter", "sequence": 1,
            "sources_used": len(sources), "usage_known": True, "started_at": timestamp,
            "ended_at": timestamp, "strategy_sha256": digest(record),
        },
    }


def verify_result(request, result, hypotheses):
    VALIDATE.validate(request)
    VALIDATE.validate(result)
    if (
        request["operation"] != "submit" or result["operation"] != "result"
        or result["request_sha256"] != digest(request)
        or result["job_id"] != request["work_item_id"]
        or any(result[key] != request[key] for key in ("mission_ref", "assignment_ref"))
    ):
        raise ValueError("Research correlation mismatch")
    manifest = {key: result[key] for key in ("sources", "findings", "contradictions")}
    if digest(manifest) != result["manifest_sha256"]:
        raise ValueError("Research manifest digest mismatch")
    receipt = result["receipt"]
    if not receipt["started_at"] <= receipt["ended_at"] <= request["deadline"]:
        raise ValueError("Research receipt timing exceeds approved window")
    if receipt["sources_used"] != len(result["sources"]) or len(result["sources"]) > request["budget"]["max_sources"]:
        raise ValueError("Research receipt exceeds source ceiling")
    sources = {source["id"]: source for source in result["sources"]}
    findings = {finding["id"]: finding for finding in result["findings"]}
    if len(sources) != len(result["sources"]) or len(findings) != len(result["findings"]):
        raise ValueError("Duplicate research identifiers")
    for source in sources.values():
        if sha(source["text"]) != source["sha256"] or source["rights"] != request["scope"]["output_rights"]:
            raise ValueError("Invalid source digest or output rights")
    for finding in findings.values():
        source = sources.get(finding["source_id"])
        start, end = finding["start"], finding["end"]
        if (
            source is None or finding["hypothesis_id"] not in hypotheses
            or not start < end <= len(source["text"])
            or source["text"][start:end] != finding["excerpt"]
        ):
            raise ValueError("Invalid evidence anchor or hypothesis")
    if any(set(item["finding_ids"]) - findings.keys() for item in result["contradictions"]):
        raise ValueError("Unresolved contradiction reference")

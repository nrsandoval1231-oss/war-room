"""Offline structural and cross-reference checks for Phase 0 mission artifacts."""

import json
import math
from pathlib import Path

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parent


def reject_non_json_constant(token):
    raise ValueError(f"Invalid JSON numeric constant {token}")


def finite_float(token):
    number = float(token)
    if not math.isfinite(number):
        raise ValueError(f"JSON number outside the finite float range: {token}")
    return number


def load(path):
    return json.loads(
        path.read_text(encoding="utf-8"),
        parse_constant=reject_non_json_constant,
        parse_float=finite_float,
    )


def validate():
    schemas = {
        path.name: load(path)
        for folder in (ROOT, ROOT.parent / "contracts" / "schemas")
        for path in sorted(folder.glob("*.schema.json"))
    }
    registry = Registry().with_resources(
        (schema["$id"], Resource.from_contents(schema)) for schema in schemas.values()
    )
    catalog = load(ROOT / "templates" / "modes.json")
    examples = load(ROOT / "examples" / "drafts.json")
    for name, instance in (("modes", catalog), ("drafts", examples)):
        schema = schemas[f"{name}.schema.json"]
        Draft202012Validator.check_schema(schema)
        Draft202012Validator(
            schema, registry=registry, format_checker=Draft202012Validator.FORMAT_CHECKER
        ).validate(instance)

    profiles = {profile["mode"]: profile for profile in catalog["profiles"]}
    modes = set(schemas["mission.schema.json"]["properties"]["mode"]["enum"])
    draft_modes = {draft["mission"]["mode"] for draft in examples["drafts"]}
    if modes != profiles.keys() or modes != draft_modes:
        raise ValueError("Profiles and synthetic drafts must each cover all contract modes")

    identities = set()
    for draft in examples["drafts"]:
        mission, objective = draft["mission"], draft["objective"]
        expected_link = {"id": objective["id"], "revision": objective["revision"]}
        if mission["objective_refs"] != [expected_link]:
            raise ValueError(f"{mission['id']} must reference the bundled objective revision")
        for record in (mission, objective):
            if record["id"] in identities:
                raise ValueError(f"Repeated example identity {record['id']}")
            identities.add(record["id"])

    sentinel = next(draft["schedule_draft"] for draft in examples["drafts"]
                    if draft["mission"]["mode"] == "sentinel")
    limits = profiles["sentinel"]["schedule_limits"]
    if (
        sentinel["max_invocations"] > limits["max_invocations"]
        or sentinel["duration_days"] > limits["max_schedule_days"]
        or sentinel["interval_minutes"] < limits["min_interval_minutes"]
        or sentinel["tool_calls_per_invocation"] > profiles["sentinel"]["limits"]["tool_calls"]
        or sentinel["aggregate_tool_calls"] > limits["max_aggregate_calls"]
        or sentinel["aggregate_tool_calls"]
        < sentinel["max_invocations"] * sentinel["tool_calls_per_invocation"]
    ):
        raise ValueError("Sentinel illustration violates schedule or reservation limits")
    print(f"Validated 2 mission schemas, {len(profiles)} profiles and {len(examples['drafts'])} synthetic drafts.")


if __name__ == "__main__":
    validate()

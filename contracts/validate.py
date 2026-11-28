"""Validate offline contract metadata, fixtures, local schema references and fixture link closure."""
from datetime import datetime
import json
import math
from pathlib import Path
from urllib.parse import urldefrag, urljoin

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parent
DIALECT = "https://json-schema.org/draft/2020-12/schema"
FORMATS = FormatChecker()


@FORMATS.checks("date-time", raises=ValueError)
def _check_calendar(timestamp):
    if not isinstance(timestamp, str):
        return True
    return datetime.fromisoformat(timestamp.replace("Z", "+00:00")).tzinfo is not None


def _require(condition, message):
    if not condition:
        raise ValueError(message)


def _read(path):
    def unique_object(pairs):
        result = {}
        for key, value in pairs:
            _require(key not in result, f"{path}: duplicate JSON key {key!r}")
            result[key] = value
        return result

    def reject_constant(literal):
        raise ValueError(f"{path}: non-JSON numeric constant {literal}")

    def finite_float(literal):
        value = float(literal)
        _require(math.isfinite(value), f"{path}: non-finite parsed number {literal}")
        return value

    return json.loads(path.read_text(), object_pairs_hook=unique_object,
                      parse_constant=reject_constant, parse_float=finite_float)


def _walk(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from _walk(child)
    elif isinstance(value, list):
        for child in value:
            yield from _walk(child)


def _schema_registry():
    schemas = {p.name.removesuffix(".schema.json"): _read(p)
               for p in sorted((ROOT / "schemas").glob("*.schema.json"))}
    registry = Registry()
    ids = set()
    for kind, schema in schemas.items():
        uri = schema["$id"]
        _require(uri not in ids, f"{kind}: duplicate schema ID {uri}")
        _require(schema["$schema"] == DIALECT, f"{kind}: unexpected schema dialect")
        Draft202012Validator.check_schema(schema)
        registry = registry.with_resource(uri, Resource.from_contents(schema))
        ids.add(uri)
    for kind, schema in schemas.items():
        for node in _walk(schema):
            if "$ref" in node:
                ref = urljoin(schema["$id"], node["$ref"])
                document, _ = urldefrag(ref)
                _require(document in ids, f"{kind}: unregistered schema reference {ref}")
                registry.resolver().lookup(ref)
    return schemas, registry


def main():
    schemas, registry = _schema_registry()
    validators = {
        kind: Draft202012Validator(schema, registry=registry, format_checker=FORMATS)
        for kind, schema in schemas.items() if kind != "common"
    }
    valid = _read(ROOT / "fixtures" / "valid.json")
    invalid = _read(ROOT / "fixtures" / "invalid.json")
    _require(validators.keys() == valid.keys() == invalid.keys(),
             "Every entity schema must have both valid and invalid fixtures.")
    identities, links = set(), set()
    positive_total, negative_total = 0, 0
    for kind, validator in validators.items():
        _require(valid[kind] and invalid[kind], f"{kind}: missing a fixture case")
        for record in valid[kind]:
            validator.validate(record)
            identity = record["id"], record["revision"]
            _require(identity not in identities, f"{kind}: duplicate fixture identity {identity}")
            identities.add(identity)
            links.update((node["id"], node["revision"]) for node in _walk(record)
                         if node.keys() == {"id", "revision"})
            positive_total += 1
        for case in invalid[kind]:
            _require(not validator.is_valid(case["instance"]),
                     f"{kind}: invalid fixture passed: {case['reason']}")
            negative_total += 1
    dangling = links - identities
    _require(not dangling, f"Valid fixture dossier contains dangling links: {sorted(dangling)}")
    print(f"Contracts: {len(schemas)} schemas, {positive_total} valid records, "
          f"{negative_total} rejected cases, {len(links)} resolved pinned fixture links.")


if __name__ == "__main__":
    main()

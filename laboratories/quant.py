"""Bounded predictive-information experiment over a frozen monthly panel."""

import argparse
import math
import random
import re
from datetime import date, timedelta
from pathlib import Path

import numpy as np

from warroom.research import digest, encode, read_json, sha

FEATURES = ("market", "gas", "load", "infrastructure")
PARTITIONS = ("discovery", "validation", "measurement")
MINIMUM = {"discovery": 24, "validation": 24, "measurement": 48}
COMPARISONS = {"gas": (0, 1), "load": (0, 2), "infrastructure": (0, 3), "joint": (0, 1, 2, 3)}
PROTOCOL = {
    "operation": "quant.predictive-information.v1", "target": "next-month basket excess return",
    "primary_metric": "relative MSE reduction versus market-control ridge",
    "controls": ["market-only ridge", "trailing mean"],
    "ridge_penalty": 1, "min_effect": 0.02, "draws": 5000, "block_months": 6, "seed": 20261204,
    "inference": "paired month-level circular block bootstrap, Bonferroni-adjusted one-sided bounds",
}
BUNDLE_KEYS = {"kind", "dossier_sha256", "panel_sha256", "provenance", "rows"}
PROVENANCE_KEYS = {"market", "gas", "load", "infrastructure", "universe", "returns"}
MAX_ROWS = 360


def check_digest(value):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value)


def validate_bundle(bundle):
    if not isinstance(bundle, dict) or set(bundle) != BUNDLE_KEYS:
        raise ValueError("Invalid frozen panel bundle")
    if not check_digest(bundle["dossier_sha256"]):
        raise ValueError("A sealed mission dossier digest is required")
    if bundle["kind"] != "synthetic":
        raise ValueError("Empirical admission is disabled pending independently reviewed vintage, universe and reserve manifests")
    rows = bundle["rows"]
    if not isinstance(rows, list) or not 1 <= len(rows) <= MAX_ROWS or bundle["panel_sha256"] != digest(rows):
        raise ValueError("Missing, unbounded or altered input panel")
    provenance = bundle["provenance"]
    if not isinstance(provenance, dict) or set(provenance) != PROVENANCE_KEYS:
        raise ValueError("Each predictor, the universe and returns require provenance")
    for item in provenance.values():
        if not isinstance(item, dict) or set(item) != {"source", "snapshot_sha256", "rights"}:
            raise ValueError("Invalid provenance record")
        if not check_digest(item["snapshot_sha256"]) or item["rights"] != "synthetic_fixture" or not item["source"]:
            raise ValueError("Unapproved snapshot or rights")
    parsed = []
    split = -1
    last_cutoff = date.min
    last_outcome = date.min
    counts = dict.fromkeys(PARTITIONS, 0)
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"cutoff", "outcome_available", "partition", "features", "target"}:
            raise ValueError("Invalid panel row")
        cutoff = date.fromisoformat(row["cutoff"])
        observed = date.fromisoformat(row["outcome_available"])
        partition = row["partition"]
        if partition not in PARTITIONS:
            raise ValueError("Unknown data partition")
        next_split = PARTITIONS.index(partition)
        if (
            cutoff <= last_cutoff or observed <= cutoff or observed <= last_outcome
            or next_split < split or next_split > split + 1
            or (cutoff.year, cutoff.month) == (last_cutoff.year, last_cutoff.month)
        ):
            raise ValueError("Panel order, monthly frequency or partition violated")
        if last_cutoff != date.min:
            months = (cutoff.year - last_cutoff.year) * 12 + cutoff.month - last_cutoff.month
            if next_split == split and months != 1:
                raise ValueError("Each partition requires contiguous monthly rows")
            if next_split != split and (months < 2 or cutoff <= last_outcome):
                raise ValueError("Split requires a skipped month and no overlapping outcome")
        target = row["target"]
        if type(target) not in {int, float} or not math.isfinite(target) or abs(target) > 10:
            raise ValueError("Invalid return measurement")
        values = []
        if not isinstance(row["features"], dict) or set(row["features"]) != set(FEATURES):
            raise ValueError("Feature families have drifted")
        for feature in FEATURES:
            value = row["features"][feature]
            if not isinstance(value, dict) or set(value) != {"value", "available", "vintage"}:
                raise ValueError("Missing feature vintage or availability")
            if date.fromisoformat(value["available"]) > cutoff or not value["vintage"]:
                raise ValueError("Point-in-time check failed")
            number = value["value"]
            if type(number) not in {int, float} or not math.isfinite(number) or abs(number) > 1_000_000:
                raise ValueError("Invalid predictor")
            values.append(number)
        counts[partition] += 1
        parsed.append((cutoff, observed, partition, values, target))
        split, last_cutoff, last_outcome = next_split, cutoff, observed
    if any(counts[key] < MINIMUM[key] for key in PARTITIONS):
        raise ValueError("Insufficient independent-month coverage for one or more reserves")
    return parsed


def ridge(train_x, train_y, test_x):
    mean = train_x.mean(axis=0)
    scale = train_x.std(axis=0)
    scale[scale == 0] = 1
    standardized = (train_x - mean) / scale
    y_mean = train_y.mean()
    coefficients = np.linalg.solve(
        standardized.T @ standardized + PROTOCOL["ridge_penalty"] * np.eye(train_x.shape[1]),
        standardized.T @ (train_y - y_mean),
    )
    return float(y_mean + ((test_x - mean) / scale) @ coefficients)


def predictions(rows):
    output = {"validation": [], "measurement": []}
    for index, (cutoff, _, partition, features, target) in enumerate(rows):
        if partition == "discovery":
            continue
        histories = [row for row in rows[:index] if row[1] < cutoff]
        train_x = np.asarray([row[3] for row in histories])
        train_y = np.asarray([row[4] for row in histories])
        test_x = np.asarray(features)
        models = {"baseline": (0,), **COMPARISONS}
        values = {key: ridge(train_x[:, columns], train_y, test_x[list(columns)]) for key, columns in models.items()}
        values["trailing_mean"] = float(train_y.mean())
        output[partition].append({"cutoff": cutoff.isoformat(), "target": target, "predictions": values})
    return output


def compare(rows):
    """Preserve pairing and adjacent-month dependence in every resample."""
    errors = {
        model: np.array([(row["target"] - row["predictions"][model]) ** 2 for row in rows])
        for model in ("baseline", "trailing_mean", *COMPARISONS)
    }
    baseline = errors["baseline"].mean()
    if baseline <= np.finfo(float).eps:
        return {"status": "inconclusive", "reason": "Near-zero reference loss", "months": len(rows)}
    rng = np.random.default_rng(PROTOCOL["seed"])
    count = len(rows)
    width = PROTOCOL["block_months"]
    starts = rng.integers(count, size=(PROTOCOL["draws"], math.ceil(count / width), 1))
    indices = ((starts + np.arange(width)) % count).reshape(PROTOCOL["draws"], -1)[:, :count]
    resampled_base = errors["baseline"][indices].mean(axis=1)
    if np.any(resampled_base <= np.finfo(float).eps):
        return {"status": "inconclusive", "reason": "Degenerate reference loss in resampling", "months": count}
    results = {}
    tail = 0.05 / len(COMPARISONS)
    for key in COMPARISONS:
        effect = float(1 - errors[key].mean() / baseline)
        samples = 1 - errors[key][indices].mean(axis=1) / resampled_base
        lower, upper = map(float, np.quantile(samples, [tail, 1 - tail]))
        disposition = "inconclusive"
        if effect >= PROTOCOL["min_effect"] and lower > 0:
            disposition = "candidate_signal"
        elif upper < PROTOCOL["min_effect"]:
            disposition = "negative_at_target_effect"
        results[key] = {"effect": effect, "lower_bound": lower, "upper_bound": upper, "disposition": disposition}
    return {
        "status": "measured", "months": count, "baseline_mse": float(baseline),
        "trailing_mean_mse": float(errors["trailing_mean"].mean()), "comparisons": results,
    }


def synthetic_panel(dossier_sha, *, signal):
    rng = random.Random(PROTOCOL["seed"])
    rows = []
    month_index = 0
    for partition in PARTITIONS:
        for _ in range(MINIMUM[partition]):
            year, month = divmod(month_index, 12)
            cutoff = date(2000 + year, 1 + month, 15)
            realized = cutoff + timedelta(days=31)
            available = cutoff - timedelta(days=2)
            values = {key: rng.gauss(0, 1) for key in FEATURES}
            target = 0.03 * values["market"] + rng.gauss(0, 0.02)
            if signal:
                target += 0.05 * values["gas"]
            rows.append({
                "cutoff": cutoff.isoformat(), "outcome_available": realized.isoformat(),
                "partition": partition, "target": target,
                "features": {key: {"value": value, "available": available.isoformat(), "vintage": available.isoformat()}
                             for key, value in values.items()},
            })
            month_index += 1
        month_index += 1
    panel_sha = digest(rows)
    return {
        "kind": "synthetic", "dossier_sha256": dossier_sha, "panel_sha256": panel_sha, "rows": rows,
        "provenance": {key: {"source": "generated fixture", "snapshot_sha256": panel_sha,
                            "rights": "synthetic_fixture"} for key in PROVENANCE_KEYS},
    }


def execute(bundle):
    result = {
        "protocol": PROTOCOL, "protocol_sha256": digest(PROTOCOL), "input_sha256": digest(bundle),
        "dossier_sha256": bundle.get("dossier_sha256") if isinstance(bundle, dict) else None,
        "instrument_sha256": sha(Path(__file__).read_text(encoding="utf-8")),
        "runtime": {"numpy": np.__version__}, "acceptance": "independent_review_pending",
        "execution_authority": "absent",
    }
    try:
        forecasts = predictions(validate_bundle(bundle))
    except (ValueError, TypeError, np.linalg.LinAlgError) as error:
        return {**result, "status": "blocked_or_failed", "reason": str(error)}
    return {
        **result, "status": "synthetic_only", "predictions": forecasts,
        "metrics": {key: compare(values) for key, values in forecasts.items()},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    inputs = parser.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--input")
    inputs.add_argument("--synthetic", choices=("signal", "null"))
    parser.add_argument("--dossier", required=True, help="Sealed War Room dossier export")
    args = parser.parse_args()
    try:
        export = read_json(args.dossier)
        dossier = export["dossier"]
        seal = digest(dossier)
        if seal != export["dossier_sha256"] or set(COMPARISONS) - {item["id"] for item in dossier["hypotheses"]}:
            raise ValueError("Dossier seal or registered hypotheses do not match the pilot")
        if not dossier["outcome"].startswith("completed"):
            raise ValueError("The pilot requires a completed institutional research dossier")
        bundle = read_json(args.input) if args.input else synthetic_panel(seal, signal=args.synthetic == "signal")
        if bundle["dossier_sha256"] != seal:
            raise ValueError("Dataset bundle does not bind the supplied dossier")
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.exit(1, encode({"status": "blocked_or_failed", "reason": str(error)}) + "\n")

    result = execute(bundle)
    print(encode(result))
    return int(result["status"] == "blocked_or_failed")


if __name__ == "__main__":
    raise SystemExit(main())

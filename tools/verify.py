"""Read-only verifier for the bounded synthetic fixture, not a general security validator."""
import argparse
import csv
import json
import sys
from pathlib import Path
import hashlib
from collections import defaultdict

ROLES = ("Euler", "Gauss")

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def invalid_constant(value):
    raise ValueError(f"nonfinite JSON constant: {value}")


def same_json(a, b):
    # Distinguish JSON booleans from integer 0/1 as well as numeric types.
    return json.dumps(a, sort_keys=True, allow_nan=False) == json.dumps(b, sort_keys=True, allow_nan=False)


def recompute(rows, field):
    counts = defaultdict(lambda: [0, 0])
    for row in rows:
        counts[row["group"]][1] += 1
        counts[row["group"]][0] += row[field] == row["label"]
    per = dict(counts)
    return {"per_group_correct_total": per,
            "group_equal_accuracy": sum(v[0] / v[1] for v in per.values()) / len(per),
            "pooled_accuracy": sum(v[0] for v in per.values()) / sum(v[1] for v in per.values())}

EXPECTED = {"common.json", "proposal-Euler.json", "proposal-Gauss.json", "freeze.json",
            "predictions.csv", "metrics.json", "decision.json"}


def check(root):
    root = Path(root)
    if root.is_symlink() or not root.is_dir():
        raise ValueError("missing or linked fixture directory")
    def safe(name):
        if Path(name).name != name or name in (".", "..") or "/" in name or "\\" in name:
            raise ValueError(f"unsafe path: {name}")
        p = root / name
        if p.is_symlink() or not p.is_file():
            raise ValueError(f"missing or linked file: {name}")
        return p
    def read(name):
        return json.loads(safe(name).read_text(encoding="utf-8"),
                          object_pairs_hook=unique_object, parse_constant=invalid_constant)
    manifest = read("manifest.json")
    if not isinstance(manifest, dict) or set(manifest) != {"kind", "files"} or manifest.get("kind") != "synthetic_demo" or not isinstance(manifest["files"], dict) or set(manifest["files"]) != EXPECTED:
        raise ValueError("unexpected manifest scope")
    for name, digest in manifest["files"].items():
        if sha(safe(name)) != digest:
            raise ValueError(f"hash mismatch: {name}")
    common = read("common.json")
    if not same_json(common, {"fixture": "synthetic-not-blind", "question": "Does a source shortcut survive reversal?",
                              "groups": ["dev-1", "dev-2", "stress"], "primary_metric": "group_equal_accuracy",
                              "budget": "one deterministic rule application per row; no training",
                              "label_rule_known_in_toy": "int(x1 != x2)", "status": "illustration_only"}):
        raise ValueError("invalid common fixture metadata")
    frozen = read("freeze.json")
    cs = sha(safe("common.json"))
    if not same_json(frozen, {"common_sha256": cs,
                              "proposals": {r: sha(safe(f"proposal-{r}.json")) for r in ROLES},
                              "independence": "not_established", "reveal_after_both_written": True}):
        raise ValueError("invalid freeze record")
    for role in ROLES:
        path = f"proposal-{role}.json"
        d = read(path)
        rule, prediction = {"Euler": ("shortcut", "Fails in stress if source association reverses"),
                            "Gauss": ("parity", "Stable in all three groups")}[role]
        if not same_json(d, {"role": role, "rule": rule, "prediction": prediction,
                             "common_sha256": cs, "exposure": "scripted_nonblind",
                             "baseline": "truth-table parity", "stop": "withdraw mechanism if a simpler rule is equally accurate"}):
            raise ValueError(f"proposal mismatch: {role}")
    with safe("predictions.csv").open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        columns = ["sample", "group", "x1", "x2", "label", "shortcut", "euler", "gauss", "baseline"]
        if reader.fieldnames != columns:
            raise ValueError("invalid prediction columns")
        rows = list(reader)
    if any(set(row) != set(columns) or any(v is None for v in row.values()) for row in rows):
        raise ValueError("invalid prediction row width")
    if len(rows) != 24 or len({r["sample"] for r in rows}) != 24 or {r["group"] for r in rows} != {"dev-1", "dev-2", "stress"}:
        raise ValueError("invalid prediction denominator/groups")
    for g in ("dev-1", "dev-2", "stress"):
        subset = [r for r in rows if r["group"] == g]
        if len(subset) != 8 or sum(int(r["label"]) for r in subset) != 4:
            raise ValueError("invalid group support")
    expected_support = {f"{g}-{repeat}-{a}{b}": (g, str(a), str(b))
                        for g in ("dev-1", "dev-2", "stress")
                        for repeat in range(2) for a in (0, 1) for b in (0, 1)}
    if {r["sample"]: (r["group"], r["x1"], r["x2"]) for r in rows} != expected_support:
        raise ValueError("fixture support mismatch")
    for r in rows:
        if any(r[k] not in ("0", "1") for k in ("x1", "x2", "label", "shortcut", "euler", "gauss", "baseline")):
            raise ValueError("invalid binary field")
        y = int(r["x1"] != r["x2"])
        z = 1-y if r["group"] == "stress" else y
        if [int(r[k]) for k in ("label", "shortcut", "euler", "gauss", "baseline")] != [y,z,z,y,y]:
            raise ValueError("fixture rule mismatch")
    reported = read("metrics.json")
    actual = {k: recompute(rows, k) for k in ("euler", "gauss", "baseline")}
    if not same_json(reported, actual):
        raise ValueError("metric recomputation mismatch")
    verdict = read("decision.json")
    # This is the fixed toy, not an automated judge of arbitrary scientific prose.
    expected_verdict = {"critic": "Popper (scripted illustration)", "status": "synthetic_refutation",
        "conclusion": "Reject shortcut generalization; parity matches the simple baseline. No novel algorithm established.",
        "predictions_sha256": sha(safe("predictions.csv")), "metrics_sha256": sha(safe("metrics.json")),
        "executor": "deterministic_python_fixture", "designs": list(ROLES)}
    if not same_json(verdict, expected_verdict):
        raise ValueError("decision evidence mismatch")
    ms = sha(safe("manifest.json"))
    for role in ROLES + ("Popper",):
        receipt = read(f"receipt-{role}.json")
        if receipt != {"recipient": role, "manifest_sha256": ms, "status": "consumed", "provenance": "scripted_fixture_not_authentication"}:
            raise ValueError(f"invalid or unconsumed receipt: {role}")
    return actual


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__); p.add_argument("root", type=Path)
    try:
        result = check(p.parse_args().root)
        print("PASS: bounded synthetic fixture, grouped metrics, decision and scripted receipts")
        for k, v in result.items(): print(f"{k}: {v['group_equal_accuracy']:.2%}")
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"FAIL: {e}", file=sys.stderr); sys.exit(1)

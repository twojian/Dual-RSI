"""Deterministic synthetic illustration; no LLM calls or real research data."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

ROLES = ("Euler", "Gauss")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, obj):
    path.write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")


def score(rows, column):
    groups = sorted({r["group"] for r in rows})
    per = {g: [sum(int(r[column]) == int(r["label"]) for r in rows if r["group"] == g),
               sum(r["group"] == g for r in rows)] for g in groups}
    return {"per_group_correct_total": per,
            "group_equal_accuracy": sum(n / d for n, d in per.values()) / len(groups),
            "pooled_accuracy": sum(n for n, _ in per.values()) / sum(d for _, d in per.values())}


def build(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=False)
    # Public, artificial common facts. Stress group reverses the source shortcut.
    common = {"fixture": "synthetic-not-blind", "question": "Does a source shortcut survive reversal?",
              "groups": ["dev-1", "dev-2", "stress"], "primary_metric": "group_equal_accuracy",
              "budget": "one deterministic rule application per row; no training",
              "label_rule_known_in_toy": "int(x1 != x2)", "status": "illustration_only"}
    write_json(out / "common.json", common)
    common_sha = sha(out / "common.json")
    drafts = {"Euler": {"rule": "shortcut", "prediction": "Fails in stress if source association reverses"},
              "Gauss": {"rule": "parity", "prediction": "Stable in all three groups"}}
    # Scripted ordering, not actual independent agent isolation or trusted time.
    for role, draft in drafts.items():
        write_json(out / f"proposal-{role}.json", {**draft, "role": role, "common_sha256": common_sha,
                   "exposure": "scripted_nonblind", "baseline": "truth-table parity",
                   "stop": "withdraw mechanism if a simpler rule is equally accurate"})
    frozen = {role: sha(out / f"proposal-{role}.json") for role in ROLES}
    write_json(out / "freeze.json", {"common_sha256": common_sha, "proposals": frozen,
                                       "independence": "not_established", "reveal_after_both_written": True})
    rows = []
    for group in common["groups"]:
        for repeat in range(2):
            for x1 in (0, 1):
                for x2 in (0, 1):
                    y = int(x1 != x2)
                    z = 1 - y if group == "stress" else y
                    rows.append({"sample": f"{group}-{repeat}-{x1}{x2}", "group": group,
                                 "x1": x1, "x2": x2, "label": y, "shortcut": z,
                                 "euler": z, "gauss": x1 ^ x2, "baseline": (x1 + x2) % 2})
    with (out / "predictions.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    metrics = {k: score(rows, k) for k in ("euler", "gauss", "baseline")}
    write_json(out / "metrics.json", metrics)
    write_json(out / "decision.json", {"critic": "Popper (scripted illustration)",
        "status": "synthetic_refutation", "conclusion": "Reject shortcut generalization; parity matches the simple baseline. No novel algorithm established.",
        "predictions_sha256": sha(out / "predictions.csv"), "metrics_sha256": sha(out / "metrics.json"),
        "executor": "deterministic_python_fixture", "designs": list(ROLES)})
    files = sorted(p.name for p in out.iterdir())
    write_json(out / "manifest.json", {"kind": "synthetic_demo", "files": {n: sha(out / n) for n in files}})
    manifest_sha = sha(out / "manifest.json")
    for role in ROLES + ("Popper",):
        write_json(out / f"receipt-{role}.json", {"recipient": role, "manifest_sha256": manifest_sha,
             "status": "consumed", "provenance": "scripted_fixture_not_authentication"})
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, required=True, help="new output directory; never overwrites")
    build(p.parse_args().out)

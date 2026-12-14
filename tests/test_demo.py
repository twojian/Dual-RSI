import json
import csv
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from demo import build, sha, write_json
from verify import check


class TestSyntheticFixture(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "out"
        with redirect_stdout(StringIO()): build(self.root)

    def test_scores_and_manifest(self):
        m = check(self.root)
        self.assertAlmostEqual(m["euler"]["group_equal_accuracy"], 2/3)
        self.assertEqual(m["gauss"]["group_equal_accuracy"], 1)
        self.assertEqual(m["gauss"], m["baseline"])

    def test_reference_bytes(self):
        reference = Path(__file__).resolve().parents[1] / "examples" / "reference-output"
        self.assertEqual({p.name for p in reference.iterdir()}, {p.name for p in self.root.iterdir()})
        for path in reference.iterdir():
            self.assertEqual(path.read_bytes(), (self.root / path.name).read_bytes(), path.name)

    def test_tampered_prediction(self):
        p = self.root / "predictions.csv"
        p.write_bytes(p.read_bytes() + b"\n")
        with self.assertRaisesRegex(ValueError, "hash mismatch"): check(self.root)

    def test_missing_receipt(self):
        (self.root / "receipt-Gauss.json").unlink()
        with self.assertRaisesRegex(ValueError, "missing"): check(self.root)

    def test_read_not_consumed(self):
        p = self.root / "receipt-Gauss.json"
        r = json.loads(p.read_text()); r["status"] = "read_only"; write_json(p, r)
        with self.assertRaisesRegex(ValueError, "unconsumed"): check(self.root)

    def test_metric_even_if_rehashed(self):
        p = self.root / "metrics.json"
        d = json.loads(p.read_text()); d["euler"]["group_equal_accuracy"] = 1; write_json(p, d)
        m = self.root / "manifest.json"
        manifest = json.loads(m.read_text()); manifest["files"][p.name] = sha(p); write_json(m, manifest)
        with self.assertRaisesRegex(ValueError, "metric recomputation"): check(self.root)

    def refresh_manifest(self):
        # An untrusted sender can recompute every unsigned hash and receipt.
        p = self.root / "manifest.json"
        m = json.loads(p.read_text())
        m["files"] = {n: sha(self.root / n) for n in m["files"]}
        write_json(p, m)
        for role in ("Euler", "Gauss", "Popper"):
            q = self.root / f"receipt-{role}.json"
            receipt = json.loads(q.read_text()); receipt["manifest_sha256"] = sha(p); write_json(q, receipt)

    def test_false_verdict_even_if_rehashed(self):
        p = self.root / "decision.json"
        d = json.loads(p.read_text()); d["conclusion"] = "Euler generalizes and is superior."; d["critic"] = "Euler"
        write_json(p, d); self.refresh_manifest()
        with self.assertRaisesRegex(ValueError, "decision evidence mismatch"): check(self.root)

    def test_duplicate_support_even_with_unique_ids(self):
        p = self.root / "predictions.csv"
        with p.open(newline="") as f: rows = list(csv.DictReader(f))
        rows[2].update({k: rows[1][k] for k in rows[1] if k != "sample"})
        with p.open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)
        q = self.root / "decision.json"; d = json.loads(q.read_text()); d["predictions_sha256"] = sha(p); write_json(q, d)
        self.refresh_manifest()
        with self.assertRaisesRegex(ValueError, "fixture support mismatch"): check(self.root)

    def test_duplicate_json_key_even_if_rehashed(self):
        p = self.root / "decision.json"
        p.write_text(p.read_text().replace('"status": "synthetic_refutation"', '"status": "other", "status": "synthetic_refutation"'))
        self.refresh_manifest()
        with self.assertRaisesRegex(ValueError, "duplicate JSON key"): check(self.root)

    def test_nonfinite_json(self):
        p = self.root / "decision.json"
        p.write_text(p.read_text().replace('"status": "synthetic_refutation"', '"status": NaN'))
        self.refresh_manifest()
        with self.assertRaisesRegex(ValueError, "nonfinite JSON"): check(self.root)

    def test_changed_common_metric(self):
        p = self.root / "common.json"
        d = json.loads(p.read_text()); d["primary_metric"] = "pooled_accuracy"; write_json(p, d)
        # Update proposal and freeze references too, so it is a semantic test.
        frozen = self.root / "freeze.json"; z = json.loads(frozen.read_text()); z["common_sha256"] = sha(p)
        for role in ("Euler", "Gauss"):
            q = self.root / f"proposal-{role}.json"; b = json.loads(q.read_text()); b["common_sha256"] = sha(p); write_json(q,b); z["proposals"][role] = sha(q)
        write_json(frozen, z); self.refresh_manifest()
        with self.assertRaisesRegex(ValueError, "common fixture metadata"): check(self.root)

    def test_changed_proposal(self):
        p = self.root / "proposal-Gauss.json"
        d = json.loads(p.read_text()); d["prediction"] = "Fails everywhere"; write_json(p,d)
        q = self.root / "freeze.json"; z = json.loads(q.read_text()); z["proposals"]["Gauss"] = sha(p); write_json(q,z)
        self.refresh_manifest()
        with self.assertRaisesRegex(ValueError, "proposal mismatch"): check(self.root)

    def test_duplicate_csv_header(self):
        p = self.root / "predictions.csv"
        p.write_bytes(p.read_bytes().replace(b"sample,group,x1,x2", b"sample,group,x1,x1",1))
        self.refresh_manifest()
        with self.assertRaisesRegex(ValueError, "prediction columns"): check(self.root)

    def test_refuse_overwrite(self):
        with self.assertRaises(FileExistsError): build(self.root)

    def test_reject_manifest_scope(self):
        p = self.root / "manifest.json"
        m = json.loads(p.read_text()); m["files"]["../private"] = "0" * 64; write_json(p, m)
        with self.assertRaisesRegex(ValueError, "scope"): check(self.root)


if __name__ == "__main__": unittest.main()

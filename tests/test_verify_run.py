"""Fictitious, isolated evidence bundles: never a physical experiment."""

import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from lab.scripts.audit_experiment import InvalidStudy, _HASH_NAMES, _PRE_HASH_NAMES
from lab.scripts.verify_run import verify_bundle, latency_metrics, compare_tokens, local_file, main


def write_json(root, path, value):
    data = json.dumps(value).encode("utf-8")
    (root / path).write_bytes(data)
    return {"path": path, "sha256": hashlib.sha256(data).hexdigest()}


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()

    def bundle(self, arm="D", origin="externally_measured"):
        preflight = arm in ("A0", "A1")
        key = "condition" if preflight else "scenario"
        names = _PRE_HASH_NAMES if preflight else _HASH_NAMES
        identities, hashes = {}, {}
        for name in names:
            ref = write_json(self.root, name + ".json", {"synthetic": name})
            identities[name] = ref["path"]
            hashes[name] = ref["sha256"]
        declared = {"block_id": "block-1", key: arm, "canary_p99_ms": 3.0,
                    "duration_seconds": 1.0, **hashes}
        raw = {"block_id": "block-1", key: arm, "duration_ns": 10**9,
               "latencies_ns": [1_000_000, 2_000_000, 3_000_000]}
        oracle = None
        if preflight:
            cpu = 0 if arm == "A0" else 1
            raw["observer_cpu_ns"] = cpu * 10**7
            declared["observed_cpu_pct"] = cpu
        else:
            candidate = {} if arm == "A" else {"request-1": [2, 5]}
            raw.update(seed=42, stop_triggered=False, generated_tokens=candidate)
            declared.update(seed=42, stop_triggered=False,
                            accepted_tokens=0 if arm == "A" else 2, e1_tokens_match_oracle=True)
            if arm != "A":
                oracle = write_json(self.root, "oracle.json", {"request-1": [2, 5, 6]})
        return {"schema_version": 1, "origin": origin, "kind": "preflight" if preflight else "run",
                "declaration": declared, "identities": identities,
                "raw": write_json(self.root, "raw.json", raw), "oracle": oracle}

    def change_raw(self, manifest, **changes):
        path = manifest["raw"]["path"]
        obj = json.loads((self.root / path).read_text())
        obj.update(changes)
        manifest["raw"] = write_json(self.root, path, obj)

    def test_reconstruct_metrics_and_prefixes(self):
        r = verify_bundle(self.root, self.bundle())
        self.assertEqual("REVIEW_REQUIRED", r["decision"])
        self.assertEqual(3, r["latency_metrics"]["p99_ms"])
        self.assertTrue(r["latency_metrics"]["sparse_p99_tail"])
        self.assertTrue(r["stored_token_prefixes_match"])
        self.assertEqual(2, r["derived_declaration"]["accepted_tokens"])

    def test_fictitious_origin_is_rejected(self):
        r = verify_bundle(self.root, self.bundle(origin="synthetic"))
        self.assertEqual("NOT_ADMISSIBLE", r["decision"])
        self.assertIn("SYNTHETIC_NOT_EMPIRICAL_EVIDENCE", r["problems"])

    def test_hash_recalculation_and_aggregate_mismatch(self):
        m = self.bundle()
        (self.root / m["identities"]["model_sha256"]).write_text("changed")
        m["declaration"]["canary_p99_ms"] = 2
        m["declaration"]["accepted_tokens"] = 3
        r = verify_bundle(self.root, m)
        for problem in ("ARTIFACT_SHA256_MISMATCH:model_sha256",
                        "AGGREGATE_MISMATCH:canary_p99_ms", "AGGREGATE_MISMATCH:accepted_tokens"):
            self.assertIn(problem, r["problems"])

    def test_raw_tamper_and_path_escape(self):
        m = self.bundle()
        (self.root / "raw.json").write_text("{}")
        with self.assertRaisesRegex(InvalidStudy, "SHA-256"):
            verify_bundle(self.root, m)
        for path in ("../outside", "/absolute", "C:/file", ""):
            with self.assertRaises(InvalidStudy):
                local_file(self.root, path)

    def test_fidelity_divergence_and_no_inference_arm(self):
        m = self.bundle()
        self.change_raw(m, generated_tokens={"request-1": [2, 9]})
        self.assertIn("STORED_TOKEN_SEQUENCE_DIVERGENCE", verify_bundle(self.root, m)["problems"])
        m = self.bundle("A")
        self.assertIsNone(verify_bundle(self.root, m)["stored_token_prefixes_match"])
        self.change_raw(m, generated_tokens={"request-1": [1]})
        self.assertIn("A_HAS_INFERENCE_EVIDENCE", verify_bundle(self.root, m)["problems"])

    def test_preflight_cpu_and_timing(self):
        m = self.bundle("A1")
        self.assertEqual("REVIEW_REQUIRED", verify_bundle(self.root, m)["decision"])
        self.change_raw(m, observer_cpu_ns=20_000_000)
        self.assertIn("AGGREGATE_MISMATCH:observed_cpu_pct", verify_bundle(self.root, m)["problems"])
        m = self.bundle("A0")
        self.change_raw(m, observer_cpu_ns=10_000_000)
        self.assertIn("A0_OBSERVER_CPU_NONZERO", verify_bundle(self.root, m)["problems"])

    def test_invalid_tokens_latencies_and_reused_requests(self):
        self.assertEqual((False, 0), compare_tokens({"x": [2]}, {"y": [2]}))
        self.assertEqual((False, 0), compare_tokens({"x": [1, 2]}, {"x": [1]}))
        for value in (True, -1, 1.2):
            with self.assertRaises(InvalidStudy):
                compare_tokens({"x": [value]}, {"x": [1]})
            with self.assertRaises(InvalidStudy):
                latency_metrics([value], 100)
        self.assertEqual(0.000099, latency_metrics(list(range(1, 101)), 100)["p99_ms"])

    def test_cli_and_invalid_manifest(self):
        m = self.bundle(origin="synthetic")
        write_json(self.root, "verify.json", m)
        self.assertEqual(1, main(["--lab-root", str(self.root), "--manifest", "verify.json"]))
        m = copy.deepcopy(m)
        m["identities"].pop("model_sha256")
        write_json(self.root, "verify.json", m)
        self.assertEqual(2, main(["--lab-root", str(self.root), "--manifest", "verify.json"]))


if __name__ == "__main__":
    unittest.main()

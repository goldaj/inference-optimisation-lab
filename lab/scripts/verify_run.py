"""Read-only, per-run verification of stored evidence; no oracle or model execution."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path, PurePosixPath
from typing import Any

from .audit_experiment import (
    InvalidStudy, MAX_INPUT_BYTES, PRE_KEYS, RUN_KEYS, _HASH_NAMES, _PRE_HASH_NAMES,
    _hash, _id, _int, _keys, _no_duplicate_keys, _numeric, _reject_nonfinite,
)

MANIFEST_KEYS = frozenset(("schema_version", "origin", "kind", "declaration",
                           "identities", "raw", "oracle"))
REF_KEYS = frozenset(("path", "sha256"))
MAX_NS = 10**18
MAX_SAMPLES = 200_000
MAX_TOKEN_ID = 2**32-1
MAX_REQUESTS = 20_000
MAX_TOKENS = 200_000


def local_file(root: Path, relative: Any) -> Path:
    """Resolve existing regular files inside a trusted, explicitly selected lab."""
    if not root.is_absolute() or not root.is_dir():
        raise InvalidStudy("lab-root must be an existing absolute directory")
    if not isinstance(relative, str) or not relative or ":" in relative or "\\" in relative:
        raise InvalidStudy("expected a relative POSIX-style path")
    path = PurePosixPath(relative)
    if path.is_absolute() or ".." in path.parts or not path.parts:
        raise InvalidStudy("path escapes laboratory")
    canonical = root.resolve()
    target = (canonical / path).resolve()
    if not target.is_relative_to(canonical) or not target.is_file():
        raise InvalidStudy("expected a regular file inside laboratory")
    return target


def sha256_file(path: Path) -> str:
    """Stream large identity artifacts without loading their contents into memory."""
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_json(path: Path, expected_sha: str | None = None) -> Any:
    with path.open("rb") as handle:
        raw = handle.read(MAX_INPUT_BYTES + 1)
    if len(raw) > MAX_INPUT_BYTES:
        raise InvalidStudy("raw JSON exceeds offline size bound")
    if expected_sha is not None and hashlib.sha256(raw).hexdigest() != expected_sha:
        raise InvalidStudy("raw evidence SHA-256 mismatch")
    return json.loads(raw.decode("utf-8"), object_pairs_hook=_no_duplicate_keys,
                      parse_constant=_reject_nonfinite)


def read_ref(root: Path, obj: Any) -> tuple[Path, Any]:
    ref = _keys(obj, REF_KEYS, "raw evidence reference")
    path = local_file(root, ref["path"])
    return path, read_json(path, _hash(ref["sha256"], "raw.sha256"))


def latency_metrics(values: Any, duration_ns: int) -> dict:
    if not isinstance(values, list) or not 1 <= len(values) <= MAX_SAMPLES:
        raise InvalidStudy("latencies_ns must be a nonempty bounded list")
    ordered = sorted(_int(x, "latency_ns", high=duration_ns) for x in values)
    n = len(ordered)
    def quantile(p: int) -> float:
        return ordered[(p*n + 99)//100 - 1] / 1_000_000
    return {"count": n, "p50_ms": quantile(50), "p95_ms": quantile(95),
            "p99_ms": quantile(99), "max_ms": ordered[-1] / 1_000_000,
            "sparse_p99_tail": n < 1000}


def token_map(obj: Any) -> dict[str, list[int]]:
    if not isinstance(obj, dict) or len(obj) > MAX_REQUESTS:
        raise InvalidStudy("token evidence must be a bounded request-to-token mapping")
    total = 0
    for request, tokens in obj.items():
        _id(request, "request ID")
        if not isinstance(tokens, list):
            raise InvalidStudy("token sequence must be a list")
        total += len(tokens)
        if total > MAX_TOKENS:
            raise InvalidStudy("token evidence exceeds offline count bound")
        for token in tokens:
            _int(token, "token ID", high=MAX_TOKEN_ID)
    return obj


def compare_tokens(candidate: Any, oracle: Any) -> tuple[bool, int]:
    """Compare prefixes per request: a run can end mid-generation at its deadline."""
    generated = token_map(candidate)
    reference = token_map(oracle)
    if not reference or not any(reference.values()):
        raise InvalidStudy("nonempty stored oracle sequences required")
    matched = 0
    ok = True
    for request, tokens in generated.items():
        expected = reference.get(request)
        if expected is None or tokens != expected[:len(tokens)]:
            ok = False
        else:
            matched += len(tokens)
    return ok, matched


def verify_bundle(root: Path, manifest: Any) -> dict:
    """Reconstruct metrics and compare against a single v2 study declaration.

    The caller supplies recorded files, including separately stored oracle
    output. Hash equality and token comparison are not proof of authenticity,
    independence, or correct oracle execution.
    """
    m = _keys(manifest, MANIFEST_KEYS, "evidence manifest")
    if _int(m["schema_version"], "schema_version") != 1:
        raise InvalidStudy("unsupported evidence manifest schema")
    if m["origin"] not in ("synthetic", "externally_measured"):
        raise InvalidStudy("explicit origin required")
    if m["kind"] not in ("run", "preflight"):
        raise InvalidStudy("kind must be run or preflight")
    is_run = m["kind"] == "run"
    key = "scenario" if is_run else "condition"
    names = _HASH_NAMES if is_run else _PRE_HASH_NAMES
    declared = _keys(m["declaration"], RUN_KEYS if is_run else PRE_KEYS, "declaration")
    block = _id(declared["block_id"], "block_id")
    arm = declared[key]
    if arm not in (("A", "B", "C", "D") if is_run else ("A0", "A1")):
        raise InvalidStudy("unexpected scenario or condition")

    _numeric(declared["canary_p99_ms"], "declared.canary_p99_ms")
    _numeric(declared["duration_seconds"], "declared.duration_seconds", low=1e-6)
    identity_paths = _keys(m["identities"], frozenset(names), "identity files")
    issues = []
    derived = dict(declared)
    for name in sorted(names):
        claimed = _hash(declared[name], name)
        actual = sha256_file(local_file(root, identity_paths[name]))
        derived[name] = actual
        if actual != claimed:
            issues.append("ARTIFACT_SHA256_MISMATCH:" + name)

    raw_path, raw = read_ref(root, m["raw"])
    common = ("block_id", key, "duration_ns", "latencies_ns")
    extra = ("seed", "stop_triggered", "generated_tokens") if is_run else ("observer_cpu_ns",)
    raw = _keys(raw, frozenset(common + extra), "raw run")
    if raw["block_id"] != block or raw[key] != arm:
        raise InvalidStudy("raw evidence block or arm mismatch")
    duration_ns = _int(raw["duration_ns"], "duration_ns", low=1000, high=MAX_NS)
    latencies = latency_metrics(raw["latencies_ns"], duration_ns)
    derived["canary_p99_ms"] = latencies["p99_ms"]
    derived["duration_seconds"] = duration_ns / 1_000_000_000
    checked = ["canary_p99_ms", "duration_seconds"]
    e1 = None
    if is_run:
        _int(declared["accepted_tokens"], "declared.accepted_tokens")
        _int(declared["seed"], "declared.seed", high=2**64-1)
        if type(declared["stop_triggered"]) is not bool or type(declared["e1_tokens_match_oracle"]) is not bool:
            raise InvalidStudy("declared stop and fidelity flags must be booleans")
        derived["seed"] = _int(raw["seed"], "raw.seed", high=2**64-1)
        if type(raw["stop_triggered"]) is not bool:
            raise InvalidStudy("raw stop flag must be boolean")
        derived["stop_triggered"] = raw["stop_triggered"]
        generated = token_map(raw["generated_tokens"])
        if arm == "A":
            if generated or m["oracle"] is not None:
                issues.append("A_HAS_INFERENCE_EVIDENCE")
            derived["accepted_tokens"] = 0
        else:
            oracle_path, oracle = read_ref(root, m["oracle"])
            if oracle_path == raw_path:
                raise InvalidStudy("oracle and candidate evidence must be separate files")
            e1, accepted = compare_tokens(generated, oracle)
            derived["e1_tokens_match_oracle"] = e1
            derived["accepted_tokens"] = accepted
            checked.append("e1_tokens_match_oracle")
            if not e1:
                issues.append("STORED_TOKEN_SEQUENCE_DIVERGENCE")
        checked.extend(("seed", "stop_triggered", "accepted_tokens"))
    else:
        if m["oracle"] is not None:
            raise InvalidStudy("preflight cannot have an oracle")
        _numeric(declared["observed_cpu_pct"], "declared.observed_cpu_pct")
        cpu_ns = _int(raw["observer_cpu_ns"], "observer_cpu_ns", high=duration_ns)
        if arm == "A0" and cpu_ns:
            issues.append("A0_OBSERVER_CPU_NONZERO")
        derived["observed_cpu_pct"] = 100 * cpu_ns / duration_ns
        checked.append("observed_cpu_pct")

    for field in checked:
        if declared[field] != derived[field]:
            issues.append("AGGREGATE_MISMATCH:" + field)
    if m["origin"] == "synthetic":
        issues.append("SYNTHETIC_NOT_EMPIRICAL_EVIDENCE")
    return {
        "schema_version": 1, "kind": m["kind"], "block_id": block, key: arm,
        "decision": "NOT_ADMISSIBLE" if issues else "REVIEW_REQUIRED",
        "problems": sorted(set(issues)), "latency_metrics": latencies,
        "stored_token_prefixes_match": e1, "derived_declaration": derived,
        "limitations": [
            "File hashes and stored token prefixes were compared, not generated by this tool.",
            "No proof of authentic measurement, independent oracle execution, request completeness or pre-registration.",
            "No QoS certification, statistical independence or authorization to allocate resources.",
            "REVIEW_REQUIRED must be followed by study-level audit and external review.",
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lab-root", type=Path, required=True)
    parser.add_argument("--manifest", required=True, help="Relative manifest path within lab root")
    args = parser.parse_args(argv)
    try:
        report = verify_bundle(args.lab_root, read_json(local_file(args.lab_root, args.manifest)))
    except (ValueError, OSError, UnicodeError, RecursionError, OverflowError) as exc:
        print(json.dumps({"decision": "INVALID_INPUT", "error": str(exc)}))
        return 2
    print(json.dumps(report, indent=2, allow_nan=False))
    return 0 if report["decision"] == "REVIEW_REQUIRED" else 1


if __name__ == "__main__":
    sys.exit(main())

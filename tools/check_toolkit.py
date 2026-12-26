import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

PIN = "e5041c177f31f4f46d03eabd664e2c9ba9bf826f"
ROOT = Path(__file__).resolve().parents[1]
TOOLKIT = os.environ.get("AGENT_TOOLKIT_DIR")


def blob(path):
    return subprocess.check_output(
        ["git", "--no-replace-objects", "-C", TOOLKIT, "cat-file", "blob", PIN + ":" + path],
        env={**os.environ, "GIT_ALLOW_PROTOCOL": "", "GIT_NO_LAZY_FETCH": "1"},
    )


def entry(capability, path):
    catalog = json.loads(blob("catalog/capabilities.json"))
    if not any(item["id"] == capability and item["status"] == "available"
               and path in item["entrypoints"] for item in catalog["capabilities"]):
        raise ValueError(f"Missing pinned entry: {capability}")
    return blob(path)

# Read reviewed sources as Git stored them. Refuse unreviewed working copies.
SOURCES = [
    "lab/scripts/verify_run.py",
    "lab/scripts/audit_experiment.py"
]


def verify_sources(root):
    for name in SOURCES:
        data = subprocess.check_output(
            ["git", "--no-replace-objects", "-C", str(ROOT), "cat-file", "blob", "HEAD:" + name],
            env={**os.environ, "GIT_ALLOW_PROTOCOL": "", "GIT_NO_LAZY_FETCH": "1"},
        )
        if (ROOT / name).read_bytes().replace(b"\r\n", b"\n") != data.replace(b"\r\n", b"\n"):
            raise ValueError(f"Local changes to {name}")
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)


def compare(work, sources):
    key, folder, module = "stored-inference-evidence", "inference-evidence", "evidence_metrics"
    prefix = f"tools/ai/{folder}/"
    target = work / folder
    tests = target / "tests"
    tests.mkdir(parents=True)
    (target / (module + ".py")).write_bytes(entry(key, prefix + module + ".py"))
    script = tests / "compare_source.py"
    script.write_bytes(blob(prefix + "tests/compare_source.py"))
    subprocess.run([sys.executable, "-B", "-E", "-s", str(script), *sources], cwd=work, check=True)


def main():
    if not TOOLKIT:
        sys.exit("Set AGENT_TOOLKIT_DIR to a trusted local clone")
    with TemporaryDirectory() as directory:
        work = Path(directory)
        root = work / "sources"
        verify_sources(root)
        compare(work, [root / name for name in SOURCES])


if __name__ == "__main__":
    main()

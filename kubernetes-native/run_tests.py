"""Run syntax checks and offline guardrail tests; no Kubernetes connection."""
from pathlib import Path
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
CASES = [
    ("syntax", ["--syntax-check"], 0, None),
    ("render", [], 0, "failed=0"),
    ("refuse system namespace", ["-e", json.dumps({"target_namespace":"kube-system"})], 2, "Invalid"),
    ("refuse unconfirmed live apply", ["-e", json.dumps({"run_mode":"apply"})], 2, "explicit"),
    ("refuse check without --check", ["-e", json.dumps({"run_mode":"check"})], 2, "explicit"),
]

def main():
    failures = []
    for play in ("application-deployment/deploy.yml", "network-policy-deployment/policy.yml"):
        for label, extra, expected, marker in CASES:
            try:
                result = subprocess.run(["ansible-playbook","-i","localhost,",play,*extra],
                    cwd=ROOT, capture_output=True, text=True, timeout=60)
                output = result.stdout + result.stderr
                if result.returncode != expected or (marker is not None and marker not in output):
                    failures.append(f"{play}, {label}: expected {expected}, got {result.returncode}\n{output}")
                else:
                    print(f"PASS {play}: {label}")
            except (OSError, subprocess.TimeoutExpired) as exc:
                failures.append(f"{play}, {label}: {type(exc).__name__}")
    print(f"10 cases; unexpected failures: {len(failures)}")
    for failure in failures:
        print(failure, file=sys.stderr)
    return int(bool(failures))

if __name__ == "__main__":
    raise SystemExit(main())

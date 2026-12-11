"""Compare approved pre/post normalized network health snapshots."""

import argparse, json, sys, ipaddress
from datetime import datetime
from pathlib import Path

KINDS = ("bgp", "interfaces", "routes", "vpn", "probes")


def epoch(s):
    d = datetime.fromisoformat(s.replace("Z", "+00:00"))
    if d.tzinfo is None:
        raise ValueError("Time zone required")
    return d.timestamp()


def validate(before, after, policy):
    if epoch(after["timestamp"]) <= epoch(before["timestamp"]):
        raise ValueError("Post snapshot must be newer")
    findings = []

    def add(status, kind, key, detail):
        findings.append(dict(status=status, kind=kind, id=key, detail=detail))

    # Explicit required inventory prevents an empty data set becoming green.
    for kind in KINDS:
        expected = policy["required"][kind]
        if not isinstance(expected, dict):
            raise ValueError("Invalid inventory")
        a, b = before.get(kind, {}), after.get(kind, {})
        for key, want in expected.items():
            if (
                key not in a
                or key not in b
                or a[key] in (None, "unknown")
                or b[key] in (None, "unknown")
            ):
                add(
                    "UNKNOWN",
                    kind,
                    key,
                    "Required baseline or post-change evidence unavailable",
                )
                continue
            if a[key] != want:
                add("WARN", kind, key, "Baseline does not meet approved desired state")
            if b[key] != want:
                add(
                    "FAIL",
                    kind,
                    key,
                    "Post-change value differs from approved desired state",
                )
            else:
                add("PASS", kind, key, "Post-change matches approved desired state")
        # Detect unexpected route drift even outside the explicitly required list.
        if kind == "routes":
            approved = set(policy.get("allowed_route_changes", []))
            for key in sorted(set(a) | set(b)):
                ipaddress.ip_network(key)
                if a.get(key) != b.get(key) and key not in approved:
                    add("FAIL", kind, key, "Unexpected next-hop/route presence change")
    if not any(policy["required"][kind] for kind in KINDS):
        add("UNKNOWN", "collection", "all", "No required checks")
    return findings


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--demo", action="store_true")
    p.add_argument("--before", type=Path)
    p.add_argument("--after", type=Path)
    p.add_argument("--policy", type=Path)
    p.add_argument("--output", type=Path)
    a = p.parse_args(argv)
    base = Path(__file__).parent / "examples"
    if not a.demo and not all((a.before, a.after, a.policy)):
        p.error("Explicit snapshots and policy required")
    try:
        paths = (
            [base / n for n in ("pre.json", "post.json", "policy.json")]
            if a.demo
            else [a.before, a.after, a.policy]
        )
        rows = validate(*(json.loads(x.read_text(encoding="utf-8-sig")) for x in paths))
        if a.output:
            with a.output.open("x", encoding="utf-8") as f:
                json.dump(rows, f, indent=2)
        for r in rows:
            print(f"[{r['status']}] {r['kind']}/{r['id']}: {r['detail']}")
        return (
            2
            if any(r["status"] == "UNKNOWN" for r in rows)
            else 1
            if any(r["status"] != "PASS" for r in rows)
            else 0
        )
    except (ValueError, OSError, TypeError, KeyError):
        print("UNKNOWN: invalid snapshot, policy or report path.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

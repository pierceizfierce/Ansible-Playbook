"""Offline, conservative Cisco IOS/IOS-XE configuration evidence checks."""

import argparse
import json
import re
import sys
from pathlib import Path


def parse(text):
    # Only analyze full, normalized show running-config exports. A truncated
    # command result cannot prove that a control is missing.
    lines = text.splitlines()
    if (
        not any(re.match(r"^hostname\s+\S+$", x) for x in lines)
        or not lines
        or lines[-1].strip() != "end"
    ):
        raise ValueError("Full configuration with hostname and end marker required")
    global_lines, vty = [], []
    current = None
    for line in lines:
        if line.startswith("banner "):
            # IOS supports multiple delimiter encodings. Fail closed rather than
            # accidentally interpreting banner text as executable configuration.
            raise ValueError("Remove banners from an approved sanitized export")
        if not line.strip() or line.strip() == "!":
            current = None if line.startswith("!") else current
            continue
        if line.startswith((" ", "\t")):
            if current is not None:
                current.append(line.strip())
        else:
            current = [] if re.fullmatch(r"line vty \d+(?: \d+)?", line) else None
            if current is not None:
                vty.append(current)
            else:
                global_lines.append(line)
    return global_lines, vty


def audit(text, policy):
    globals_, vtys = parse(text)
    findings = []

    def add(control, ok, detail):
        findings.append(
            dict(control=control, status="PASS" if ok else "FAIL", detail=detail)
        )

    def match(pattern):
        return any(re.fullmatch(pattern, line) for line in globals_)

    add("SSH_V2", match(r"ip ssh version 2"), "Explicit SSH version 2 configured")
    add(
        "AAA_LOCAL_FALLBACK",
        "aaa new-model" in globals_
        and match(r"aaa authentication login default (?:group \S+ )?local"),
        "Default AAA login method includes local fallback; test real access separately",
    )
    add(
        "NTP",
        all(
            any(
                re.fullmatch(r"ntp server " + re.escape(server) + r"(?: .*)?", line)
                for line in globals_
            )
            for server in policy["ntp_servers"]
        ),
        "All approved NTP servers explicitly configured",
    )
    add(
        "SYSLOG",
        all(
            any(
                re.fullmatch(r"logging host " + re.escape(server) + r"(?: .*)?", line)
                for line in globals_
            )
            for server in policy["syslog_servers"]
        ),
        "All approved syslog destinations explicitly configured",
    )
    add(
        "SNMP_GROUP",
        match(r"snmp-server group \S+ v3 priv(?: .*)?"),
        "SNMPv3 privacy group exists; user/auth algorithms not proven",
    )
    add(
        "NO_COMMUNITY",
        not any(line.startswith("snmp-server community ") for line in globals_),
        "No explicit SNMP community line",
    )
    add(
        "VTY_SSH_ONLY",
        bool(vtys)
        and all(
            [x for x in b if x.startswith("transport input ")]
            == ["transport input ssh"]
            for b in vtys
        ),
        "Each observed VTY block explicitly permits only SSH",
    )
    add(
        "VTY_ACL",
        bool(vtys)
        and all(
            any(
                re.fullmatch(
                    r"access-class "
                    + re.escape(policy["vty_acl"])
                    + r" in(?: vrf-also)?",
                    l,
                )
                for l in b
            )
            for b in vtys
        ),
        "Each observed VTY references the approved inbound ACL; ACL contents not evaluated",
    )
    return findings


def run(path, policy):
    try:
        return audit(path.read_text(encoding="utf-8-sig"), policy)
    except (OSError, ValueError, KeyError, TypeError):
        return [
            dict(
                control="COLLECTION",
                status="UNKNOWN",
                detail="Missing, malformed or unsupported configuration evidence",
            )
        ]


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--demo", action="store_true")
    g.add_argument("--config", type=Path)
    p.add_argument("--policy", type=Path)
    p.add_argument("--output", type=Path)
    a = p.parse_args(argv)
    base = Path(__file__).parent / "examples"
    try:
        policy = json.loads(
            (a.policy or base / "policy.json").read_text(encoding="utf-8-sig")
        )
        if (
            not all(
                isinstance(policy[k], list)
                and policy[k]
                and all(isinstance(x, str) and x for x in policy[k])
                for k in ("ntp_servers", "syslog_servers")
            )
            or not policy["vty_acl"]
        ):
            raise ValueError("Invalid policy")
        result = run(base / "atlas-edge.cfg" if a.demo else a.config, policy)
        if a.output:
            with a.output.open("x", encoding="utf-8") as f:
                json.dump(result, f, indent=2)
        for item in result:
            print(f"[{item['status']}] {item['control']}: {item['detail']}")
        return (
            2
            if any(x["status"] == "UNKNOWN" for x in result)
            else 1
            if any(x["status"] == "FAIL" for x in result)
            else 0
        )
    except (OSError, ValueError, KeyError, TypeError):
        print("Unable to load policy or write report.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

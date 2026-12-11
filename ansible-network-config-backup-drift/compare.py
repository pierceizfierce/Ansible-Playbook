"""Detect IOS configuration drift without printing configuration lines."""

import argparse, difflib, json, re, sys
from pathlib import Path

VOLATILE = (
    r"! Last configuration change at .*",
    r"! NVRAM config last updated at .*",
    r"Building configuration\.\.\.",
    r"Current configuration\s*:\s*\d+ bytes",
)


def normalize(text):
    # Drop only recognized volatile metadata; preserve order and all actual
    # configuration, including secrets, but never output the lines themselves.
    lines = [
        x.rstrip()
        for x in text.splitlines()
        if not any(re.fullmatch(p, x) for p in VOLATILE)
    ]
    if (
        not lines
        or lines[-1].strip() != "end"
        or not any(re.fullmatch(r"hostname \S+", x) for x in lines)
    ):
        raise ValueError("Incomplete configuration")
    return lines


def category(line):
    s = line.strip()
    if re.match(
        r"(?:no )?(?:username|enable secret|password|snmp-server community|snmp-server user|key-string|tacacs server|radius server)",
        s,
    ):
        return "credential-or-identity"
    if re.match(r"(?:no )?(?:ip route|ipv6 route|router |neighbor |network )", s):
        return "routing"
    if re.match(
        r"(?:no )?(?:interface |shutdown|description |ip address|switchport)", s
    ):
        return "interface"
    if re.match(
        r"(?:no )?(?:ip access-list|access-list|permit |deny |access-class|transport input)",
        s,
    ):
        return "access-policy"
    return "other"


def compare(before, after):
    old, new = normalize(before), normalize(after)
    # SequenceMatcher preserves reordering as changes rather than sorting ACLs.
    groups = {}
    for action, i, j, k, l in difflib.SequenceMatcher(
        a=old, b=new, autojunk=False
    ).get_opcodes():
        if action == "equal":
            continue
        for line in old[i:j] + new[k:l]:
            name = category(line)
            groups[name] = groups.get(name, 0) + 1
    return {
        "changed": old != new,
        "categories": groups,
        "old_line_count": len(old),
        "new_line_count": len(new),
        "note": "Counts reflect changed line occurrences, not semantic impact. Inspect original privately.",
    }


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--demo", action="store_true")
    p.add_argument("--before", type=Path)
    p.add_argument("--after", type=Path)
    p.add_argument("--output", type=Path)
    a = p.parse_args(argv)
    if a.demo and (a.before or a.after) or not a.demo and not (a.before and a.after):
        p.error("Use demo or before and after")
    try:
        base = Path(__file__).parent / "examples"
        paths = (
            (base / "baseline.cfg", base / "current.cfg")
            if a.demo
            else (a.before, a.after)
        )
        # Limit input size before diff: protects a small offline reviewer.
        if any(x.stat().st_size > 2_000_000 for x in paths):
            raise ValueError("Input too large")
        report = compare(*(x.read_text(encoding="utf-8-sig") for x in paths))
        if a.output:
            with a.output.open("x", encoding="utf-8") as f:
                json.dump(report, f, indent=2)
        print(json.dumps(report, indent=2))
        return 1 if report["changed"] else 0
    except (OSError, ValueError, TypeError):
        print(
            "UNKNOWN: configuration unavailable, too large or incomplete.",
            file=sys.stderr,
        )
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

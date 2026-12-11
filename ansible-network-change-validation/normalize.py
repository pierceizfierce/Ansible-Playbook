"""Limited IOS/IOS-XE text adapter for BGP summary and IP interface brief."""

import ipaddress, re


def bgp_summary(text):
    # For conventional IPv4 show ip bgp summary only. A numeric State/PfxRcd
    # signifies established; nonnumeric state is not proof of convergence.
    result = {}
    if "State/PfxRcd" not in text:
        raise ValueError("Unexpected BGP output")
    for line in text.splitlines():
        cols = line.split()
        if len(cols) < 10:
            continue
        try:
            ip = str(ipaddress.IPv4Address(cols[0]))
        except ValueError:
            continue
        if ip in result:
            raise ValueError("Duplicate peer")
        state = " ".join(cols[9:])
        result[ip] = (
            "established"
            if state.isdecimal()
            else "down"
            if state in ("Idle", "Active", "Connect", "OpenSent", "OpenConfirm")
            else "unknown"
        )
    return result


def interface_brief(text):
    if "IP-Address" not in text or "Protocol" not in text:
        raise ValueError("Unexpected interface output")
    result = {}
    for line in text.splitlines():
        match = re.fullmatch(
            r"(\S+)\s+\S+\s+(?:YES|NO)\s+\S+\s+(up|down|administratively down)\s+(up|down)",
            line.strip(),
        )
        if match:
            name, state, protocol = match.groups()
            if name in result:
                raise ValueError("Duplicate interface")
            result[name] = "up" if state == protocol == "up" else "down"
    return result


def merge_capture(capture, supplement):
    # Supplement must be the same device and same collection timestamp. A
    # route/VPN/probe analyst must normalize platform-specific evidence.
    if capture["timestamp"] != supplement["timestamp"] or len(capture["stdout"]) != 4:
        raise ValueError("Mismatched capture or incomplete command collection")
    bgp = bgp_summary(capture["stdout"][0])
    interfaces = interface_brief(capture["stdout"][1])
    if not bgp or not interfaces:
        raise ValueError("No parsed BGP or interface evidence")
    for key in ("routes", "vpn", "probes"):
        if not isinstance(supplement[key], dict):
            raise ValueError("Invalid supplement")
    return dict(
        timestamp=capture["timestamp"],
        bgp=bgp,
        interfaces=interfaces,
        routes=supplement["routes"],
        vpn=supplement["vpn"],
        probes=supplement["probes"],
    )


def main(argv=None):
    import argparse, json, sys
    from pathlib import Path

    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--capture", type=Path, required=True)
    p.add_argument("--supplement", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args(argv)
    try:
        result = merge_capture(
            *(
                json.loads(x.read_text(encoding="utf-8-sig"))
                for x in (a.capture, a.supplement)
            )
        )
        with a.output.open("x", encoding="utf-8") as f:
            json.dump(result, f, indent=2)
        return 0
    except (OSError, ValueError, TypeError, KeyError):
        print("UNKNOWN: invalid/mismatched capture or output path.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

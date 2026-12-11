import unittest, json
from pathlib import Path
from copy import deepcopy
import validate as v
import normalize as n

BASE = Path(v.__file__).parent / "examples"
A, B, P = [
    json.loads((BASE / x).read_text(encoding="utf-8-sig"))
    for x in ("pre.json", "post.json", "policy.json")
]


class Tests(unittest.TestCase):
    def test_demo(self):
        r = v.validate(A, B, P)
        self.assertEqual(sum(x["status"] == "FAIL" for x in r), 4)

    def test_missing(self):
        b = deepcopy(B)
        b.pop("vpn")
        self.assertTrue(any(x["status"] == "UNKNOWN" for x in v.validate(A, b, P)))

    def test_same_time(self):
        with self.assertRaises(ValueError):
            v.validate(A, A, P)

    def test_bgp(self):
        self.assertEqual(
            n.bgp_summary(
                "Neighbor V AS MsgRcvd MsgSent TblVer InQ OutQ Up/Down State/PfxRcd\n192.0.2.2 4 64520 1 1 0 0 0 00:03:00 5"
            ),
            {"192.0.2.2": "established"},
        )

    def test_interface(self):
        self.assertEqual(
            n.interface_brief(
                "Interface IP-Address OK? Method Status Protocol\nGi0/0 192.0.2.1 YES manual administratively down down"
            ),
            {"Gi0/0": "down"},
        )

    def test_invalid(self):
        with self.assertRaises(ValueError):
            n.bgp_summary("% Authorization failed")

    def test_merge_capture(self):
        raw = json.loads((BASE / "raw-pre.json").read_text(encoding="utf-8-sig"))
        supplement = json.loads(
            (BASE / "supplement-pre.json").read_text(encoding="utf-8-sig")
        )
        self.assertEqual(n.merge_capture(raw, supplement), A)
        supplement["timestamp"] = "2026-12-09T12:01:00Z"
        with self.assertRaises(ValueError):
            n.merge_capture(raw, supplement)

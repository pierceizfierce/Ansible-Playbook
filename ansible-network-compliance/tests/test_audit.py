import unittest
import json
from pathlib import Path
import audit as a

BASE = Path(a.__file__).parent / "examples"
TEXT = (BASE / "atlas-edge.cfg").read_text()
POLICY = json.loads((BASE / "policy.json").read_text())


class Tests(unittest.TestCase):
    def test_demo(self):
        r = a.audit(TEXT, POLICY)
        self.assertEqual(
            {x["control"] for x in r if x["status"] == "FAIL"},
            {"SYSLOG", "VTY_SSH_ONLY", "VTY_ACL"},
        )

    def test_truncated(self):
        with self.assertRaises(ValueError):
            a.audit(TEXT.replace("end", ""), POLICY)

    def test_legacy_community(self):
        t = TEXT.replace("end", "snmp-server community mock\nend")
        self.assertEqual(
            next(
                x["status"]
                for x in a.audit(t, POLICY)
                if x["control"] == "NO_COMMUNITY"
            ),
            "FAIL",
        )

    def test_banner(self):
        with self.assertRaises(ValueError):
            a.audit(TEXT.replace("end", "banner motd #\nend"), POLICY)

    def test_missing_file(self):
        self.assertEqual(a.run(BASE / "missing.cfg", POLICY)[0]["status"], "UNKNOWN")

    def test_no_raw_secrets(self):
        t = TEXT.replace("end", "snmp-server community mock-secret\nend")
        self.assertNotIn("mock-secret", json.dumps(a.audit(t, POLICY)))

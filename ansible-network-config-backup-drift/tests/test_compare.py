import unittest, json
from pathlib import Path
import compare as c

BASE = Path(c.__file__).parent / "examples"
A = (BASE / "baseline.cfg").read_text(encoding="utf-8-sig")
B = (BASE / "current.cfg").read_text(encoding="utf-8-sig")


class Tests(unittest.TestCase):
    def test_drift(self):
        r = c.compare(A, B)
        self.assertTrue(r["changed"])
        self.assertIn("routing", r["categories"])
        self.assertIn("access-policy", r["categories"])

    def test_identical(self):
        self.assertFalse(c.compare(A, A)["changed"])

    def test_metadata(self):
        self.assertFalse(
            c.compare(A, "! Last configuration change at mock\n" + A)["changed"]
        )

    def test_order(self):
        self.assertTrue(
            c.compare(A, A.replace(" permit tcp", " deny ip any any\n permit tcp", 1))[
                "changed"
            ]
        )

    def test_truncated(self):
        with self.assertRaises(ValueError):
            c.compare(A, "hostname atlas")

    def test_secret(self):
        r = c.compare(A, A.replace("end", "username atlas secret mock-only\nend"))
        self.assertNotIn("mock-only", json.dumps(r))
        self.assertTrue(r["changed"])

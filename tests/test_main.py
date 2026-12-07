"""Local tests for the entry program (stdlib unittest, no network)."""

import hashlib
import os
import subprocess
import sys
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = "/output/entry.txt"


class TestEntry(unittest.TestCase):
    def test_run_writes_valid_entry(self):
        if os.path.exists(OUT):
            os.remove(OUT)
        r = subprocess.run(
            [sys.executable, os.path.join(REPO, "main.py")],
            capture_output=True, text=True, timeout=30,
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        with open(OUT, encoding="utf-8") as f:
            text = f.read()
        self.assertTrue(1 <= len(text) <= 1000, f"length {len(text)}")
        self.assertTrue(text.strip(), "must not be only whitespace")
        for key in ("TEMPLATE", "CHARACTER LOCK", "SOUND LOCK",
                    "QUALITY LOCK", "WORKFLOW", "TOOLS", "SCENES", "Milo",
                    "seed 4721", "9:16", "24fps"):
            self.assertIn(key, text, f"missing section/keyword: {key}")

    def test_run_is_deterministic(self):
        subprocess.run([sys.executable, os.path.join(REPO, "main.py")],
                       check=True, capture_output=True, timeout=30)
        with open(OUT, "rb") as f:
            first = hashlib.sha256(f.read()).hexdigest()
        subprocess.run([sys.executable, os.path.join(REPO, "main.py")],
                       check=True, capture_output=True, timeout=30)
        with open(OUT, "rb") as f:
            second = hashlib.sha256(f.read()).hexdigest()
        self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()

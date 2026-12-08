#!/usr/bin/env python3
"""Local checks: the line is valid, tight, and the run is deterministic."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


class EntryTest(unittest.TestCase):
    def run_entry(self) -> bytes:
        with tempfile.TemporaryDirectory() as out_dir:
            env = {**os.environ, "MAKEFUN_OUTPUT_DIR": out_dir}
            subprocess.run(
                [sys.executable, str(ROOT / "main.py")],
                check=True,
                env=env,
                timeout=10,
            )
            return (Path(out_dir) / "entry.txt").read_bytes()

    def test_line_is_valid(self) -> None:
        text = self.run_entry().decode("utf-8")
        self.assertEqual(text, text.strip())
        self.assertGreaterEqual(len(text), 1)
        self.assertLessEqual(len(text), 280)
        self.assertNotIn(chr(10), text)
        self.assertGreaterEqual(len(text.split()), 5)
        self.assertTrue(text.endswith("."))

    def test_two_runs_match(self) -> None:
        self.assertEqual(self.run_entry(), self.run_entry())


if __name__ == "__main__":
    unittest.main()

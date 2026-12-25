"""Check the fixed observations and the offline command using standard Python."""
import csv
from datetime import date
from decimal import Decimal
import hashlib
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parent
SEASONS = [f"{y}-{(y + 1) % 100:02d}" for y in range(2010, 2023)]


class Snapshot(unittest.TestCase):
    def rows(self, name, digest):
        path = ROOT / "data" / name
        raw = path.read_bytes().replace(b"\r\n", b"\n")
        self.assertEqual(hashlib.sha256(raw).hexdigest(), digest)
        rows = list(csv.reader(raw.decode("utf-8").splitlines()))[1:]
        self.assertEqual([r[0] for r in rows], SEASONS)
        for row in rows:
            value, low, high = map(Decimal, row[-3:])
            self.assertTrue(0 <= low <= value <= high)
        return rows

    def test_coverage(self):
        rows = self.rows("coverage.csv",
                         "fd094b4bcdfc04a4699830ab5853d9cd939e6b898aeadb4047706608ce720efd")
        self.assertTrue(all(Decimal(row[-1]) <= 100 for row in rows))

    def test_hospitalizations(self):
        rows = self.rows("hospitalizations.csv",
                         "4447c3f6f248a7644478829dc4ce4bbcabfd348e0fb03ad44fcceb32c00c8f8e")
        for year, row in enumerate(rows, 2010):
            self.assertEqual(date.fromisoformat(row[1]), date(year, 10, 1))
            end = date(2022, 6, 11) if year == 2021 else date(year + 1, 4, 30)
            self.assertEqual(date.fromisoformat(row[2]), end)

    def test_command(self):
        result = subprocess.run([sys.executable, "-I", "-S", "-B", str(ROOT / "report.py")],
                                check=True, capture_output=True, text=True, timeout=15)
        self.assertEqual(result.stderr, "")
        lines = [s for s in result.stdout.splitlines() if s[:4].isdigit()]
        self.assertEqual([s[:7] for s in lines], SEASONS * 2)
        self.assertIn("43.0  [42.6, 43.4]", lines[0])
        self.assertIn("2022-06-11   17.5  [17.0, 18.0]", lines[-2])


if __name__ == "__main__":
    unittest.main()

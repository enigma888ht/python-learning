import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "pashmal_agha" / "pashmal_agha.py"


def run_script(input_text):
    result = subprocess.run(
        [sys.executable, str(SCRIPT)],
        input=input_text,
        text=True,
        capture_output=True,
        check=True,
    )
    return result.stdout.strip()


class TestPashmalAgha(unittest.TestCase):
    def test_sample_1(self):
        self.assertEqual(run_script("1 1.5 500\n"), "750")

    def test_sample_2(self):
        self.assertEqual(run_script("5 0.5 120\n"), "300")

    def test_float_precision(self):
        # 0.29 * 100 is 28.999999999999996 in float, but the answer is 29.
        self.assertEqual(run_script("1 0.29 100\n"), "29")


if __name__ == "__main__":
    unittest.main()

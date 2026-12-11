import subprocess
import tempfile
import unittest
from pathlib import Path


class DiffTest(unittest.TestCase):
    def test_ignores_space_and_prints_real_change(self):
        here = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory() as d:
            a = Path(d) / "a.txt"
            b = Path(d) / "b.txt"
            a.write_text("You are a reviewer.\nBe short.\n", encoding="utf-8")
            b.write_text("You   are a reviewer.\nBe short.\nCite the file.\n", encoding="utf-8")
            proc = subprocess.run(
                ["python", str(here / "promptdiff.py"), str(a), str(b)],
                capture_output=True, text=True,
            )
            self.assertEqual(proc.returncode, 0)
            self.assertNotIn("reviewer", proc.stdout.split("Cite")[0].split("+")[0] if False else proc.stdout.replace("+ Cite the file.", ""))
            self.assertIn("+ Cite the file.", proc.stdout)
            self.assertNotIn("- You", proc.stdout)


if __name__ == "__main__":
    unittest.main()

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestKnowledgeBase(unittest.TestCase):
    def test_validate(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "knowledge" / "tools" / "kb.py"), "validate"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
        self.assertIn("OK", result.stdout)


if __name__ == "__main__":
    unittest.main()

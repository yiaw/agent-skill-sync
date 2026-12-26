"""Workflow CI: suite yang sama jalan di semua Python yang didukung."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORKFLOW = ROOT / ".github" / "workflows" / "ci.yml"


class TestCiWorkflow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.isi = WORKFLOW.read_text(encoding="utf-8")

    def test_jalan_di_push_dan_pull_request(self):
        self.assertIn("push:", self.isi)
        self.assertIn("pull_request:", self.isi)

    def test_matriks_python_yang_didukung(self):
        for versi in ("3.9", "3.10", "3.11", "3.12", "3.13"):
            self.assertIn(f'"{versi}"', self.isi)

    def test_perintah_tes_dan_cek_cli(self):
        self.assertIn("python -m unittest discover -s tests -v", self.isi)
        self.assertIn("python agent_skill_sync.py --version", self.isi)

    def test_izin_token_minimal_tanpa_rahasia(self):
        self.assertIn("permissions:\n  contents: read", self.isi)
        self.assertIsNone(re.search(r"gh[pousr]_[A-Za-z0-9]{20,}", self.isi))


if __name__ == "__main__":
    unittest.main()

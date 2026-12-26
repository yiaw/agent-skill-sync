"""CONTRIBUTING.md: jalur kontribusi pertama jelas dan jujur soal bahasa CLI."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestContributing(unittest.TestCase):
    def test_ada_perintah_tes_dan_template_issue(self):
        isi = (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")
        self.assertIn("python3 -m unittest discover -s tests -v", isi)
        self.assertIn(".github/ISSUE_TEMPLATE/umpan-balik.yml", isi)
        self.assertTrue((ROOT / ".github/ISSUE_TEMPLATE/umpan-balik.yml").exists())

    def test_jujur_bahasa_cli_dan_tanpa_rahasia(self):
        isi = (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")
        self.assertIn("still in Indonesian", isi)
        self.assertIn("no runtime dependencies", isi)
        self.assertIsNone(re.search(r"gh[pousr]_[A-Za-z0-9]{20,}", isi))


if __name__ == "__main__":
    unittest.main()

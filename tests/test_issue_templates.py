"""Template issue: jalur umpan balik pertama ada dalam Inggris dan Indonesia.

Label harus yang benar-benar ada di repo (label bawaan GitHub), kalau
tidak label di template diam-diam tidak terpasang.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / ".github" / "ISSUE_TEMPLATE"
# Label bawaan GitHub yang terverifikasi ada di repo 25 Des 2026.
LABEL_ADA = {
    "accessibility", "bug", "documentation", "duplicate", "enhancement",
    "good first issue", "help wanted", "invalid", "question", "wontfix",
}


def baca(nama):
    return (TEMPLATES / nama).read_text(encoding="utf-8")


class TestIssueTemplates(unittest.TestCase):
    def test_template_inggris_lengkap(self):
        isi = baca("first-use-feedback.yml")
        self.assertIn("name: First-use feedback", isi)
        for field in ("mode", "command", "result", "confusing", "environment"):
            self.assertIn(f"id: {field}", isi)
        self.assertIn("Remove any token", isi)
        self.assertIn("exit code", isi)

    def test_label_kedua_template_beneran_ada(self):
        for nama in ("first-use-feedback.yml", "umpan-balik.yml"):
            isi = baca(nama)
            cocok = re.search(r'labels: \["([^"]+)"\]', isi)
            self.assertIsNotNone(cocok, nama)
            self.assertIn(cocok.group(1), LABEL_ADA, nama)
            self.assertIsNone(re.search(r"gh[pousr]_[A-Za-z0-9]{20,}", isi), nama)

    def test_contributing_menyebut_kedua_template(self):
        isi = (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")
        self.assertIn(".github/ISSUE_TEMPLATE/first-use-feedback.yml", isi)
        self.assertIn(".github/ISSUE_TEMPLATE/umpan-balik.yml", isi)


if __name__ == "__main__":
    unittest.main()

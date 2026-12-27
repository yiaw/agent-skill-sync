"""Workflow terbit PyPI: Trusted Publishing, tanpa token tersimpan."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORKFLOW = ROOT / ".github" / "workflows" / "publish.yml"
RELEASING = ROOT / "RELEASING.md"


class TestPublishWorkflow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.isi = WORKFLOW.read_text(encoding="utf-8")

    def test_hanya_saat_rilis_diterbitkan(self):
        self.assertIn("release:", self.isi)
        self.assertIn("types: [published]", self.isi)
        self.assertNotIn("push:", self.isi)

    def test_tes_jalan_sebelum_build(self):
        self.assertLess(
            self.isi.index("python -m unittest discover -s tests -v"),
            self.isi.index("python -m build"),
        )

    def test_trusted_publishing_tanpa_token(self):
        self.assertIn("id-token: write", self.isi)
        self.assertIn("environment: pypi", self.isi)
        self.assertIn("pypa/gh-action-pypi-publish@release/v1", self.isi)
        self.assertNotIn("password", self.isi)
        self.assertNotIn("${{ secrets", self.isi)
        self.assertIsNone(re.search(r"pypi-[A-Za-z0-9_-]{20,}", self.isi))

    def test_izin_awal_minimal(self):
        self.assertIn("permissions:\n  contents: read", self.isi)

    def test_panduan_setup_cocok_dengan_workflow(self):
        panduan = RELEASING.read_text(encoding="utf-8")
        for nilai in (
            "agent-skill-sync-cli",
            "yiaw",
            "agent-skill-sync",
            "publish.yml",
            "pypi",
        ):
            self.assertIn(nilai, panduan)
        self.assertIn("not on PyPI yet", panduan)


if __name__ == "__main__":
    unittest.main()

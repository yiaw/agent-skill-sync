"""Metadata paket siap PyPI: readme Inggris, deskripsi Inggris, tautan lengkap."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

try:
    import tomllib
except ModuleNotFoundError:  # Python < 3.11
    tomllib = None


@unittest.skipIf(tomllib is None, "tomllib butuh Python 3.11+")
class TestPypiMetadata(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.project = tomllib.loads(
            (ROOT / "pyproject.toml").read_text(encoding="utf-8")
        )["project"]

    def test_readme_inggris_ada(self):
        self.assertEqual(self.project["readme"], "README.en.md")
        self.assertTrue((ROOT / "README.en.md").is_file())

    def test_deskripsi_inggris_ascii(self):
        deskripsi = self.project["description"]
        self.assertTrue(deskripsi.isascii())
        self.assertIn("agent skills", deskripsi.lower())

    def test_tautan_lengkap(self):
        urls = self.project["project_urls"] if "project_urls" in self.project else self.project["urls"]
        for kunci in ("Homepage", "Issues", "Changelog"):
            self.assertTrue(urls[kunci].startswith("https://github.com/yiaw/agent-skill-sync"))

    def test_tidak_ada_pola_token(self):
        isi = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"gh[pousr]_[A-Za-z0-9]{20,}", isi))


if __name__ == "__main__":
    unittest.main()

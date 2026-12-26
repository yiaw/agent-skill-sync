"""Demo visual di readme: berkas ada, tertaut di dua readme, isinya keluaran nyata."""
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestDemo(unittest.TestCase):
    def test_svg_valid_dan_tertulis_keluaran_nyata(self):
        svg = ROOT / "docs" / "demo.svg"
        ET.parse(svg)
        isi = svg.read_text(encoding="utf-8")
        self.assertIn("sudah terbaru", isi)
        self.assertIn("agent-skill-sync sync", isi)
        self.assertIsNone(re.search(r"gh[pousr]_[A-Za-z0-9]{20,}", isi))

    def test_tertua_di_dua_readme(self):
        # README.md relatif (tampil di GitHub); README.en.md absolut raw
        # supaya gambar demo tetap tampil di halaman PyPI nanti.
        self.assertIn("](docs/demo.svg)", (ROOT / "README.md").read_text(encoding="utf-8"))
        self.assertIn(
            "](https://raw.githubusercontent.com/yiaw/agent-skill-sync/main/docs/demo.svg)",
            (ROOT / "README.en.md").read_text(encoding="utf-8"),
        )


if __name__ == "__main__":
    unittest.main()

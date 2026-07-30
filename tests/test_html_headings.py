import re
import unittest
from pathlib import Path


class TestHtmlHeadings(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (
            Path(__file__).resolve().parent.parent / "index.html"
        ).read_text(encoding="utf-8")

    def test_author_heading_is_closed(self):
        pattern = (
            r'<center><h3>\s*'
            r'<a href="https://tcwang0509.github.io/">Ting-Chun Wang</a>.*?'
            r'<a href="http://mingyuliu.net/">Ming-Yu Liu</a>.*?'
            r'</h3>\s*</center>'
        )
        self.assertIsNotNone(
            re.search(pattern, self.html, re.DOTALL),
            "Author heading <h3> must be closed before </center>",
        )


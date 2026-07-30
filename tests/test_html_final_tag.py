import unittest
from pathlib import Path


class TestHtmlFinalTag(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (
            Path(__file__).resolve().parent.parent / "index.html"
        ).read_text(encoding="utf-8")

    def test_file_ends_with_html_tag(self):
        self.assertTrue(
            self.html.rstrip().endswith("</html>"),
            "index.html should end with a valid </html> closing tag",
        )


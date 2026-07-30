import re
import unittest
from pathlib import Path


class TestHtmlImages(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (
            Path(__file__).resolve().parent.parent / "index.html"
        ).read_text(encoding="utf-8")

    def test_teaser_gif_has_alt_text(self):
        match = re.search(
            r'<img[^>]*src="web_gifs/teaser.gif"[^>]*>', self.html
        )
        self.assertIsNotNone(match, "Teaser image tag not found")
        self.assertIn(
            "alt=", match.group(0), "Teaser image should have an alt attribute"
        )


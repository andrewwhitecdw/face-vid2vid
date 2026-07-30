import os
import re
import unittest
from html.parser import HTMLParser


class LocalLinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.local_links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for attr in ('src', 'href'):
            if attr in attrs:
                url = attrs[attr]
                if url and not url.startswith(('http://', 'https://', '//',
                                              'mailto:', 'javascript:', '#')):
                    url = url.split('#')[0]
                    if url:
                        self.local_links.append(url)


class TestIndexHtml(unittest.TestCase):
    def test_local_referenced_assets_exist(self):
        repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        index_path = os.path.join(repo_root, 'index.html')
        self.assertTrue(os.path.exists(index_path), 'index.html must exist')

        with open(index_path, 'r', encoding='utf-8', errors='ignore') as f:
            html = f.read()

        # Ignore commented-out references (e.g. the old demo section).
        html = re.sub(r'<!--.*?-->', '', html, flags=re.DOTALL)

        parser = LocalLinkParser()
        parser.feed(html)
        missing = [
            link for link in parser.local_links
            if not os.path.exists(os.path.normpath(os.path.join(repo_root, link)))
        ]
        self.assertEqual(missing, [], f'Missing local assets: {missing}')


if __name__ == '__main__':

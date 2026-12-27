import hashlib
import unittest
from urllib.parse import urlsplit

from test_site import Page, ROOT


class Stylesheets(unittest.TestCase):
    def test_public_stylesheets_match_their_contents(self):
        for page in ROOT.rglob('index.html'):
            for tag, attrs in Page(page.read_text()).elements:
                if tag != 'link' or attrs.get('rel') != 'stylesheet':
                    continue
                url = urlsplit(attrs['href'])
                if url.netloc:
                    continue
                with self.subTest(page=page.relative_to(ROOT), css=url.path):
                    css = (page.parent / url.path) if not url.path.startswith('/') else ROOT / url.path[1:]
                    version = hashlib.sha256(css.read_bytes()).hexdigest()[:12]
                    self.assertEqual(url.query, f'v={version}', 'Run python3 scripts/version_stylesheets.py')

import unittest
from html import unescape
import re

from test_site import Page, ROOT
from test_seo import SITE, URLS, structured_data


class ParentGuides(unittest.TestCase):
    def test_library_and_article_links(self):
        hub = '/guides/'
        self.assertIn(SITE + hub, URLS)
        html = (ROOT / 'guides/index.html').read_text()
        links = [a['href'] for tag, a in Page(html.split('<main')[1]).elements
                 if tag == 'a' and a['href'].startswith(hub) and a['href'] != hub]
        self.assertEqual(len(set(links)), 8)
        self.assertEqual({SITE + path for path in links + [hub]},
                         {url for url in URLS if url.startswith(SITE + hub)})
        for path in links:
            with self.subTest(path=path):
                source = (ROOT / path[1:] / 'index.html').read_text()
                data = structured_data(source)
                self.assertEqual(data['@type'], 'Article')
                self.assertEqual(data['url'], SITE + path)
                heading, = re.findall('<h1>(.*?)</h1>', source)
                self.assertEqual(unescape(heading), data['headline'])
                article = source.split('<article>')[1].split('</article>')[0]
                self.assertIn('<blockquote>', article)
                self.assertIn('href="/guides/"', article)
                self.assertRegex(article, r'href="/(tutorials|watch)/')
                self.assertIn('href="/faq/"', article)

    def test_desktop_entry_points(self):
        for url in URLS:
            path = ROOT / url[len(SITE)+1:] / 'index.html'
            desktop = path.read_text().split('class="nav-links"')[1].split('</nav>')[0]
            self.assertIn('href="/guides/"', desktop)

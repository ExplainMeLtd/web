import json
import re
import unittest
from datetime import date
from urllib.robotparser import RobotFileParser
from xml.etree import ElementTree

from test_site import Page, ROOT, STORE

SITE = 'https://explainme.co.uk'
URLS = [node.text for node in ElementTree.parse(ROOT / 'sitemap.xml').iterfind('.//{*}loc')]


def structured_data(html):
    block, = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    return json.loads(block)


class SearchTests(unittest.TestCase):
    def test_sitemap_metadata(self):
        titles, descriptions = set(), set()
        for url in URLS:
            with self.subTest(url=url):
                html = (ROOT / url[len(SITE)+1:] / 'index.html').read_text()
                elements = Page(html).elements
                self.assertEqual([a['href'] for tag, a in elements
                                  if tag == 'link' and a.get('rel') == 'canonical'], [url])
                title, = re.findall('<title>(.*?)</title>', html)
                description, = [a['content'] for tag, a in elements
                                if tag == 'meta' and a.get('name') == 'description']
                self.assertIn('ExplainMe', title)
                self.assertNotIn(title, titles)
                self.assertNotIn(description, descriptions)
                self.assertGreater(len(description), 50)
                titles.add(title)
                descriptions.add(description)

    def test_app_publisher(self):
        html = (ROOT / 'index.html').read_text()
        self.assertRegex(html, r'<title>.*[Cc]heck-[Ii]n.*</title>')
        data = structured_data(html)
        self.assertEqual(data['@context'], 'https://schema.org')
        graph = {item['@type']: item for item in data['@graph']}
        publisher, app = graph['Organization'], graph['MobileApplication']
        self.assertIn(publisher['name'], html.split('<body>')[1])
        self.assertEqual(app['publisher']['@id'], publisher['@id'])
        self.assertEqual(app['downloadUrl'], STORE)
        self.assertEqual(app['operatingSystem'], 'iOS')

    def test_video_metadata_matches_player(self):
        for url in URLS:
            html = (ROOT / url[len(SITE)+1:] / 'index.html').read_text()
            for tag, attrs in Page(html).elements:
                if tag != 'video':
                    continue
                with self.subTest(url=url):
                    data = structured_data(html)
                    self.assertEqual(data['@type'], 'VideoObject')
                    self.assertEqual(data['contentUrl'], SITE + attrs['src'])
                    self.assertEqual(data['thumbnailUrl'], SITE + attrs['poster'])
                    self.assertTrue(data['name'] and data['description'])
                    date.fromisoformat(data['uploadDate'])
                    self.assertRegex(data['duration'], r'^PT(\d+M)?\d+S$')

    def test_search_crawlers_can_access_public_pages(self):
        rules = RobotFileParser()
        rules.parse((ROOT / 'robots.txt').read_text().splitlines())
        for agent in ('Googlebot', 'bingbot', 'OAI-SearchBot', 'Claude-SearchBot', 'PerplexityBot'):
            for url in URLS:
                self.assertTrue(rules.can_fetch(agent, url), (agent, url))

import re
import unittest
from html import unescape
from xml.etree import ElementTree

from test_site import ROOT

FAQ = ROOT / 'faq/index.html'
BASE = 'https://explainme.co.uk'


class FamilyQuestions(unittest.TestCase):
    def test_families_can_find_answers(self):
        locations = [loc.text for loc in ElementTree.parse(ROOT / 'sitemap.xml').iterfind('.//{*}loc')]
        self.assertEqual(locations.count(BASE + '/faq/'), 1)
        for page in ['index.html', 'support/index.html', 'tutorials/index.html']:
            self.assertIn('href="/faq/"', (ROOT / page).read_text())
        html = FAQ.read_text()
        self.assertIn('guardian-visible', html)
        self.assertIn('both the guardian and teen', html)
        self.assertIn('href="/privacy/"', html)
        self.assertIn('href="/support/"', html)

    def test_guide_transcripts_match_captions_and_can_be_linked(self):
        for captions in (ROOT / 'assets/tutorials').glob('*.vtt'):
            with self.subTest(guide=captions.stem):
                slug = '' if captions.stem == 'getting-started' else captions.stem + '/'
                url = '/tutorials/' + slug
                html = (ROOT / url[1:] / 'index.html').read_text()
                article = html.split('<article', 1)[1].split('</article>')[0]
                transcript = re.search(r'<div id="transcript">(.*?)</div>', article, re.S)
                self.assertIsNotNone(transcript)
                text = unescape(re.sub('<[^>]*>', ' ', transcript[1]))
                cues = captions.read_text().strip().split('\n\n')[1:]
                words = ' '.join(cue.split('-->')[1].split('\n', 1)[1] for cue in cues)
                self.assertEqual(text.split(), words.split())
                self.assertIn(f'href="{url}#transcript"', FAQ.read_text())
                self.assertIn('href="/faq/"', html)

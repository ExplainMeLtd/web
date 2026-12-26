import re
import unittest
from test_site import Page, ROOT


class Tutorials(unittest.TestCase):
    def test_teen_guides_use_isla(self):
        for slug in ('isla', 'teens'):
            captions = (ROOT / f'assets/tutorials/{slug}.vtt').read_text()
            self.assertIn('Isla', captions)
            self.assertNotIn('Maya', captions)
        legacy = (ROOT / 'tutorials/maya/index.html').read_text()
        self.assertIn('content="0;url=/tutorials/isla/"', legacy)
        self.assertIn('href="/tutorials/isla/"', legacy)

    def test_self_hosted_guides(self):
        self.assertIn('href="/tutorials/"', (ROOT / "index.html").read_text().split("<main")[1].split("</main>")[0])
        pages = set((ROOT / 'tutorials').rglob('index.html')) - {ROOT / 'tutorials/maya/index.html'}
        self.assertEqual(len(pages), 6)
        sources = set()
        for path in pages:
            html = path.read_text()
            elements = Page(html).elements
            video, = [a for tag, a in elements if tag == 'video']
            track, = [a for tag, a in elements if tag == 'track']
            self.assertNotIn('autoplay', video)
            self.assertEqual(video['preload'], 'none')
            for attr in ('controls', 'playsinline'):
                self.assertIn(attr, video)
            for asset in (video['src'], video['poster'], track['src']):
                self.assertTrue(asset.startswith('/assets/tutorials/'))
                self.assertTrue((ROOT / asset[1:]).is_file())
            self.assertEqual(track['srclang'], 'en')
            self.assertIn('default', track)
            text = (ROOT / track['src'][1:]).read_text()
            self.assertTrue(text.startswith('WEBVTT\n\n'))
            self.assertGreaterEqual(len(re.findall(r'\d\d:\d\d:\d\d\.\d{3} -->', text)), 15)
            self.assertIn('<details', html)
            self.assertEqual(sum('data-guide' in a for tag, a in elements if tag == 'a'), 6)
            sources.add(video['src'])
        self.assertEqual(len(sources), 6)

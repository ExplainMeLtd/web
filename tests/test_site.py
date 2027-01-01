"""Visitor-facing checks; run with python3 -m unittest discover -s tests."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote
import re
import hashlib
import json
import unittest

ROOT = Path(__file__).resolve().parents[1]
STORE = 'https://apps.apple.com/app/id6760954081'


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.elements = []
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))


class WebsiteTests(unittest.TestCase):
    def test_home_screens_use_noah_sample(self):
        images = [a for tag, a in Page((ROOT / 'index.html').read_text()).elements if tag == 'img']
        for role in ('teen', 'guardian'):
            src = f'/assets/screens/noah-{role}-home.webp'
            with self.subTest(role=role):
                self.assertTrue((ROOT / src.lstrip('/')).is_file())
                screen, = [img for img in images if img.get('src') == src]
                self.assertIn('Noah', screen['alt'])


    def test_app_logo_on_every_page(self):
        logo = '/assets/explainme-app-logo.png'
        for path in [ROOT / 'index.html', *ROOT.glob('*/index.html'), ROOT / 'scripts/social-card.html']:
            source = path.read_text()
            with self.subTest(page=path):
                self.assertGreater(source.count('class="brand"'), 0)
                self.assertEqual(source.count('src="' + logo + '"'), source.count('class="brand"'))
                self.assertNotIn('brand-dot', source)
        self.assertTrue((ROOT / logo.lstrip('/')).is_file())


    def test_linked_logos_name_the_home_destination(self):
        for path in ROOT.rglob('index.html'):
            with self.subTest(page=path):
                elements = Page(path.read_text()).elements
                for i, (tag, attrs) in enumerate(elements):
                    if tag == 'img' and attrs.get('src') == '/assets/explainme-app-logo.png':
                        self.assertEqual(elements[i - 1][0], 'a')
                        self.assertEqual(elements[i - 1][1]['href'], '/')
                        self.assertEqual(attrs.get('alt'), 'ExplainMe home')

    def test_watch_page_plays_locally_and_links_to_iphone_app(self):
        self.assertIn('href="/watch/"', (ROOT / 'index.html').read_text())
        source = (ROOT / 'watch/index.html').read_text()
        elements = Page(source).elements
        video, = [attrs for tag, attrs in elements if tag == 'video']
        for key in ('controls', 'playsinline'):
            self.assertIn(key, video)
        self.assertNotIn('autoplay', video)
        self.assertEqual(video['preload'], 'none')
        for key in ('src', 'poster'):
            self.assertTrue(video[key].startswith('/assets/'))
            self.assertTrue((ROOT / video[key].lstrip('/')).is_file())
        track, = [a for tag, a in elements if tag == 'track' and a.get('kind') == 'captions']
        self.assertEqual(track['srclang'], 'en')
        captions = (ROOT / track['src'].lstrip('/')).read_text()
        self.assertTrue(captions.startswith('WEBVTT'))
        self.assertIn('Download ExplainMe', captions)
        self.assertIn(f'href="{STORE}"', source)
        self.assertIn('https://explainme.co.uk/watch/', source)
        self.assertIn('iOS 27', source)

    def test_download_actions_reach_the_iphone_app(self):
        page = Page((ROOT / 'index.html').read_text())
        links = [attrs for tag, attrs in page.elements if tag == 'a' and attrs.get('href') == STORE]
        self.assertGreaterEqual(len(links), 2, 'A visitor needs an App Store action in the opening and download sections')
        self.assertTrue(all(attrs.get('aria-label') for attrs in links), 'Download links need accessible names')
        self.assertNotIn('aria-disabled="true"', (ROOT / 'index.html').read_text())

    def test_download_section_has_a_static_accessible_qr_and_compatibility(self):
        source = (ROOT / 'index.html').read_text()
        page = Page(source)
        codes = [attrs for tag, attrs in page.elements if tag == 'img' and 'app-store-qr' in attrs.get('src', '')]
        self.assertEqual(len(codes), 1)
        self.assertIn('App Store', codes[0].get('alt', ''))
        self.assertTrue((ROOT / codes[0]['src'].lstrip('/')).is_file())
        self.assertIn('iOS 27', source)
        self.assertIn('iPhone', source)

    def test_site_navigation_and_assets_resolve(self):
        for path in ROOT.rglob('*.html'):
            if '_review' in path.parts:
                continue
            page = Page(path.read_text())
            ids = {attrs['id'] for _, attrs in page.elements if 'id' in attrs}
            for tag, attrs in page.elements:
                for key in ('src', 'href'):
                    value = attrs.get(key, '')
                    if not value or urlparse(value).scheme or value.startswith('//'):
                        continue
                    url = urlparse(value)
                    if not url.path:
                        self.assertIn(unquote(url.fragment), ids, f'{path}: broken anchor {value}')
                        continue
                    target = (ROOT / unquote(url.path).lstrip('/')) if url.path.startswith('/') else path.parent / unquote(url.path)
                    if target.is_dir():
                        target = target / 'index.html'
                    self.assertTrue(target.is_file(), f'{path}: broken local resource {value}')

    def test_sharing_and_ai_explanations_distinguish_modes(self):
        source = (ROOT / 'index.html').read_text()
        self.assertIn('guardian-visible', source)
        self.assertIn('both the guardian and teen', source)
        self.assertIn('without AI', source)
        self.assertIn('Teen Trust', source)
        for claim in ('Nothing is shared unless', 'completely private', 'stored only on your phone'):
            self.assertNotIn(claim, source)

    def test_support_is_ready_for_public_visitors(self):
        source = (ROOT / 'support/index.html').read_text()
        self.assertNotIn('Before publishing', source)
        self.assertIn('support@explainme.co.uk', source)
        self.assertIn('private', source)

    def test_sharing_link_targets_the_answer_for_native_disclosure_reveal(self):
        page = Page((ROOT / 'index.html').read_text())
        link = next(attrs for tag, attrs in page.elements
                    if tag == 'a' and 'sharing-' in attrs.get('href', ''))
        target = link['href'].removeprefix('#')
        target_tag, attrs = next((tag, attrs) for tag, attrs in page.elements
                                 if attrs.get('id') == target)
        self.assertNotEqual(target_tag, 'details', 'The link must reveal the answer, not a closed question')
        self.assertIn('faq-answer', attrs.get('class', ''))

    def test_computer_visitor_can_find_the_iphone_qr_handoff_from_the_intro(self):
        source = (ROOT / 'index.html').read_text()
        intro = re.search(r'<section class="hero container".*?</section>', source, re.S)[0]
        self.assertIn('href="#download"', intro)

    def test_terms_include_family_and_subscription_help(self):
        source = (ROOT / 'terms/index.html').read_text()
        main = source.split('<main', 1)[1].split('</main>', 1)[0]
        links = {a['href'] for tag, a in Page(main).elements if tag == 'a'}
        for url in ('/privacy/', '/support/', 'mailto:support@explainme.co.uk',
                    'https://support.apple.com/en-gb/118428',
                    'https://www.apple.com/legal/internet-services/itunes/dev/stdeula/'):
            self.assertIn(url, links)
        for phrase in ('17249038', '18 or over', 'Teen Trust', 'Microsoft Azure',
                       'Restore purchases', 'Delete account', 'consumer rights'):
            self.assertIn(phrase, main, phrase)

    def test_terms_offer_direct_erasure_contact(self):
        terms = (ROOT / 'terms/index.html').read_text()
        section = terms.split('id="delete-account"', 1)[1].split('</section>', 1)[0]
        self.assertIn('href="mailto:support@explainme.co.uk"', section)
        self.assertIn('href="/privacy/"', section)

    def test_monitoring_notice(self):
        policy = (ROOT / "privacy/index.html").read_text()
        for phrase in ("22 December 2026", "IP address", "city, region and country", "90 days", "before the filters take effect",
                       "Share setup counts", "off by default", "RevenueCat can estimate", "support@explainme.co.uk"):
            self.assertIn(phrase, policy, phrase)

    def test_legal_wording_and_no_visitor_tracking(self):
        # Pin the reviewed main content independently of the current Git branch.
        # Update a digest only with an intentional change to that policy.
        reviewed = {
            'privacy/index.html': 'e01128086c765372dc9ad45e38e9c474b496c25ceeb471239555df6a46f3ffb0',
            'terms/index.html': '63a18e260c8afcaca7c53ec083a5ee9a6d0b49b4cd36f866849d5c854ae7a62a',
        }
        for relative, digest in reviewed.items():
            source = (ROOT / relative).read_text()
            content = re.search(r'<main\b[^>]*>(.*?)</main>', source, re.S)[1]
            self.assertEqual(hashlib.sha256(content.encode()).hexdigest(), digest, relative)
        for path in ROOT.rglob('*.html'):
            source = path.read_text()
            if path == ROOT / 'index.html':
                self.assertEqual(hashlib.sha256((ROOT / 'assets/home-menu.js').read_bytes()).hexdigest(), "57e910d8ce8e7c90a63f8f8430466b75e37fabdb8ae555592cca8ddbbe82b714")
                source = source.replace('<script defer src="/assets/home-menu.js"></script>', '', 1)
            if path == ROOT / 'unsubscribe/index.html':
                self.assertEqual(hashlib.sha256((ROOT / 'unsubscribe/token.js').read_bytes()).hexdigest(), "e5c791106e09e9c13968436244a0becaf79fc8a8e1b476137a3d3d1213f250c2")
                source = source.replace('<script defer src="/unsubscribe/token.js"></script>', '', 1)
            # Only inert, inline JSON-LD is exempt from the executable script check.
            for block in re.finditer(r'<script type="application/ld\+json">([^<]*)</script>', source):
                self.assertEqual(json.loads(block[1])['@context'], 'https://schema.org')
                source = source.replace(block[0], '', 1)
            self.assertNotIn('<script', source.lower())


if __name__ == '__main__':
    unittest.main()

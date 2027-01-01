import re
import unittest
from test_site import Page, ROOT, STORE

LINKS = [
    ('/#how-it-works', 'How it works'),
    ('/#teen-trust', 'Teen Trust'),
    ('/tutorials/', 'Tutorials'),
    ('/guides/', 'Parent guides'),
    ('/faq/', 'FAQs'),
    ('/support/', 'Support'),
]


class Navigation(unittest.TestCase):
    def test_all_headers_offer_the_same_menu(self):
        pages = [p for p in ROOT.rglob('index.html') if 'class="site-header"' in p.read_text()]
        self.assertIn(ROOT / 'index.html', pages)
        for path in pages:
            with self.subTest(page=path):
                source = path.read_text()
                header = source.split('</header>')[0].split('<header')[1]
                elements = Page(header).elements
                triggers = [a for tag, a in elements if tag == 'button' and a.get('popovertarget') == 'mobile-menu']
                self.assertEqual(len(triggers), 1)
                self.assertTrue(triggers[0]['aria-label'])
                desktop, mobile = [a for tag, a in elements if tag == 'nav']
                self.assertEqual(desktop['class'], 'nav-links')
                self.assertEqual(mobile['id'], 'mobile-menu')
                self.assertIn('popover', mobile)
                route = '/' + path.relative_to(ROOT).as_posix().removesuffix('index.html')
                active = [url for url, _ in LINKS if route.startswith(url)]
                for menu in re.findall(r'<nav\b[^>]*>(.*?)</nav>', header, re.S):
                    anchors = [a for tag, a in Page(menu).elements if tag == 'a']
                    labels = re.findall(r'<a\b[^>]*>(.*?)</a>', menu)
                    self.assertEqual([(a['href'], label) for a, label in zip(anchors, labels)], LINKS)
                    self.assertEqual([a['href'] for a in anchors if 'aria-current' in a], active)
                button, = [a for tag, a in elements if tag == 'a' and 'button-small' in a.get('class', '')]
                self.assertEqual(button['href'], STORE)
                self.assertIn('Get the iPhone app', header)

    def test_shared_footer(self):
        expected = {
            'Explore': LINKS[:4],
            'Help': LINKS[4:] + [('mailto:support@explainme.co.uk', 'Get in touch')],
            'Legal': [('/privacy/', 'Privacy Policy'), ('/terms/', 'Terms of Use')],
        }
        for path in ROOT.rglob('index.html'):
            source = path.read_text()
            if 'class="site-header"' not in source:
                continue
            with self.subTest(page=path):
                footer, = re.findall(r'<footer[^>]*>(.*?)</footer>', source, re.S)
                groups = re.findall(r'<h2>(.*?)</h2>(.*?)</div>', footer, re.S)
                self.assertEqual([title for title, _ in groups], list(expected))
                for title, group in groups:
                    self.assertEqual(re.findall(r'<a href="([^"]+)">([^<]+)</a>', group), expected[title])
                self.assertIn('href="/"', footer)
                self.assertIn('alt="ExplainMe home"', footer)
                self.assertIn('A little help finding the words.', footer)
                self.assertIn('© 2026–2027 ExplainMe Limited', footer)
                self.assertIn('Not a medical or emergency service.', footer)

    def test_section_links_target_homepage_sections(self):
        home = Page((ROOT / 'index.html').read_text())
        sections = {attrs.get('id') for tag, attrs in home.elements if tag == 'section'}
        self.assertTrue({'how-it-works', 'teen-trust', 'questions'} <= sections)

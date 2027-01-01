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
                footer = source.split('<footer')[-1]
                for url in ('/privacy/', '/terms/'):
                    if route != url:
                        self.assertIn(f'href="{url}"', footer)

    def test_section_links_target_homepage_sections(self):
        home = Page((ROOT / 'index.html').read_text())
        sections = {attrs.get('id') for tag, attrs in home.elements if tag == 'section'}
        self.assertTrue({'how-it-works', 'teen-trust', 'questions'} <= sections)

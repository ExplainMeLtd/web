import unittest
from test_site import Page, ROOT


class MobileNavigation(unittest.TestCase):
    def test_all_headers_offer_the_same_menu(self):
        pages = [p for p in ROOT.rglob('index.html') if 'class="site-header"' in p.read_text()]
        self.assertIn(ROOT / 'index.html', pages)
        for path in pages:
            with self.subTest(page=path):
                header = path.read_text().split('</header>')[0]
                elements = Page(header).elements
                triggers = [a for tag, a in elements if tag == 'button' and a.get('popovertarget') == 'mobile-menu']
                self.assertEqual(len(triggers), 1)
                self.assertTrue(triggers[0]['aria-label'])
                menu = next(a for tag, a in elements if tag == 'nav' and a.get('id') == 'mobile-menu')
                self.assertIn('popover', menu)
                links = elements[elements.index(('nav', menu)) + 1:]
                self.assertEqual([a['href'] for tag, a in links if tag == 'a'], [
                    '/#how-it-works', '/#teen-trust', '/tutorials/', '/guides/', '/#questions',
                    '/support/', '/privacy/', '/terms/'
                ])

    def test_section_links_target_homepage_sections(self):
        home = Page((ROOT / 'index.html').read_text())
        sections = {attrs.get('id') for tag, attrs in home.elements if tag == 'section'}
        self.assertTrue({'how-it-works', 'teen-trust', 'questions'} <= sections)

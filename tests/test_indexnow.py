import json
import unittest
from unittest.mock import Mock, patch

from scripts import indexnow as ix


@patch("builtins.print", new=lambda *args, **kwargs: None)
class IndexNowTests(unittest.TestCase):
    def test_public_urls_only(self):
        pages = ix.pages(ix.ROOT.joinpath('sitemap.xml').read_bytes())
        self.assertIn('index.html', pages)
        self.assertIn('faq/index.html', pages)
        for path in ['/unsubscribe/', '/_review/', '/docs/', '/../', '/?token=x', '/#private',
                     '/support/index.html', '//elsewhere.org/', 'https://elsewhere.org/']:
            url = path if path.startswith('https:') else ix.BASE + path
            with self.subTest(url=url), self.assertRaises(ValueError):
                ix.pages(f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{url}</loc></url></urlset>')

    def test_new_and_modified_pages_only(self):
        home, faq = ix.BASE + '/', ix.BASE + '/faq/'
        current = {'index.html': home, 'faq/index.html': faq}
        old = {'index.html': home, 'old/index.html': ix.BASE + '/old/'}
        self.assertEqual(ix.changed(current, old, ['README.md', 'old/index.html']), [faq])
        self.assertEqual(ix.changed(current, current, ['index.html', 'unsubscribe/index.html']), [home])
        self.assertEqual(ix.changed(current, current, ['docs/metrics.md']), [])

    @patch.object(ix, 'urlopen')
    def test_batch_requires_live_key_and_matching_content(self, fetch):
        url = ix.BASE + '/'
        def reply(body, status=200):
            response = Mock(status=status)
            response.read.return_value = body
            return response
        files = [reply(ix.KEY.encode()), reply((ix.ROOT / 'sitemap.xml').read_bytes()),
                 reply((ix.ROOT / 'robots.txt').read_bytes())]
        for responses in [[reply(b'wrong key')], files + [reply(b'old page')]]:
            fetch.side_effect = responses
            with self.assertRaises(RuntimeError):
                ix.run([url], submit=True)
            self.assertTrue(all(isinstance(call.args[0], str) for call in fetch.call_args_list))
            fetch.reset_mock()
        fetch.side_effect = files + [reply((ix.ROOT / 'index.html').read_bytes()), reply(b'', 202)]
        ix.run([url], submit=True)
        request = fetch.call_args.args[0]
        self.assertEqual(request.full_url, 'https://api.indexnow.org/indexnow')
        self.assertEqual(json.loads(request.data), dict(host='explainme.co.uk', key=ix.KEY, urlList=[url]))

    @patch.object(ix, 'urlopen')
    def test_monitor_reads_all_public_files_without_submitting(self, fetch):
        def live(url, timeout):
            path = url.removeprefix(ix.BASE + '/')
            file = ix.ROOT / path
            if file.is_dir():
                file /= 'index.html'
            response = Mock(status=200)
            response.read.return_value = file.read_bytes()
            return response
        fetch.side_effect = live
        urls = list(ix.pages((ix.ROOT / 'sitemap.xml').read_bytes()).values())
        ix.run(urls)
        self.assertEqual(fetch.call_count, len(urls) + 3)

    @patch.object(ix, 'urlopen')
    def test_skip_empty_batch(self, fetch):
        ix.run([], submit=True)
        fetch.assert_not_called()

    @patch.object(ix, 'urlopen')
    def test_unlisted_url_cannot_be_submitted(self, fetch):
        with self.assertRaises(ValueError):
            ix.run([ix.BASE + '/unsubscribe/'], submit=True)
        fetch.assert_not_called()

    def test_public_key_file(self):
        self.assertRegex(ix.KEY, r'^[a-f0-9]{32}$')
        self.assertEqual((ix.ROOT / (ix.KEY + '.txt')).read_text().strip(), ix.KEY)

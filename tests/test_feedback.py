from pathlib import Path
import unittest

root = Path(__file__).resolve().parents[1]
class FeedbackTests(unittest.TestCase):
    def test_withdrawal(self):
        page = (root/'unsubscribe/index.html').read_text() + (root/'unsubscribe/token.js').read_text()
        self.assertIn('method="post"', page)
        self.assertIn('https://api.explainme.co.uk/api/v1/feedback/unsubscribe', page)
        self.assertIn('location.hash', page)
        self.assertNotIn('location.search', page)
        self.assertNotIn('.submit(', page)
        self.assertIn('feedback invitations', (root/'privacy/index.html').read_text())

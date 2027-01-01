"""Render the shared header and footer into static pages without client-side JavaScript."""
from pathlib import Path
import re
from textwrap import indent

ROOT = Path(__file__).resolve().parents[1]
LINKS = (
    ('/#how-it-works', 'How it works'),
    ('/#teen-trust', 'Teen Trust'),
    ('/tutorials/', 'Tutorials'),
    ('/guides/', 'Parent guides'),
    ('/faq/', 'FAQs'),
    ('/support/', 'Support'),
)


def header(route):
    links = []
    for url, label in LINKS:
        current = ''
        if route.startswith(url):
            current = ' aria-current="page"' if route == url else ' aria-current="true"'
        links.append(f'      <a href="{url}"{current}>{label}</a>')
    menu = '\n'.join(links)
    return f'''<header class="site-header">
  <div class="container nav">
    <a class="brand" href="/"><img src="/assets/explainme-app-logo.png" width="108" height="72" alt="ExplainMe home" /></a>
    <nav class="nav-links" aria-label="Main navigation">
{menu}
    </nav>
    <a class="button button-small" href="https://apps.apple.com/app/id6760954081" aria-label="Get ExplainMe Family on the App Store">
      Get the iPhone app <span aria-hidden="true">↗</span>
    </a>
    <button class="menu-toggle" type="button" popovertarget="mobile-menu" aria-label="Main menu">
      <svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true">
        <path d="M3 6h18M3 12h18M3 18h18" />
        <path d="M5 5l14 14M19 5 5 19" />
      </svg>
    </button>
    <nav id="mobile-menu" popover aria-label="Main navigation">
{menu}
    </nav>
  </div>
</header>'''


FOOTER = """<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <div>
        <a class="brand" href="/"><img src="/assets/explainme-app-logo.png" width="108" height="72" alt="ExplainMe home" /></a>
        <p>A little help finding the words.<br />A little more understanding, together.</p>
      </div>
      <nav class="footer-links" aria-label="Footer navigation">
        <div>
          <h2>Explore</h2>
          <a href="/#how-it-works">How it works</a>
          <a href="/#teen-trust">Teen Trust</a>
          <a href="/tutorials/">Tutorials</a>
          <a href="/guides/">Parent guides</a>
        </div>
        <div>
          <h2>Help</h2>
          <a href="/faq/">FAQs</a>
          <a href="/support/">Support</a>
          <a href="mailto:support@explainme.co.uk">Get in touch</a>
        </div>
        <div>
          <h2>Legal</h2>
          <a href="/privacy/">Privacy Policy</a>
          <a href="/terms/">Terms of Use</a>
        </div>
      </nav>
    </div>
    <div class="footer-bottom">
      <p>© 2026–2027 ExplainMe Limited</p>
      <p>For everyday reflection and family communication.<br class="mobile-break" /> Not a medical or emergency service.</p>
    </div>
  </div>
</footer>"""


if __name__ == '__main__':
    for page in ROOT.rglob('index.html'):
        source = page.read_text()
        route = '/' + page.relative_to(ROOT).as_posix().removesuffix('index.html')
        updated = re.sub(r'^( *)<header class="site-header">.*?</header>',
                         lambda match: indent(header(route), match[1]), source, flags=re.M | re.S)
        updated = re.sub(r'^( *)<footer class="site-footer">.*?</footer>',
                         lambda match: indent(FOOTER, match[1]), updated, flags=re.M | re.S)
        if updated != source:
            page.write_text(updated)

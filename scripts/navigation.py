"""Render the shared header into static pages without client-side JavaScript."""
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


if __name__ == '__main__':
    for page in ROOT.rglob('index.html'):
        source = page.read_text()
        route = '/' + page.relative_to(ROOT).as_posix().removesuffix('index.html')
        updated = re.sub(r'^( *)<header class="site-header">.*?</header>',
                         lambda match: indent(header(route), match[1]), source, flags=re.M | re.S)
        if updated != source:
            page.write_text(updated)

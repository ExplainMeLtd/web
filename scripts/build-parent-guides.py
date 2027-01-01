"""Build the static guide library and sync its sitemap entries from the repo root."""
from html import escape
import json
from pathlib import Path
import re
from textwrap import indent

from parent_guides import GUIDES
from version_stylesheets import stylesheet_url

SITE = 'https://explainme.co.uk'
faq = Path('faq/index.html').read_text()
header = faq[faq.index('  <header'):faq.index('  <main')]
footer = faq[faq.index('  <footer'):]
titles = {guide.slug: guide.title for guide in GUIDES}


def publish(path, title, description, body, kind):
    metadata = {
        '@context': 'https://schema.org',
        '@type': kind,
        'url': SITE + path,
        'headline': title,
        'description': description,
        'inLanguage': 'en-GB',
        'publisher': {'@id': SITE + '/#organization', '@type': 'Organization', 'name': 'ExplainMe Limited'},
    }
    if kind == 'Article':
        metadata['author'] = metadata['publisher']
        metadata['isPartOf'] = {'@type': 'CollectionPage', 'url': SITE + '/guides/'}
    data = json.dumps(metadata, ensure_ascii=False, indent=2).replace('<', r'\u003c')
    out = Path(path[1:]) / 'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f'''<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)} | ExplainMe</title>
  <meta name="description" content="{escape(description)}">
  <link rel="canonical" href="{SITE}{path}">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:type" content="{'article' if kind == 'Article' else 'website'}">
  <meta property="og:url" content="{SITE}{path}">
  <meta property="og:image" content="{SITE}/assets/social-card.jpg">
  <link rel="icon" type="image/png" href="/assets/favicon-32x32.png">
  <link rel="stylesheet" href="{stylesheet_url('/assets/fonts/fonts.css')}">
  <link rel="stylesheet" href="{stylesheet_url('/styles.css')}">
  <link rel="stylesheet" href="{stylesheet_url('/guides/parents.css')}">
  <script type="application/ld+json">
{indent(data, '    ')}
  </script>
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
{header}  <main class="container parents" id="main">
{body}
  </main>

{footer}''')


cards = []
paths = ['/guides/']
for guide in GUIDES:
    path = f'/guides/{guide.slug}/'
    paths.append(path)
    cards.append(f'''      <li>
        <a href="{path}">
          <span class="eyebrow">{escape(guide.topic)}</span>
          <h2>{escape(guide.title)}</h2>
          <p>{escape(guide.description)}</p>
          <span class="arrow" aria-hidden="true">↗</span>
        </a>
      </li>''')
    sections = '\n'.join(f'''      <section>
        <h2>{escape(heading)}</h2>
        <p>{escape(copy)}</p>
      </section>''' for heading, copy in guide.sections)
    publish(path, guide.title, guide.description, f'''    <article>
      <a class="back" href="/guides/">← All parent guides</a>
      <p class="eyebrow">{escape(guide.topic)}</p>
      <h1>{escape(guide.title)}</h1>
      <p class="opening">{escape(guide.opener)}</p>
      <blockquote>“{escape(guide.quote)}”</blockquote>
{sections}
      <aside>
        <h2>Try it with ExplainMe</h2>
        <p>{escape(guide.example)}</p>
        <a href="{guide.video}">{escape(guide.video_title)} →</a>
      </aside>
      <nav aria-label="More for parents">
        <a href="/guides/{guide.related}/">{escape(titles[guide.related])}</a>
        <a href="/faq/">Family check-in FAQs</a>
      </nav>
    </article>''', 'Article')

cards = '\n'.join(cards)
publish('/guides/', 'Parent guides for family check-ins',
        'Practical ideas for talking with children and teens about feelings, from after-school conversations to privacy and asking for help.',
        f'''    <p class="eyebrow">For parents and carers</p>
    <h1>Parent <em>guides</em></h1>
    <p class="opening">What could I say next? Find a familiar moment below and try a few words that feel right for your family.</p>
    <ul class="reading-list">
{cards}
    </ul>
    <a class="text-link" href="/faq/">Questions about using ExplainMe? Visit the family FAQs →</a>''', 'CollectionPage')

sitemap = Path('sitemap.xml')
rest = re.sub(r'  <url><loc>https://explainme\.co\.uk/guides/[^<]*</loc></url>\n', '', sitemap.read_text())
entries = ''.join(f'  <url><loc>{SITE}{path}</loc></url>\n' for path in paths)
sitemap.write_text(rest.replace('</urlset>', entries + '</urlset>'))

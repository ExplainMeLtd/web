"""Generate static video pages from local captions, preserving script-free playback.
Run from the repo root after updating the guides, captions or website navigation.
"""
import json
from html import escape
from pathlib import Path
from textwrap import indent

from version_stylesheets import stylesheet_url

guides = [
    ('getting-started', 'Getting started', '1:20',
     'Sign in with Apple, add your first child and set a PIN for Child Mode.',
     'M4 13 13 4l8-2-2 8-9 9-1-5z M9 14l-5 5 M4 15l-2 6 6-2 M14 8l2 2'),
    ('children', 'Introducing ExplainMe to your child', '1:19',
     'Find a quiet moment to offer your child a choice. Start with the faces and let them set the pace.',
     'M12 21S2 15 2 8.5C2 3 8 1 12 6c4-5 10-3 10 2.5C22 15 12 21 12 21Z'),
    ('noah', 'A first check-in with Noah', '1:25',
     'Follow Noah in Shared Child Mode as he explains what felt hard and asks for a quiet break.',
     'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0 M8 14q4 5 8 0 M9 9v1 M15 9v1'),
    ('teens', 'Introducing Teen Trust', '1:30',
     'Give your teen space to explore on their own and explain what you can see on a linked phone.',
     'M12 2 3 6v5q0 7 9 11 9-4 9-11V6Z M8 12l3 3 5-6'),
    ('isla', 'Talking it through with Isla', '1:24',
     'See how Isla uses EM, previews what she could share and chooses to keep her check-in private.',
     'M20 14q2-2 2-5 0-7-10-7T2 9q0 4 4 6l-1 5 6-4h2 M8 9h.1 M12 9h.1 M16 9h.1 M16 18l5 3-1-4'),
    ('insights', 'Check-ins and weekly insights', '1:29',
     'Read a shared check-in and explore a sample week with Premium Insights. See what patterns can tell you and what to ask your child.',
     'M3 3v18h18 M8 16v-5 M13 16V5 M18 16V8'),
]


# Keep search copy separate from the short playlist labels. Dates refer to
# publication of each video edition, not the last rebuild of its HTML page.
search_metadata = {
    'getting-started': (
        'Set up family check-ins on iPhone', '2026-12-24',
        'Set up ExplainMe Family on your iPhone. Sign in with Apple, add your first child and choose a PIN for Child Mode.'),
    'children': (
        'Introducing check-ins to your child', '2026-12-24',
        'Introduce ExplainMe at a quiet moment. See how to use the faces to talk about feelings and let your child choose when to start.'),
    'noah': (
        'Noah’s first emotional check-in', '2026-12-24',
        'Follow Noah through his first ExplainMe check-in in Shared Child Mode. See how he describes what felt hard and asks for a quiet break.'),
    'teens': (
        'Teen Trust and what parents can see', '2026-12-26',
        'Explore Teen Trust in ExplainMe. Learn how to talk with your teen about what stays private and what you can see on a linked phone.'),
    'isla': (
        'How Isla keeps a teen check-in private', '2026-12-26',
        'Watch Isla talk through her feelings with EM in ExplainMe, preview what she could share and choose to keep her check-in private.'),
    'insights': (
        'Understanding weekly check-in insights', '2026-12-24',
        'Read a shared check-in and explore a sample week in ExplainMe Premium Insights. Learn how to use patterns to start a conversation with your child.'),
}


def url(slug):
    return '/tutorials/' if slug == 'getting-started' else f'/tutorials/{slug}/'


def row(guide, selected):
    slug, title, duration, _, icon = guide
    current = ' aria-current="page"' if slug == selected else ''
    return f"""          <li><a data-guide href="{url(slug)}"{current}>
            <span class="symbol"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="{icon}"/></svg></span>
            <span>{title}</span><span class="runtime">{duration}</span>
          </a></li>"""


watch = Path('watch/index.html').read_text()
header = watch[watch.index('  <body>'):watch.index('    <main')].replace(
    'href="/tutorials/"', 'href="/tutorials/" aria-current="true"', 1)
footer = watch[watch.index('    <footer'):]
for number, (slug, title, duration, description, _) in enumerate(guides, 1):
    base = f'/assets/tutorials/{slug}'
    minutes, seconds = map(int, duration.split(':'))
    search_title, published, search_description = search_metadata[slug]
    video = {
        '@context': 'https://schema.org',
        '@type': 'VideoObject',
        'name': title,
        'description': search_description,
        'thumbnailUrl': f'https://explainme.co.uk{base}.jpg',
        'contentUrl': f'https://explainme.co.uk{base}.mp4',
        'uploadDate': published,
        'duration': f'PT{minutes}M{seconds}S',
        'inLanguage': 'en-GB',
    }
    metadata = json.dumps(video, ensure_ascii=False, indent=2).replace('<', r'\u003c')
    cues = Path(base[1:] + '.vtt').read_text().strip().split('\n\n')[1:]
    words = [' '.join(cue.splitlines()[2:]) for cue in cues]
    transcript = '\n'.join('            <p>' + escape(' '.join(words[i:i+3])) + '</p>'
                           for i in range(0, len(words), 3))
    playlist = '\n'.join(row(g, slug) for g in guides)
    target = Path(url(slug)[1:]) / 'index.html'
    target.parent.mkdir(exist_ok=True, parents=True)
    target.write_text(f"""<!doctype html>
<html lang="en-GB">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>{escape(search_title)} | ExplainMe tutorials</title>
    <script type="application/ld+json">
{indent(metadata, '      ')}
    </script>
    <meta name="description" content="{escape(search_description)}" />
    <meta name="theme-color" content="#faf8f2" />
    <link rel="canonical" href="https://explainme.co.uk{url(slug)}" />
    <link rel="icon" type="image/png" href="/assets/favicon-32x32.png" />
    <link rel="stylesheet" href="{stylesheet_url('/assets/fonts/fonts.css')}" />
    <link rel="stylesheet" href="{stylesheet_url('/styles.css')}" />
    <link rel="stylesheet" href="{stylesheet_url('/tutorials/guides.css')}" />
  </head>
{header}    <main class="container guides" id="main">
      <h1>Video <em>tutorials</em></h1>
      <p class="intro">Short guides for parents and carers. Choose a video to watch at your own pace.</p>
      <div class="library">
        <article aria-labelledby="selected">
          <video aria-label="{title}" controls playsinline preload="none" width="1920" height="1080"
            src="{base}.mp4" poster="{base}.jpg">
            <track default kind="captions" label="English" srclang="en" src="{base}.vtt" />
            <a href="{base}.mp4">Download the video</a>
          </video>
          <div class="info"><span>Guide {number} of 6</span><span>{duration}</span><span><b>CC</b> English</span></div>
          <h2 id="selected">{title}</h2>
          <p>{description}</p>
          <details>
            <summary>Video transcript</summary>
            <div id="transcript">
{indent(transcript, '  ')}
            </div>
          </details>
          <p><a class="text-link" href="/faq/">Family check-in FAQs <span aria-hidden="true">→</span></a></p>
        </article>
        <nav class="playlist" aria-label="Video tutorials">
          <h2>All tutorials <span>6 videos</span></h2>
          <ol>
{playlist}
          </ol>
          <p>Use the captions menu in the player to turn English subtitles on or off.</p>
        </nav>
      </div>
      <p class="credit">These guides use fictional families, app screens and AI narration. Isla’s conversation with EM is scripted.</p>
    </main>
{footer}""")

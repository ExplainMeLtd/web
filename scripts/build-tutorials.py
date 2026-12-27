"""Generate static video pages from local captions, preserving script-free playback.
Run from the repo root after updating the guides, captions or website navigation.
"""
from html import escape
from pathlib import Path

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
    <title>{title} | ExplainMe video tutorials</title>
    <meta name="description" content="{description}" />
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
{transcript}
          </details>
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

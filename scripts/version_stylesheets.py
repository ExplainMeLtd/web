"""Refresh content-based versions for the static site's local CSS links."""
from hashlib import sha256
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
CSS_LINK = re.compile(r'''(\bhref=["'])(/[^/"'?#][^"'?#]*\.css)(?:\?v=[\w.-]+)?(?=["'])''')


def stylesheet_url(path):
    version = sha256((ROOT / path.lstrip('/')).read_bytes()).hexdigest()[:12]
    return f'{path}?v={version}'


if __name__ == '__main__':
    for page in ROOT.rglob('index.html'):
        source = page.read_text()
        updated = CSS_LINK.sub(lambda match: match[1] + stylesheet_url(match[2]), source)
        if updated != source:
            page.write_text(updated)
            print(page.relative_to(ROOT))

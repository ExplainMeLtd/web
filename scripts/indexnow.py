"""Preview sitemap changes by default. Only --submit sends a notification."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import time
from urllib.error import URLError
from urllib.request import Request, urlopen
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
HOST = 'explainme.co.uk'
BASE = 'https://' + HOST
KEY = 'ff31fa51c03cdb9e0c3f5b357db4c541'


def pages(xml):
    result = {}
    for item in ElementTree.fromstring(xml).findall('{*}url'):
        url = item.findtext('{*}loc', '')
        path = url.removeprefix(BASE)
        if (not url.startswith(BASE) or not re.fullmatch(r'/(?:[a-z0-9-]+/)*', path)
                or path.split('/')[1] in ('unsubscribe', 'docs', 'tests', 'scripts')):
            raise ValueError(f'Unexpected sitemap URL: {url}')
        result[path[1:] + 'index.html'] = url
    if not result:
        raise ValueError('Empty sitemap')
    return result


def changed(current, previous, paths):
    return [url for path, url in current.items() if path not in previous or path in paths]


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)


def check_live(urls):
    files = {f'/{KEY}.txt': KEY.encode(), '/sitemap.xml': (ROOT / 'sitemap.xml').read_bytes(),
             '/robots.txt': (ROOT / 'robots.txt').read_bytes()}
    for url in urls:
        path = url[len(BASE):]
        files[path] = (ROOT / path[1:] / 'index.html').read_bytes()
    for path, expected in files.items():
        response = urlopen(BASE + path, timeout=15)
        if response.status != 200 or response.read().strip() != expected.strip():
            raise RuntimeError(f'Live content differs: {path}')


def run(urls, submit=False, attempts=1):
    if submit and not urls:
        print('No changed sitemap pages.')
        return
    if set(urls).difference(pages((ROOT / 'sitemap.xml').read_bytes()).values()):
        raise ValueError('Only public sitemap URLs may be checked or submitted')
    for attempt in range(attempts):
        try:
            check_live(urls)
            break
        except (URLError, TimeoutError, RuntimeError) as error:
            if attempt + 1 == attempts:
                raise
            print(f'Waiting for GitHub Pages: {error}', flush=True)
            time.sleep(30)
    print(f'Live key, sitemap and robots.txt verified. Pages checked: {len(urls)}.')
    if submit:
        data = json.dumps(dict(host=HOST, key=KEY, urlList=urls)).encode()
        request = Request('https://api.indexnow.org/indexnow', data,
                          {'Content-Type': 'application/json; charset=utf-8'})
        status = urlopen(request, timeout=30).status
        if status not in (200, 202):
            raise RuntimeError(f'IndexNow returned HTTP {status}')
        print(f'IndexNow received the batch (HTTP {status}). Indexing is not guaranteed.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--before', help='Previous main commit SHA')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--submit', action='store_true')
    mode.add_argument('--check-live', action='store_true')
    args = parser.parse_args()
    current = pages((ROOT / 'sitemap.xml').read_bytes())
    if args.before:
        if not re.fullmatch('[0-9a-f]{40}', args.before):
            parser.error('Expected a full commit SHA')
        previous = pages(git('show', args.before + ':sitemap.xml'))
        paths = git('diff', '--name-only', args.before, 'HEAD').decode().splitlines()
        urls = changed(current, previous, paths)
    else:
        if args.submit:
            parser.error('--submit requires --before')
        urls = list(current.values())
    print(*urls, sep='\n')
    if args.submit or args.check_live:
        run(urls, submit=args.submit, attempts=25 if args.submit else 1)


if __name__ == '__main__':
    main()

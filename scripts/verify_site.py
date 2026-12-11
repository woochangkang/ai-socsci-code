#!/usr/bin/env python3
"""Check local page, fragment, image and asset destinations in the built site."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import json
import sys

ROOT = Path(__file__).resolve().parents[1] / 'public'


class Links(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.ids = set()
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        for key in ['href', 'src']:
            if attrs.get(key):
                self.links.append(attrs[key])


def main():
    errors = []
    pages = list(ROOT.rglob('*.html'))
    parsed = {p: Links(p.read_text()) for p in pages}
    checked = 0
    for path, document in parsed.items():
        # The historical archive is intentionally immutable.
        if 'book-archive' in path.relative_to(ROOT).parts:
            continue
        checked += 1
        for link in document.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            if target.is_dir():
                target /= 'index.html'
            if not target.is_file():
                errors.append([str(path.relative_to(ROOT)), link, 'missing file'])
            elif url.fragment and target in parsed and unquote(url.fragment) not in parsed[target].ids:
                errors.append([str(path.relative_to(ROOT)), link, 'missing fragment'])
    print(json.dumps({'pages_checked': checked, 'errors': errors}, ensure_ascii=False, indent=2))
    return bool(errors)


if __name__ == '__main__':
    sys.exit(main())

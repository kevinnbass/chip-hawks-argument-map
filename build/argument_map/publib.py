"""The public repository's stand-in for the project's saved-page library and fact tables (used only when a `public_inputs`
folder stands beside build_argument_map.py).

The project builds this page from its own saved copies of every source. Many of those copies are press pages and are not ours to
publish, so the public repository carries, for each source, only the passages the build looked at: around every quotation it found,
a window of the saved text (public_inputs/windows.tsv, recorded during the project's own build). The build reads them through the
same calls it makes on the saved pages, so it reproduces the page byte for byte. To check a quotation against its source itself,
open the address in data/sources.tsv; the saved copy's sha256 is there too.

Files: facts.tsv (the facts the page cites: id, sid, exact_words, source, page_date), windows.tsv (sid, kind, text; kind 'squash'
is the saved text with spaces and quotation marks removed, 'spaced' with spaces kept, 'data' a saved data file squashed),
addresses.tsv (sid, address), BUILD_DATE (the date the page prints)."""
import csv, datetime, re, sys, unicodedata
from pathlib import Path

PUB = Path(__file__).resolve().parent / 'public_inputs'
csv.field_size_limit(sys.maxsize)


def norm(s):
    s = unicodedata.normalize('NFKC', s)
    for a, b in (('’', "'"), ('‘', "'"), ('ʼ', "'"), ('“', '"'), ('”', '"'), ('—', '-'), ('–', '-'), ('ﬃ', 'ffi'), ('ﬄ', 'ffl'), ('ﬁ', 'fi'), ('ﬂ', 'fl'), ('ﬀ', 'ff')):
        s = s.replace(a, b)
    s = re.sub('[​‌‍⁠﻿­]', '', s)
    return re.sub(r'\s+', ' ', s).lower()


def squash(s):
    return re.sub(r'[\s"\']+', '', norm(s))


def _tsv(name):
    with open(PUB / name, encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter='\t'))


_win = None


def _windows(kind, sid):
    global _win
    if _win is None:
        _win = {}
        for r in _tsv('windows.tsv'): _win.setdefault((r['kind'], r['sid']), []).append(r['text'])
    return _win.get((kind, sid), [])


def page(sid):
    return '|'.join(_windows('squash', sid))


def has(quote, sid):
    q = squash(quote)
    return len(q) >= 6 and q in page(sid)


def spaced(sid):
    return ' | '.join(_windows('spaced', sid))


def in_data_file(words, sid):
    q = squash(words)
    return len(q) >= 6 and q in '|'.join(_windows('data', sid))


_addr = None


def url_of(sid):
    global _addr
    if _addr is None: _addr = {r['sid']: r['address'] for r in _tsv('addresses.tsv')}
    return _addr.get(sid) or None


def build_date():
    return datetime.date.fromisoformat((PUB / 'BUILD_DATE').read_text(encoding='utf-8').strip())


class B:
    @staticmethod
    def load():
        return {r['id']: r for r in _tsv('facts.tsv')}

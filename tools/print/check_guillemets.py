#!/usr/bin/env python3
"""Flag Quran text left inside «» instead of ﴿﴾ (committee round 2, action 13).

usage: python3 check_guillemets.py <book.docx> [--strict]
Every «…» span of three words or more in body text, tables and footnotes is reduced to its consonantal skeleton
and searched in the whole mushaf. A hit means a Quran passage is being shown as an ordinary quotation.
Reference lists are skipped. With --strict the exit status is 1 when any hit is found.
"""
import sys, re
import docx
from check_verses import texts, find_anywhere
from arnorm import skel

SPAN = re.compile(r'«([^«»]{8,400})»')
REFH = re.compile(r'^(المراجع|قائمة المراجع|المصادر والمراجع|ثبت المراجع|المصادر)\s*$')


def main():
    path = sys.argv[1]
    d = docx.Document(path)
    hits, in_refs = [], False
    items = list(texts(d))
    from docx.oxml.ns import qn
    part = next((r.target_part for r in d.part.rels.values() if r.reltype.endswith('/footnotes')), None)
    notes = []
    if part is not None:
        from lxml import etree
        root = part._element if hasattr(part, '_element') else etree.fromstring(part.blob)
        for fn in root.iter(qn('w:footnote')):
            notes.append((f"FN{fn.get(qn('w:id'))}", ''.join(x.text or '' for x in fn.iter(qn('w:t')))))
    start = int(len(items) * 0.6)   # a reference list sits at the end; the TOC also names it near the start
    for n, (pid, t) in enumerate(items):
        if n >= start and not pid.startswith('T') and REFH.match(t.strip()):
            in_refs = True
        if in_refs:
            continue
        for m in SPAN.finditer(t):
            frag = m.group(1).strip()
            if len(frag.split()) < 3:
                continue
            s = skel(frag)
            if len(s) < 10:
                continue
            k = find_anywhere(s)
            if k:
                hits.append((pid, frag[:70], f'{k[0][0]}:{k[0][1]}'))
    for pid, t in notes:
        for m in SPAN.finditer(t):
            frag = m.group(1).strip()
            if len(frag.split()) < 3 or len(skel(frag)) < 10:
                continue
            k = find_anywhere(skel(frag))
            if k:
                hits.append((pid, frag[:70], f'{k[0][0]}:{k[0][1]}'))
    for h in hits:
        print('  QURAN-IN-«»', *h)
    print('quran passages in «»:', len(hits))
    if '--strict' in sys.argv and hits:
        sys.exit(1)


if __name__ == '__main__':
    main()

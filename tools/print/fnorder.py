"""Renumber footnotes in reading order: python3 fnorder.py <in.docx> [<out.docx>]

LibreOffice prints the note with id n under the n-th marker, whatever the marker's own id says.
Notes added in later editing rounds have high ids, so the PDF showed the wrong note text under
most markers. This rewrites every w:footnoteReference id to its reading-order position, renumbers
footnotes.xml to match, sorts the notes, gives a second marker of the same note its own copy, and
drops notes no marker points to. Separator notes
(those with a w:type) keep their ids."""
import sys, zipfile, re, shutil, tempfile, os
from copy import deepcopy
from lxml import etree

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
q = lambda t: '{%s}%s' % (W, t)


def renumber(src, dst):
    zin = zipfile.ZipFile(src)
    doc = etree.fromstring(zin.read('word/document.xml'))
    fns = etree.fromstring(zin.read('word/footnotes.xml'))
    special = [f for f in fns.findall(q('footnote')) if f.get(q('type'))]
    base = max([int(f.get(q('id'))) for f in special] + [0]) + 1
    normal = {f.get(q('id')): f for f in fns.findall(q('footnote')) if not f.get(q('type'))}
    refs = list(doc.iter(q('footnoteReference')))
    order, seen, dup = [], set(), 0  # (old id, new id) per marker; a second marker gets a copy
    for i, r in enumerate(refs):
        old = r.get(q('id'))
        nid = str(base + i)
        order.append((old, nid, old in seen))
        dup += old in seen
        seen.add(old)
        r.set(q('id'), nid)
    missing = sorted({o for o, _, _ in order if o not in normal})
    dropped = [o for o in normal if o not in seen]
    for f in list(normal.values()):
        fns.remove(f)
    for old, nid, again in order:
        if old in normal:
            f = deepcopy(normal[old]) if again else normal[old]
            f.set(q('id'), nid)
            fns.append(f)
    new = {o: n for o, n, _ in order}
    tmp = tempfile.mktemp(suffix='.docx')
    with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as zout:
        for it in zin.infolist():
            data = zin.read(it.filename)
            if it.filename == 'word/document.xml':
                data = etree.tostring(doc, xml_declaration=True, encoding='UTF-8', standalone=True)
            elif it.filename == 'word/footnotes.xml':
                data = etree.tostring(fns, xml_declaration=True, encoding='UTF-8', standalone=True)
            zout.writestr(it, data)
    zin.close()
    shutil.move(tmp, dst)
    moved = sum(1 for o, n, _ in order if o != n)
    return len(refs), moved, dropped, missing, dup


if __name__ == '__main__':
    src = sys.argv[1]
    dst = sys.argv[2] if len(sys.argv) > 2 else src
    n, moved, dropped, missing, dup = renumber(src, dst)
    print(f'fnorder: refs {n}, renumbered {moved}, copied for repeated markers {dup}, dropped unreferenced {dropped}, missing {missing}')

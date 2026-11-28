"""Replace the text of existing footnotes.

usage: python3 fix_notes.py <src.docx> <out.docx> <fixes.json>
fixes: [{"old": "exact current footnote text (or a unique substring of it)", "new": "replacement text",
         "near": "optional: text of the paragraph that holds the reference, to disambiguate"}]
A fix applies only when exactly one footnote matches (after `near` filtering); others are listed.
"""
import sys, json
import docx
from docx.oxml.ns import qn
from lxml import etree

RT_FN = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/footnotes'
txt = lambda e: ''.join(t.text or '' for t in e.iter(qn('w:t')))


def main():
    src, out, fx = sys.argv[1:4]
    d = docx.Document(src)
    part = next(r.target_part for r in d.part.rels.values() if r.reltype == RT_FN)
    root = part._element if hasattr(part, '_element') else etree.fromstring(part.blob)
    notes = {fn.get(qn('w:id')): fn for fn in root.findall(qn('w:footnote'))}
    holder = {}
    for p in d.element.body.iter(qn('w:p')):
        for fr in p.iter(qn('w:footnoteReference')):
            holder[fr.get(qn('w:id'))] = txt(p)
    ok, bad = 0, []
    for f in json.load(open(fx, encoding='utf-8')):
        c = [i for i, fn in notes.items() if f['old'].strip() in txt(fn)]
        if f.get('near'):
            c = [i for i in c if f['near'] in holder.get(i, '')]
        if len(c) != 1:
            bad.append((f['old'][:50], len(c))); continue
        fn = notes[c[0]]
        ts = [t for t in fn.iter(qn('w:t'))]
        ts[0].text = ' ' + f['new'].strip()
        for t in ts[1:]:
            t.text = ''
        ok += 1
    if not hasattr(part, '_element'):
        part._blob = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
    d.save(out)
    print('fixed', ok, 'skipped', len(bad))
    for b in bad:
        print('  SKIP', b)


if __name__ == '__main__':
    main()

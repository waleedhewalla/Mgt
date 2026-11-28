"""Replace the text of a footnote referenced from a given paragraph or cell (IDs as dump.py on the SAME file).
usage: python3 fix_notes_id.py <src.docx> <out.docx> <fixes.json>
fixes: [{"id": "P231", "match": "متفق عليه", "new": "متفق عليه: رواه البخاري (893)، ومسلم (1829)."}]
`match` must select exactly one footnote among those referenced from that paragraph/cell."""
import sys, json
import docx, docx.table
from docx.oxml.ns import qn
from lxml import etree
RT_FN = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/footnotes'
txt = lambda e: ''.join(t.text or '' for t in e.iter(qn('w:t')))
d = docx.Document(sys.argv[1])
body = d.element.body
P = [e for e in body.iterchildren() if e.tag == qn('w:p')]
T = [e for e in body.iterchildren() if e.tag == qn('w:tbl')]
part = next(r.target_part for r in d.part.rels.values() if r.reltype == RT_FN)
root = part._element if hasattr(part, '_element') else etree.fromstring(part.blob)
notes = {fn.get(qn('w:id')): fn for fn in root.findall(qn('w:footnote'))}
ok, bad = 0, []
for f in json.load(open(sys.argv[3], encoding='utf-8')):
    try:
        i = f['id']
        if i.startswith('P'):
            el = P[int(i[1:])]
        else:
            k, r, c = i[1:].split('.')
            el = docx.table.Table(T[int(k) - 1], d).rows[int(r)].cells[int(c)]._tc
        ids = [fr.get(qn('w:id')) for fr in el.iter(qn('w:footnoteReference'))]
        if f.get('exact'):
            c = [n for n in ids if txt(notes[n]).strip() == f['match'].strip()]
        else:
            c = [n for n in ids if f['match'] in txt(notes[n])]
        if 'nth' in f and len(c) > f['nth']:
            c = [c[f['nth']]]
        if len(c) != 1:
            raise ValueError(f'{len(c)} notes match')
        ts = list(notes[c[0]].iter(qn('w:t')))
        ts[0].text = ' ' + f['new'].strip()
        for t in ts[1:]:
            t.text = ''
        ok += 1
    except Exception as ex:
        bad.append((f['id'], f['match'][:30], str(ex)))
if not hasattr(part, '_element'):
    part._blob = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
d.save(sys.argv[2])
print('fixed', ok, 'skipped', len(bad))
for b in bad:
    print('  SKIP', b)

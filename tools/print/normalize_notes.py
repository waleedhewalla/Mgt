"""Renumber footnotes 1..N in the order their references appear in the text, and store them in that order.
Word maps by id, but some programs (LibreOffice among them) map by storage order; this makes both agree.
usage: python3 normalize_notes.py <src.docx> <out.docx>"""
import sys
import docx
from docx.oxml.ns import qn
from lxml import etree
d = docx.Document(sys.argv[1])
part = next(r.target_part for r in d.part.rels.values() if r.reltype.endswith('/footnotes'))
xml_part = hasattr(part, '_element')
root = part._element if xml_part else etree.fromstring(part.blob)
notes = {fn.get(qn('w:id')): fn for fn in root.findall(qn('w:footnote'))}
special = [fn for fn in root.findall(qn('w:footnote')) if fn.get(qn('w:type'))]
refs = list(d.element.body.iter(qn('w:footnoteReference')))
order, newid = [], {}
for r in refs:
    old = r.get(qn('w:id'))
    if old not in newid:
        newid[old] = str(len(newid) + 1)
        order.append(old)
    r.set(qn('w:id'), newid[old])
for fn in list(root.findall(qn('w:footnote'))):
    root.remove(fn)
for fn in special:
    root.append(fn)
for old in order:
    fn = notes[old]
    fn.set(qn('w:id'), newid[old])
    root.append(fn)
if not xml_part:
    part._blob = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
d.save(sys.argv[2])
print('notes renumbered', len(order))

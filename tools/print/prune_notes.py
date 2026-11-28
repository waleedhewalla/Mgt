"""Remove footnotes that no longer have a reference in the text (e.g. their paragraph was deleted).
usage: python3 prune_notes.py <src.docx> <out.docx>"""
import sys
import docx
from docx.oxml.ns import qn
from lxml import etree
RT_FN = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/footnotes'
d = docx.Document(sys.argv[1])
used = {fr.get(qn('w:id')) for fr in d.element.body.iter(qn('w:footnoteReference'))}
part = next(r.target_part for r in d.part.rels.values() if r.reltype == RT_FN)
root = part._element if hasattr(part, '_element') else etree.fromstring(part.blob)
n = 0
for fn in list(root.findall(qn('w:footnote'))):
    if fn.get(qn('w:type')) is None and fn.get(qn('w:id')) not in used:
        root.remove(fn); n += 1
if not hasattr(part, '_element'):
    part._blob = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
d.save(sys.argv[2])
print('pruned', n)

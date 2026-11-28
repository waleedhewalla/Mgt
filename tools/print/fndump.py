"""Print every footnote of a docx with the ID (dump.py scheme) of the paragraph or cell holding it.
usage: python3 fndump.py <book.docx> > out.txt"""
import sys, docx, docx.table
from docx.oxml.ns import qn
from lxml import etree
d = docx.Document(sys.argv[1])
part = next(r.target_part for r in d.part.rels.values() if r.reltype.endswith('/footnotes'))
root = part._element if hasattr(part, '_element') else etree.fromstring(part.blob)
N = {fn.get(qn('w:id')): ''.join(t.text or '' for t in fn.iter(qn('w:t'))).strip() for fn in root.findall(qn('w:footnote'))}
pi = ti = 0
for el in d.element.body.iterchildren():
    if el.tag == qn('w:p'):
        for fr in el.iter(qn('w:footnoteReference')):
            print(f'P{pi}\t{N[fr.get(qn("w:id"))]}')
        pi += 1
    elif el.tag == qn('w:tbl'):
        ti += 1
        t = docx.table.Table(el, d)
        for r, row in enumerate(t.rows):
            seen = set()
            for c, cell in enumerate(row.cells):
                if id(cell._tc) in seen: continue
                seen.add(id(cell._tc))
                for fr in cell._tc.iter(qn('w:footnoteReference')):
                    print(f'T{ti}.{r}.{c}\t{N[fr.get(qn("w:id"))]}')

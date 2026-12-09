"""Turn the ⟦…⟧ footnote markers of a built Book Five docx into real footnotes.

usage: python3 fnmark.py <built.docx> <ops.json>
Writes ops for tools/print/footnotes.py: each «⟦note⟧» is removed from the text and its content becomes a footnote
at that position. Run footnotes.py with these ops on the same built file.
"""
import sys, re, json
import docx, docx.table
from docx.oxml.ns import qn

MARK = re.compile(r'⟦([^⟦⟧]+)⟧')


def items(d):
    pi = ti = 0
    for el in d.element.body.iterchildren():
        if el.tag == qn('w:p'):
            yield f'P{pi}', ''.join(t.text or '' for t in el.iter(qn('w:t')))
            pi += 1
        elif el.tag == qn('w:tbl'):
            ti += 1
            t = docx.table.Table(el, d)
            for r, row in enumerate(t.rows):
                seen = set()
                for c, cell in enumerate(row.cells):
                    if id(cell._tc) in seen:
                        continue
                    seen.add(id(cell._tc))
                    yield f'T{ti}.{r}.{c}', ''.join(x.text or '' for x in cell._tc.iter(qn('w:t')))


def main():
    d = docx.Document(sys.argv[1])
    ops, n = [], 0
    for iid, text in items(d):
        for m in MARK.finditer(text):
            old = m.group(0)
            op = {'id': iid, 'old': old, 'new': '', 'note': m.group(1).strip()}
            if text.count(old) > 1:
                op['occ'] = 0  # identical markers: each op removes the first remaining one
            ops.append(op); n += 1
    json.dump(ops, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0)
    print('markers', n)


if __name__ == '__main__':
    main()

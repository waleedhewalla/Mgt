"""Export a span of a book (paragraph IDs as dump.py prints them) to an editable markdown for rewriting.

usage: python3 chexport.py <book.docx> <startP> <endP> <out.md>
  The span covers body elements from paragraph P<startP> up to (not including) paragraph P<endP>; tables inside it are
  included. Output lines:
    @P12 [Heading 2] text…[^345]…      a paragraph (style in brackets when not Normal); [^id] = existing footnote reference
    @P13 [IMAGE] …                     a paragraph holding a drawing/picture: must be kept with «@keep P13»
    [ALIGN center] / [SIZE n]           special formatting (titles, epigraphs): keep with «@keep P13» or reword with «@as P13 text»
    @T7                                a table, followed by its rows as «| a | b |» lines (read-only view)
  then «=== NOTES ===» and «[^id]: text» for every footnote referenced in the span.
"""
import sys, docx
from docx.oxml.ns import qn

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'


def ptext(el):
    s = ''
    for r in el.iter():
        if r.tag == qn('w:t'):
            s += r.text or ''
        elif r.tag == qn('w:footnoteReference'):
            s += f'[^{r.get(qn("w:id"))}]'
        elif r.tag in (qn('w:tab'),):
            s += ' '
    return s


def main():
    src, a, b, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    d = docx.Document(src)
    styles = {s.style_id: s.name for s in d.styles}
    rel = next(r for r in d.part.rels.values() if r.reltype.endswith('/footnotes'))
    froot = rel.target_part._element if hasattr(rel.target_part, '_element') else None
    if froot is None:
        from lxml import etree
        froot = etree.fromstring(rel.target_part.blob)
    notes = {f.get(qn('w:id')): ''.join(t.text or '' for t in f.iter(qn('w:t'))).strip() for f in froot.findall(qn('w:footnote'))}
    pi = ti = 0
    inside = False
    lines, used = [], []
    for el in d.element.body.iterchildren():
        if el.tag == qn('w:p'):
            if pi == a:
                inside = True
            if pi == b:
                inside = False
            if inside:
                st = ''
                ps = el.find(qn('w:pPr'))
                if ps is not None and ps.find(qn('w:pStyle')) is not None:
                    sid = ps.find(qn('w:pStyle')).get(qn('w:val'))
                    nm = styles.get(sid, sid)
                    if nm != 'Normal':
                        st = f' [{nm}]'
                if el.find('.//' + W + 'drawing') is not None or el.find('.//' + W + 'pict') is not None:
                    st += ' [IMAGE]'
                jc = el.find('.//' + W + 'jc')
                if jc is not None and jc.get(W + 'val') in ('center', 'left', 'right') and ps is not None and ps.find(W + 'jc') is not None:
                    st += f' [ALIGN {jc.get(W + "val")}]'
                if any(r.find(W + 'rPr/' + W + 'szCs') is not None for r in el.iter(W + 'r')):
                    szs = {r.find(W + 'rPr/' + W + 'szCs').get(W + 'val') for r in el.iter(W + 'r') if r.find(W + 'rPr/' + W + 'szCs') is not None}
                    st += f' [SIZE {"/".join(sorted(szs))}]'
                if el.find('.//' + W + 'sectPr') is not None:
                    st += ' [SECTION-BREAK]'
                t = ptext(el)
                used += [r.get(qn('w:id')) for r in el.iter(qn('w:footnoteReference'))]
                lines.append(f'@P{pi}{st} {t}')
            pi += 1
        elif el.tag == qn('w:tbl'):
            ti += 1
            if inside:
                lines.append(f'@T{ti}')
                for tr in el.iter(qn('w:tr')):
                    cells = []
                    for tc in tr.iter(qn('w:tc')):
                        cells.append(ptext(tc).replace('|', '/'))
                        used += [r.get(qn('w:id')) for r in tc.iter(qn('w:footnoteReference'))]
                    lines.append('| ' + ' | '.join(cells) + ' |')
    import collections, re as _re
    sizes = collections.Counter(m for l in lines for m in _re.findall(r'\[SIZE ([0-9/]+)\]', l))
    mode = sizes.most_common(1)[0][0] if sizes else None
    lines = [l.replace(f' [SIZE {mode}]', '').replace(' [ALIGN right]', '') for l in lines]
    seen = []
    for u in used:
        if u not in seen:
            seen.append(u)
    lines.append('=== NOTES ===')
    lines += [f'[^{u}]: {notes.get(u, "")}' for u in seen]
    open(out, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print('exported paragraphs/tables', sum(1 for l in lines if l.startswith('@P')), sum(1 for l in lines if l.startswith('@T')), 'notes', len(seen))


main()

"""Replace a span of a book with a rewritten version (markdown produced from chexport.py output).

usage: python3 chimport.py <src.docx> <out.docx> <startP> <endP> <rewrite.md> [more spans: startP endP rewrite.md ...]
  Spans use the paragraph IDs of <src.docx> (as dump.py/chexport.py print them); several spans are applied together.
Rewrite format, one block per line:
  @keep P12            keep that original paragraph unchanged here (chapter-number lines, images, section breaks…)
  @as P12 text         a new paragraph formatted exactly like original P12 (to reword a title/epigraph/special line)
  @T7                  put original table 7 here (every table of the span must be placed once or dropped)
  @drop T7             remove table 7
  ## text              heading level 2 (styled like the span's Heading 2)       ### text   heading level 3
  @cap text            table/figure caption (styled like the span's captions)
  ﴿…﴾ …               a line starting with ﴿ is a verse line (styled like the span's verse paragraphs)
  anything else        a body paragraph
Inside text: [^123] reuses existing footnote 123; [^+ text of a new note] creates a new footnote; **bold**.
Paragraphs of the span that are not kept are removed; footnotes left without a reference are reported (run prune_notes.py
and normalize_notes.py afterwards). Paragraphs carrying a section break are kept automatically at the end if not kept.
"""
import sys, re, copy
import docx
from docx.oxml.ns import qn
from lxml import etree

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
XS = '{http://www.w3.org/XML/1998/namespace}space'
TOK = re.compile(r'(\[\^\+[^\]]+\]|\[\^\d+\]|\*\*[^*]+\*\*)')


def el(tag):
    return etree.SubElement(etree.Element('x'), qn(tag)).__copy__() if False else etree.Element(qn(tag))


def style_name(d, p):
    ps = p.find(qn('w:pPr'))
    if ps is None or ps.find(qn('w:pStyle')) is None:
        return 'Normal'
    sid = ps.find(qn('w:pStyle')).get(qn('w:val'))
    for s in d.styles:
        if s.style_id == sid:
            return s.name
    return sid


def text_of(p):
    return ''.join(t.text or '' for t in p.iter(qn('w:t')))


def first_text_rpr(p):
    for r in p.iter(qn('w:r')):
        if r.find(qn('w:t')) is not None and r.find(qn('w:footnoteReference')) is None:
            rp = r.find(qn('w:rPr'))
            return copy.deepcopy(rp) if rp is not None else None
    return None


class Book:
    def __init__(self, path):
        self.d = docx.Document(path)
        rel = next(r for r in self.d.part.rels.values() if r.reltype.endswith('/footnotes'))
        self.fpart = rel.target_part
        self.froot = self.fpart._element if hasattr(self.fpart, '_element') else etree.fromstring(self.fpart.blob)
        self.notes = {f.get(qn('w:id')): f for f in self.froot.findall(qn('w:footnote'))}
        self.next_id = max(int(i) for i in self.notes) + 1
        body = self.d.element.body
        self.ref_rpr = None
        for r in body.iter(qn('w:r')):
            if r.find(qn('w:footnoteReference')) is not None:
                self.ref_rpr = copy.deepcopy(r.find(qn('w:rPr')))
                break
        self.note_tpl = next(f for f in self.froot.findall(qn('w:footnote')) if f.get(qn('w:type')) is None)

    def new_note(self, text):
        f = copy.deepcopy(self.note_tpl)
        nid = str(self.next_id); self.next_id += 1
        f.set(qn('w:id'), nid)
        ps = f.findall(qn('w:p'))
        for extra in ps[1:]:
            f.remove(extra)
        p = ps[0]
        runs = p.findall(qn('w:r'))
        trpr = None
        for r in runs:
            if r.find(qn('w:footnoteRef')) is None:
                if r.find(qn('w:rPr')) is not None and trpr is None:
                    trpr = copy.deepcopy(r.find(qn('w:rPr')))
                p.remove(r)
        for h in p.findall(qn('w:hyperlink')):
            p.remove(h)
        r = etree.SubElement(p, qn('w:r'))
        if trpr is not None:
            r.append(trpr)
        t = etree.SubElement(r, qn('w:t')); t.set(XS, 'preserve'); t.text = ' ' + text.strip()
        self.froot.append(f)
        self.notes[nid] = f
        return nid

    def save(self, out):
        if not hasattr(self.fpart, '_element'):
            self.fpart._blob = etree.tostring(self.froot, xml_declaration=True, encoding='UTF-8', standalone=True)
        self.d.save(out)


def build_par(book, tpl, line, warn):
    p = etree.Element(qn('w:p'))
    ppr = tpl.find(qn('w:pPr'))
    if ppr is not None:
        ppr = copy.deepcopy(ppr)
        for s in ppr.findall(qn('w:sectPr')):
            ppr.remove(s)
        p.append(ppr)
    rpr = first_text_rpr(tpl)
    for tok in TOK.split(line):
        if not tok:
            continue
        if tok.startswith('[^+'):
            nid = book.new_note(tok[3:-1])
            tok = f'[^{nid}]'
        if tok.startswith('[^'):
            nid = tok[2:-1]
            if nid not in book.notes:
                warn.append(f'unknown footnote {nid}')
                continue
            r = etree.SubElement(p, qn('w:r'))
            if book.ref_rpr is not None:
                r.append(copy.deepcopy(book.ref_rpr))
            fr = etree.SubElement(r, qn('w:footnoteReference')); fr.set(qn('w:id'), nid)
            continue
        bold = tok.startswith('**') and tok.endswith('**')
        txt = tok[2:-2] if bold else tok
        r = etree.SubElement(p, qn('w:r'))
        rp = copy.deepcopy(rpr) if rpr is not None else etree.Element(qn('w:rPr'))
        if bold:
            for tag in ('w:b', 'w:bCs'):
                e = rp.find(qn(tag))
                if e is None:
                    rp.insert(0 if tag == 'w:b' else 1, etree.Element(qn(tag)))
                else:
                    e.attrib.pop(qn('w:val'), None)
        if len(rp):
            r.append(rp)
        t = etree.SubElement(r, qn('w:t')); t.set(XS, 'preserve'); t.text = txt
    return p


def apply(book, a, b, md, warn):
    d = book.d
    body = d.element.body
    kids = list(body.iterchildren())
    pi = ti = 0
    span, pmap, tmap = [], {}, {}
    inside = False
    for e in kids:
        if e.tag == qn('w:p'):
            if pi == a: inside = True
            if pi == b: inside = False
            if inside: span.append(e); pmap[pi] = e
            pi += 1
        elif e.tag == qn('w:tbl'):
            ti += 1
            if inside: span.append(e); tmap[ti] = e
    if not span:
        raise SystemExit(f'empty span {a}-{b}')
    # templates
    def find_tpl(pred, scope):
        for e in scope:
            if e.tag == qn('w:p') and pred(e):
                return e
        return None
    pars = [e for e in span if e.tag == qn('w:p')]
    allp = list(body.iter(qn('w:p')))
    tpl = {}
    def first(*cands):
        for c in cands:
            if c is not None:
                return c
        return None
    tpl['h2'] = first(find_tpl(lambda e: style_name(d, e) == 'Heading 2', pars), find_tpl(lambda e: style_name(d, e) == 'Heading 2', allp))
    tpl['h3'] = first(find_tpl(lambda e: style_name(d, e) == 'Heading 3', pars), find_tpl(lambda e: style_name(d, e) == 'Heading 3', allp), tpl['h2'])
    def is_bold_head(e):
        rs = [r for r in e.iter(qn('w:r')) if r.find(qn('w:t')) is not None]
        return 0 < len(text_of(e).strip()) < 90 and rs and all(r.find(qn('w:rPr')) is not None and r.find(qn('w:rPr')).find(qn('w:b')) is not None for r in rs)
    def centered(e):
        pp = e.find(qn('w:pPr')); j = pp.find(qn('w:jc')) if pp is not None else None
        return j is not None and j.get(qn('w:val')) == 'center'
    if tpl['h2'] is None:
        tpl['h2'] = find_tpl(lambda e: is_bold_head(e) and not centered(e) and not re.match(r'^(الفصل|الباب)\s', text_of(e).strip()), pars)
    if tpl['h3'] is None:
        tpl['h3'] = tpl['h2']
    normals = [e for e in pars if style_name(d, e) == 'Normal' and len(text_of(e)) > 80 and e.find('.//{%s}drawing' % W) is None]
    tpl['body'] = max(normals, key=lambda e: len(text_of(e))) if normals else pars[0]
    def jc(e):
        pp = e.find(qn('w:pPr')); j = pp.find(qn('w:jc')) if pp is not None else None
        return j.get(qn('w:val')) if j is not None else ''
    bj = jc(tpl['body'])
    verses = [e for e in pars if text_of(e).strip().startswith('﴿') and len(text_of(e)) < 400 and style_name(d, e) == 'Normal']
    vs_same = [e for e in verses if jc(e) == bj]
    tpl['verse'] = first(vs_same[-1] if vs_same else None, verses[-1] if verses else None, tpl['body'])
    tpl['cap'] = first(find_tpl(lambda e: re.match(r'^\s*(جدول|شكل)\s', text_of(e) or '') is not None and len(text_of(e)) < 200, pars), tpl['body'])
    for k_ in ('h2', 'h3'):
        if tpl[k_] is None:
            tpl[k_] = tpl['body']; warn.append('no heading template found; headings use body style')
    tpl = {k: copy.deepcopy(v) for k, v in tpl.items()}
    sect = [e for e in pars if e.find('.//' + qn('w:sectPr')) is not None]
    new, kept, placed = [], set(), set()
    for raw in open(md, encoding='utf-8').read().split('\n'):
        line = raw.strip()
        if not line or line.startswith('=== NOTES') or re.match(r'^\[\^\d+\]:', line):
            continue
        m = re.match(r'^@keep\s+P(\d+)$', line)
        if m:
            k = int(m.group(1))
            if k not in pmap: warn.append(f'@keep P{k} not in span'); continue
            new.append(pmap[k]); kept.add(k); continue
        m = re.match(r'^@as\s+P(\d+)\s+(.+)$', line)
        if m:
            k = int(m.group(1))
            if k not in pmap: warn.append(f'@as P{k} not in span'); continue
            np_ = build_par(book, copy.deepcopy(pmap[k]), m.group(2), warn)
            plain = re.sub(r'\[\^[^\]]*\]|\*\*', '', m.group(2)).strip().replace('"', "'")
            for r in pmap[k].iter(qn('w:r')):
                if r.find(qn('w:fldChar')) is not None or r.find(qn('w:instrText')) is not None:
                    rr = copy.deepcopy(r)
                    it = rr.find(qn('w:instrText'))
                    if it is not None and it.text and re.match(r'\s*TC\s+"', it.text):
                        old = re.search(r'TC\s+"([^"]*)"', it.text).group(1)
                        pre = re.match(r'^((?:الفصل|الباب|الملحق)[^:]*:\s*)', old)
                        newt = plain if (not pre or plain.startswith(('الفصل', 'الباب', 'الملحق'))) else pre.group(1) + plain
                        it.text = re.sub(r'TC\s+"[^"]*"', 'TC "' + newt + '"', it.text, count=1)
                    np_.append(rr)
            for b in pmap[k].iter(qn('w:bookmarkStart')):
                np_.insert(1, copy.deepcopy(b))
            new.append(np_); kept.add(k); continue
        m = re.match(r'^@drop\s+T(\d+)$', line)
        if m:
            placed.add(int(m.group(1))); continue
        m = re.match(r'^@T(\d+)$', line)
        if m:
            k = int(m.group(1))
            if k not in tmap: warn.append(f'@T{k} not in span'); continue
            new.append(tmap[k]); placed.add(k); continue
        if line.startswith('|'):
            warn.append('table row line ignored (tables are moved with @T)'); continue
        if line.startswith('### '):
            new.append(build_par(book, tpl['h3'], line[4:], warn))
        elif line.startswith('## '):
            new.append(build_par(book, tpl['h2'], line[3:], warn))
        elif line.startswith('@cap '):
            new.append(build_par(book, tpl['cap'], line[5:], warn))
        elif line.startswith('@'):
            warn.append(f'unknown directive: {line[:40]}')
        elif line.startswith('﴿'):
            new.append(build_par(book, tpl['verse'], line, warn))
        else:
            new.append(build_par(book, tpl['body'], line, warn))
    for k, t in tmap.items():
        if k not in placed:
            warn.append(f'table T{k} not placed: appended at end'); new.append(t)
    for e in sect:
        if e not in new:
            new.append(e)
    pos = kids.index(span[0])
    for e in span:
        body.remove(e)
    for i, e in enumerate(new):
        body.insert(pos + i, e)
    return len(new)


def main():
    src, out = sys.argv[1], sys.argv[2]
    rest = sys.argv[3:]
    spans = [(int(rest[i]), int(rest[i + 1]), rest[i + 2]) for i in range(0, len(rest), 3)]
    spans.sort(key=lambda s: -s[0])  # apply from the end so earlier IDs stay valid
    book = Book(src)
    before = {r.get(qn('w:id')) for r in book.d.element.body.iter(qn('w:footnoteReference'))}
    warn = []
    for a, b, md in spans:
        n = apply(book, a, b, md, warn)
        print(f'span P{a}-P{b}: {n} blocks')
    after = {r.get(qn('w:id')) for r in book.d.element.body.iter(qn('w:footnoteReference'))}
    lost = sorted(before - after, key=int)
    if lost:
        warn.append(f'{len(lost)} footnotes lost their reference: {lost[:30]}')
    for w in warn:
        print('WARN', w)
    book.save(out)


if __name__ == '__main__':
    main()

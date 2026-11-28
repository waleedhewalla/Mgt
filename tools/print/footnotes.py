"""Real Word footnotes for the books: move inline documentation to the foot of the page.

usage: python3 footnotes.py <src.docx> <out.docx> <ops.json> [more.json ...]
IDs are those printed by dump.py on the SAME source file. Op kinds:
  {"id": "P65", "old": " (رواه البخاري)", "new": "", "note": "رواه البخاري (6408)."}
        replace `old` (must occur once in the paragraph, or give "occ": k for the k-th, 0-based) by `new`,
        then put the footnote mark right after `new`.
  {"id": "P65", "anchor": "…آخر الجملة.", "note": "…"}      footnote mark right after `anchor` (occurs once, or "occ")
  {"id": "P65", "end": true, "note": "…"}                   footnote mark at the end of the paragraph
  {"id": "P66", "op": "delete"}                              delete a paragraph (e.g. a reference line moved into a note)
  {"id": "T114", "op": "delete"}                             delete a whole table (e.g. a notes table moved into footnotes)
  {"id": "P65", "old": "…", "new": "…"}                      plain text edit (no "note")
Cell IDs (T<k>.<r>.<c>) work like dump.py's. Ops that cannot be applied are listed and skipped.
The footnote part, styles and relationships are created when missing; notes are RTL and use the body font.
"""
import sys, os, json, copy, re
import docx
from docx.oxml.ns import qn
from docx.opc.packuri import PackURI
from docx.opc.part import Part
from lxml import etree

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
XS = '{http://www.w3.org/XML/1998/namespace}space'
RT_FN = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/footnotes'
CT_FN = 'application/vnd.openxmlformats-officedocument.wordprocessingml.footnotes+xml'
NSDECL = ('xmlns:w="%s" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
          'xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml" '
          'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" mc:Ignorable="w14"' % W)


def q(t): return '{%s}%s' % (W, t)


def ensure_styles(d):
    st = d.styles.element
    ids = {s.get(q('styleId')) for s in st.findall(q('style'))}
    if 'FootnoteText' not in ids:
        st.append(etree.fromstring(
            f'<w:style xmlns:w="{W}" w:type="paragraph" w:styleId="FootnoteText"><w:name w:val="footnote text"/>'
            '<w:basedOn w:val="Normal"/><w:uiPriority w:val="99"/><w:pPr><w:bidi/><w:spacing w:before="0" w:after="20" '
            'w:line="240" w:lineRule="auto"/><w:jc w:val="both"/></w:pPr><w:rPr><w:sz w:val="20"/><w:szCs w:val="20"/>'
            '<w:rtl/></w:rPr></w:style>'))
    if 'FootnoteReference' not in ids:
        st.append(etree.fromstring(
            f'<w:style xmlns:w="{W}" w:type="character" w:styleId="FootnoteReference"><w:name w:val="footnote reference"/>'
            '<w:uiPriority w:val="99"/><w:rPr><w:vertAlign w:val="superscript"/></w:rPr></w:style>'))


def footnotes_part(d):
    dp = d.part
    for rel in dp.rels.values():
        if rel.reltype == RT_FN:
            part = rel.target_part
            if hasattr(part, '_element'):
                return part, part._element
            return part, etree.fromstring(part.blob)
    root = etree.fromstring(
        f'<w:footnotes {NSDECL}>'
        '<w:footnote w:type="separator" w:id="-1"><w:p><w:pPr><w:bidi/><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr>'
        '<w:r><w:separator/></w:r></w:p></w:footnote>'
        '<w:footnote w:type="continuationSeparator" w:id="0"><w:p><w:pPr><w:bidi/><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr>'
        '<w:r><w:continuationSeparator/></w:r></w:p></w:footnote></w:footnotes>')
    part = Part(PackURI('/word/footnotes.xml'), CT_FN, b'', dp.package)
    dp.relate_to(part, RT_FN)
    return part, root


def body_fonts(d):
    for p in d.element.body.iter(q('p')):
        r = p.find(q('r'))
        if r is not None and len(''.join(t.text or '' for t in p.iter(q('t')))) > 200:
            rpr = r.find(q('rPr'))
            if rpr is not None and rpr.find(q('rFonts')) is not None:
                return copy.deepcopy(rpr.find(q('rFonts')))
    return None


class Notes:
    def __init__(self, d):
        self.d = d
        ensure_styles(d)
        self.part, self.root = footnotes_part(d)
        ids = [int(f.get(q('id'))) for f in self.root.findall(q('footnote'))]
        for fn in self.root.findall(q('footnote')):
            if fn.get(q('type')) in ('separator', 'continuationSeparator'):
                for p in fn.findall(q('p')):
                    ppr = p.find(q('pPr'))
                    if ppr is None:
                        ppr = etree.Element(q('pPr')); p.insert(0, ppr)
                    if ppr.find(q('bidi')) is None:
                        ppr.insert(0, etree.Element(q('bidi')))
        self.next = max([0] + ids) + 1
        self.fonts = body_fonts(d)

    def _run(self, text=None, ref=False, ref_id=None, note_ref=False):
        r = etree.Element(q('r'))
        rpr = etree.SubElement(r, q('rPr'))
        if self.fonts is not None:
            rpr.append(copy.deepcopy(self.fonts))
        if ref or note_ref:
            rs = etree.Element(q('rStyle')); rs.set(q('val'), 'FootnoteReference'); rpr.insert(0, rs)
            va = etree.SubElement(rpr, q('vertAlign')); va.set(q('val'), 'superscript')
        else:
            for tag, v in (('sz', '20'), ('szCs', '20')):
                e = etree.SubElement(rpr, q(tag)); e.set(q('val'), v)
        etree.SubElement(rpr, q('rtl'))
        if ref:
            fr = etree.SubElement(r, q('footnoteReference')); fr.set(q('id'), str(ref_id))
        elif note_ref:
            etree.SubElement(r, q('footnoteRef'))
        else:
            t = etree.SubElement(r, q('t')); t.text = text; t.set(XS, 'preserve')
        return r

    def new(self, text):
        n = self.next; self.next += 1
        fn = etree.SubElement(self.root, q('footnote')); fn.set(q('id'), str(n))
        p = etree.SubElement(fn, q('p'))
        ppr = etree.SubElement(p, q('pPr'))
        ps = etree.SubElement(ppr, q('pStyle')); ps.set(q('val'), 'FootnoteText')
        etree.SubElement(ppr, q('bidi'))
        p.append(self._run(note_ref=True))
        p.append(self._run(' ' + text.strip()))
        return n, self._run(ref=True, ref_id=n)

    def save(self):
        if not hasattr(self.part, '_element'):
            self.part._blob = etree.tostring(self.root, xml_declaration=True, encoding='UTF-8', standalone=True)


def split_at(p, pos):
    """Split runs so that a run boundary falls at character offset pos; return the run after which to insert
    (None means insert before the first run)."""
    acc = 0
    for r in p.findall(q('r')):
        ts = r.findall(q('t'))
        if not ts:
            continue
        s = ''.join(t.text or '' for t in ts)
        if acc + len(s) >= pos:
            k = pos - acc
            if k == len(s):
                return r
            if k == 0:
                return r.getprevious() if r.getprevious() is not None and r.getprevious().tag == q('r') else ('before', r)
            r2 = copy.deepcopy(r)
            for t in ts[1:]:
                r.remove(t)
            ts[0].text = s[:k]; ts[0].set(XS, 'preserve')
            t2s = r2.findall(q('t'))
            for t in t2s[1:]:
                r2.remove(t)
            t2s[0].text = s[k:]; t2s[0].set(XS, 'preserve')
            r.addnext(r2)
            return r
        acc += len(s)
    runs = [r for r in p.findall(q('r')) if r.find(q('t')) is not None]
    return runs[-1] if runs else None


def ptext(p):
    return ''.join(t.text or '' for r in p.findall(q('r')) for t in r.findall(q('t')))


def replace_text(p, old, new, occ):
    full = ptext(p)
    idx = [m.start() for m in re.finditer(re.escape(old), full)]
    if occ is None:
        if len(idx) != 1:
            raise ValueError(f'old occurs {len(idx)} times')
        s = idx[0]
    else:
        if occ >= len(idx):
            raise ValueError(f'occ {occ} out of {len(idx)}')
        s = idx[occ]
    e = s + len(old); pos = 0; first = True
    for r in p.findall(q('r')):
        ts = r.findall(q('t'))
        if not ts:
            continue
        t = ''.join(x.text or '' for x in ts)
        a, b = pos, pos + len(t); pos = b
        if b <= s or a >= e:
            continue
        for x in ts[1:]:
            r.remove(x)
        pre = t[:max(0, s - a)]; post = t[max(0, e - a):] if e < b else ''
        ts[0].text = pre + (new if first else '') + post; ts[0].set(XS, 'preserve')
        first = False
    return s + len(new)


def locate(d, P, T, eid, needle):
    if eid.startswith('P'):
        return P[int(eid[1:])]
    k, r, c = eid[1:].split('.')
    tbl = docx.table.Table(T[int(k) - 1], d)
    tc = tbl.rows[int(r)].cells[int(c)]._tc
    ps = tc.findall(q('p'))
    if needle:
        cands = [p for p in ps if needle in ptext(p)]
        if cands:
            return cands[0]
    return ps[-1]


def main():
    src, out, files = sys.argv[1], sys.argv[2], sys.argv[3:]
    d = docx.Document(src)
    body = d.element.body
    P = [e for e in body.iterchildren() if e.tag == q('p')]
    T = [e for e in body.iterchildren() if e.tag == q('tbl')]
    notes = Notes(d)
    ops = []
    for f in files:
        for o in json.load(open(f, encoding='utf-8')):
            o['_f'] = f.split('/')[-1]; ops.append(o)
    ok, bad, dels = 0, [], []
    lastins = {}
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    for o in ops:
        try:
            if o.get('op') == 'delete':
                if o['id'].startswith('T') and '.' not in o['id']:  # whole table, e.g. {"id": "T114", "op": "delete"}
                    dels.append(T[int(o['id'][1:]) - 1]); ok += 1; continue
                dels.append(P[int(o['id'][1:])]); ok += 1; continue
            if o.get('op') in ('insert_after', 'insert_before'):  # apply_edits.py-style new paragraph
                from apply_edits import clone_par
                anchor = P[int(o['id'][1:])]
                newp = clone_par(P[int(o['like'][1:])] if o.get('like') else anchor, o['text'])
                if o['op'] == 'insert_after':
                    last = lastins.get(id(anchor), anchor)
                    last.addnext(newp); lastins[id(anchor)] = newp
                else:
                    anchor.addprevious(newp)
                ok += 1; continue
            p = locate(d, P, T, o['id'], o.get('old') or o.get('anchor'))
            if 'old' in o:
                pos = replace_text(p, o['old'], o.get('new', ''), o.get('occ'))
            elif 'anchor' in o:
                full = ptext(p)
                idx = [m.start() for m in re.finditer(re.escape(o['anchor']), full)]
                occ = o.get('occ')
                if (occ is None and len(idx) != 1) or (occ is not None and occ >= len(idx)):
                    raise ValueError(f'anchor occurs {len(idx)} times')
                pos = idx[occ or 0] + len(o['anchor'])
            elif o.get('end'):
                pos = len(ptext(p).rstrip())
            else:
                raise ValueError('no position')
            if not o.get('note'):
                ok += 1; continue  # plain text edit, no footnote
            _, ref = notes.new(o['note'])
            at = split_at(p, pos)
            if at is None:
                ppr = p.find(q('pPr'))
                (ppr.addnext(ref) if ppr is not None else p.insert(0, ref))
            elif isinstance(at, tuple):
                at[1].addprevious(ref)
            else:
                at.addnext(ref)
            ok += 1
        except Exception as ex:
            bad.append((o['_f'], o.get('id'), str(ex), (o.get('old') or o.get('anchor') or '')[:50]))
    for el in dels:
        if el.getparent() is not None:
            el.getparent().remove(el)
    notes.save()
    d.save(out)
    print('applied', ok, 'skipped', len(bad), 'footnotes now', notes.next - 1)
    for b in bad:
        print('  SKIP', b)


if __name__ == '__main__':
    main()

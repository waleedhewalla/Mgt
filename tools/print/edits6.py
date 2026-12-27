"""Apply edits to a docx (six-book restructuring). IDs are those of dump.py / chexport.py on the SAME source file.

usage: python3 edits6.py <src.docx> <out.docx> <edits.json> [more.json ...]

All kinds of apply_edits.py, plus:
  {"id": "P65", "regex": "...", "repl": "..."}                   regex substitution (all matches) in a paragraph, run-aware
  {"id": "T30", "regex": "...", "repl": "...", "col": 0, "rows": "1-"}
        regex substitution in every cell paragraph of table 30 (optionally only column col, rows "a-b" / "a-" / "3")
  {"id": "T30.2.1", "old": "...", "new": "..."}                  substring replace in one cell (as apply_edits)
  {"id": "T30", "op": "delete_row", "row": 5, "check": "text in the row"}   delete row 5 of table 30 (removed at the end)
  {"fn": "345", "old": "...", "new": "..."}                       substring replace (exactly once) in footnote 345's text
  {"fn": "345", "text": "..."}                                    replace the whole text of footnote 345
  {"id": "P65", "op": "rewrite", "text": "..."}                  rebuild the paragraph with new text, same formatting;
        text may hold [^123] (existing note), [^+ new note text], **bold**. Refused if the paragraph holds a field (TC):
        use old/new (+ tc_old/tc_new) for such headings.
  insert_after / insert_before accept the same markup in "text".
        With "texts": [..] instead of "text", the "like" paragraph is copied whole (runs, line breaks, pPr) and its
        text nodes are refilled in order (e.g. a two-run chapter heading: label <br/> title).
  {"tc_old": "...", "tc_new": "..."}                              replace a substring that occurs in exactly one TC/TOC
                                                                  field instruction of the body (table-of-contents entry text)
Python regex syntax; repl may use \\1. Edits that cannot be applied are listed and skipped.
Order: footnote and TC edits, then table edits, then paragraph edits (paragraph IDs resolved before any change).
"""
import sys, json, re, copy
import docx
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph

W_T = qn('w:t')
XS = '{http://www.w3.org/XML/1998/namespace}space'
sys.path.insert(0, __import__('os').path.dirname(__file__))
from apply_edits import replace_once, clone_par  # noqa: E402
from chimport import Book, build_par  # noqa: E402


def tnodes(p):
    return [t for t in p.iter(W_T)]


def sub_span(nodes, s, e, new):
    pos, first = 0, True
    for t in nodes:
        tx = t.text or ''
        a, b = pos, pos + len(tx); pos = b
        if b <= s or a >= e:
            if not (a == b == s and first and s == e):
                continue
        pre = tx[:max(0, s - a)]
        post = tx[max(0, e - a):] if e < b else ''
        t.text = pre + (new if first else '') + post
        t.set(XS, 'preserve')
        first = False
        if e <= b:
            break


def regex_par(p, rx, repl):
    nodes = tnodes(p)
    full = ''.join(t.text or '' for t in nodes)
    ms = list(re.finditer(rx, full))
    for m in reversed(ms):
        sub_span(nodes, m.start(), m.end(), m.expand(repl))
    return len(ms)


def rows_ok(spec, i):
    if spec is None:
        return True
    spec = str(spec)
    if '-' in spec:
        a, b = spec.split('-')
        return (i >= int(a or 0)) and (b == '' or i <= int(b))
    return i == int(spec)


def main():
    src, out, files = sys.argv[1], sys.argv[2], sys.argv[3:]
    book = Book(src)
    d = book.d
    body = d.element.body
    before_refs = {r.get(qn('w:id')) for r in body.iter(qn('w:footnoteReference'))}
    P = [el for el in body.iterchildren() if el.tag.endswith('}p')]
    T = [el for el in body.iterchildren() if el.tag.endswith('}tbl')]
    FN = book.notes
    edits = []
    for f in files:
        for e in json.load(open(f, encoding='utf-8')):
            e['_f'] = f.split('/')[-1]; edits.append(e)
    order = lambda e: 0 if ('fn' in e or 'tc_old' in e) else (1 if str(e.get('id', '')).startswith('T') else 2)
    edits.sort(key=order)
    ok, bad, deleted, lastins = 0, [], [], {}
    instr = [x for x in body.iter(qn('w:instrText'))]
    for e in edits:
        try:
            if 'fn' in e:
                f = FN.get(str(e['fn']))
                if f is None: raise ValueError('footnote not found')
                ps = f.findall(qn('w:p'))
                if 'text' in e:
                    nodes = [t for p in ps for t in p.iter(W_T)]
                    if not nodes: raise ValueError('footnote has no text node')
                    full = ''.join(t.text or '' for t in nodes)
                    lead = len(full) - len(full.lstrip())
                    sub_span(nodes, lead, len(full), e['text'])
                else:
                    cands = [p for p in ps if e['old'] in ''.join(t.text or '' for t in p.iter(W_T))]
                    if len(cands) != 1: raise ValueError(f'old in {len(cands)} footnote paragraphs')
                    nodes = tnodes(cands[0]); full = ''.join(t.text or '' for t in nodes)
                    if full.count(e['old']) != 1: raise ValueError(f"old occurs {full.count(e['old'])} times")
                    s = full.find(e['old']); sub_span(nodes, s, s + len(e['old']), e.get('new', ''))
            elif 'tc_old' in e:
                hits = [x for x in instr if e['tc_old'] in (x.text or '')]
                if len(hits) != 1: raise ValueError(f'tc_old in {len(hits)} field instructions')
                hits[0].text = hits[0].text.replace(e['tc_old'], e['tc_new'])
            else:
                eid = e['id']; op = e.get('op', 'replace')
                if eid.startswith('T') and eid.count('.') == 0 and op == 'delete_row':
                    tr = T[int(eid[1:]) - 1].findall(qn('w:tr'))[int(e['row'])]
                    if e.get('check', '') not in ''.join(t.text or '' for t in tr.iter(W_T)):
                        raise ValueError('check text not in row')
                    deleted.append(tr); ok += 1; continue
                if eid.startswith('T') and eid.count('.') == 0:
                    tbl = T[int(eid[1:]) - 1]; n = 0
                    for ri, tr in enumerate(tbl.findall(qn('w:tr'))):
                        if not rows_ok(e.get('rows'), ri): continue
                        for ci, tc in enumerate(tr.findall(qn('w:tc'))):
                            if 'col' in e and ci != int(e['col']): continue
                            for p in tc.findall(qn('w:p')):
                                n += regex_par(p, e['regex'], e.get('repl', ''))
                    if n == 0: raise ValueError('regex matched nothing in table')
                    ok += 1; continue
                if eid.startswith('P'):
                    el = P[int(eid[1:])]
                elif eid.startswith('T'):
                    k, r, c = eid[1:].split('.')
                    tbl = T[int(k) - 1]; tc = None
                    for ri, tr in enumerate(tbl.findall(qn('w:tr'))):
                        if ri == int(r):
                            for ci, x in enumerate(tr.findall(qn('w:tc'))):
                                if ci == int(c): tc = x
                    if tc is None: raise ValueError('cell not found')
                    key = e.get('old', '') if 'regex' not in e else ''
                    cands = [p for p in tc.findall(qn('w:p')) if key in ''.join(t.text or '' for t in p.iter(W_T))]
                    if not cands: raise ValueError('old not in cell')
                    if 'regex' in e:
                        n = sum(regex_par(p, e['regex'], e.get('repl', '')) for p in cands)
                        if n == 0: raise ValueError('regex matched nothing in cell')
                        ok += 1; continue
                    el = cands[0]
                else:
                    raise ValueError('bad id')
                if 'regex' in e:
                    if regex_par(el, e['regex'], e.get('repl', '')) == 0: raise ValueError('regex matched nothing')
                elif op == 'replace':
                    why = replace_once(Paragraph(el, d), e['old'], e.get('new', ''))
                    if why:
                        nodes = tnodes(el); full = ''.join(t.text or '' for t in nodes)
                        if full.count(e['old']) != 1: raise ValueError(why)
                        s = full.find(e['old']); sub_span(nodes, s, s + len(e['old']), e.get('new', ''))
                elif op == 'delete':
                    deleted.append(el)
                elif op == 'rewrite':
                    if el.find('.//' + qn('w:instrText')) is not None or el.find('.//' + qn('w:fldSimple')) is not None:
                        raise ValueError('paragraph holds a field; use old/new')
                    warn = []
                    newp = build_par(book, el, e['text'], warn)
                    if warn: raise ValueError('; '.join(warn))
                    sp = el.find(qn('w:pPr') + '/' + qn('w:sectPr'))
                    if sp is not None:
                        ppr = newp.find(qn('w:pPr'))
                        if ppr is None:
                            from lxml import etree as _et
                            ppr = _et.Element(qn('w:pPr')); newp.insert(0, ppr)
                        ppr.append(copy.deepcopy(sp))
                    el.addprevious(newp); deleted.append(el)
                    P[int(eid[1:])] = newp
                elif op in ('insert_after', 'insert_before'):
                    tmpl = P[int(e['like'][1:])] if e.get('like') else el
                    if e.get('texts'):   # copy the template whole (runs, breaks) and refill its text nodes in order
                        newp = copy.deepcopy(tmpl)
                        ts = list(newp.iter(W_T))
                        if len(ts) != len(e['texts']):
                            raise ValueError(f"template has {len(ts)} text nodes, texts has {len(e['texts'])}")
                        for t, s in zip(ts, e['texts']):
                            t.text = s; t.set(XS, 'preserve')
                    elif '[^' in e['text'] or '**' in e['text']:
                        warn = []
                        newp = build_par(book, tmpl, e['text'], warn)
                        if warn: raise ValueError('; '.join(warn))
                    else:
                        newp = clone_par(tmpl, e['text'])
                    if op == 'insert_after':
                        last = lastins.get(id(el), el); last.addnext(newp); lastins[id(el)] = newp
                    else:
                        el.addprevious(newp)
            ok += 1
        except Exception as ex:
            bad.append((e['_f'], e.get('id') or ('fn' + str(e.get('fn'))) if 'tc_old' not in e else 'TC', str(ex),
                        (e.get('old') or e.get('text') or e.get('regex') or e.get('tc_old') or '')[:60]))
    for el in deleted:
        if el.getparent() is not None:
            el.getparent().remove(el)
    book.save(out)
    after_refs = {r.get(qn('w:id')) for r in body.iter(qn('w:footnoteReference'))}
    lost = sorted(before_refs - after_refs, key=lambda x: int(x))
    print('applied', ok, 'skipped', len(bad))
    if lost:
        print('  footnotes now without reference:', ', '.join(lost))
    for b in bad:
        print('  SKIP', b)


if __name__ == '__main__':
    main()

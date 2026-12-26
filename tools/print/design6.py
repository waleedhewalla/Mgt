"""Unified series design for the six-book edition.

usage: python3 design6.py <key> <in.docx> <out.docx> <cover.jpg>
keys: ta b1 b2 b3 b8 b9 (as in assemble6.py)

One house style for every book: A4 page, Amiri (embedded), green/gold palette,
the same cover, title page, copyright page with the six-book list, the same
part panels, chapter openers, section headings, boxes, tables, running head
and folio. Text is never changed except: the TOC title of التأسيس becomes
«المحتويات», and part panels split «الباب X: عنوان» into label and title.
"""
import sys, re, copy, colorsys
import docx
from docx.shared import Mm
from docx.oxml.ns import qn
from lxml import etree
sys.path.insert(0, __file__.rsplit('/', 1)[0] + '/design')
import fontembed

W = lambda t: qn('w:' + t)
FONT = 'Amiri'
KEEPFONTS = {'Segoe UI Symbol', 'Segoe UI Emoji', 'Cambria Math', 'Symbol', 'Wingdings', 'MS Mincho', 'Wingdings 2', 'Wingdings 3'}
G, GOLD, INK, GRAY, RED = '1F5C3A', '8A6D1E', '1A1A1A', '5A5A5A', '9A3B2E'
CREAM, TINT, LGOLD, PALE, LINE, BORDER = 'FAF8F2', 'E4EEE7', 'D8C39D', 'E6D7B8', 'C9A961', 'C9BFA8'
TW = 9638                      # text width (twips): A4 11906 - 2 x 1134
TW_EMU = TW * 635

BOOK = {
 'ta': dict(label='كتاب التأسيس المعرفي', title='التأسيس المعرفي', sub='القرآن الكريم وبناء العلوم',
            head='التأسيس المعرفي', verse=('وَلَا تَقْفُ مَا لَيْسَ لَكَ بِهِ عِلْمٌ', 'الإسراء: 36')),
 'b1': dict(label='الكتاب الأول', title='الأسس الوجودية والمعرفية والمنهجية للإدارة القرآنية', sub='من النص القرآني إلى النظرية الإدارية',
            head='الكتاب الأول: الأسس', verse=('إِنَّ هَٰذَا الْقُرْآنَ يَهْدِي لِلَّتِي هِيَ أَقْوَمُ', 'الإسراء: 9')),
 'b2': dict(label='الكتاب الثاني', title='التطبيقات المؤسسية التفصيلية', sub='من الحوكمة القرآنية إلى قياس الأثر المؤسسي',
            head='الكتاب الثاني: التطبيقات المؤسسية', verse=('إِنَّ اللَّهَ لَا يُغَيِّرُ مَا بِقَوْمٍ', 'الرعد: 11')),
 'b3': dict(label='الكتاب الثالث', title='التطبيقات القطاعية المتخصصة', sub='التعليم والصحة والصناعة والمالية والحوكمة العامة',
            head='الكتاب الثالث: التطبيقات القطاعية', verse=('وَلِكُلٍّ وِجْهَةٌ هُوَ مُوَلِّيهَا', 'البقرة: 148')),
 'b8': dict(label='الكتاب الرابع', title='النموذج الجامع للإدارة القرآنية', sub='من النص إلى المؤسسة القائمة',
            head='الكتاب الرابع: النموذج الجامع', verse=('وَقُلِ اعْمَلُوا فَسَيَرَى اللَّهُ', 'التوبة: 105')),
 'b9': dict(label='الكتاب الخامس', title='التطبيقات العملية المتكاملة للإدارة القرآنية', sub='دليل إداري شامل لوظائف المؤسسة',
            head='الكتاب الخامس: التطبيقات العملية', verse=('وَقُلِ اعْمَلُوا فَسَيَرَى اللَّهُ', 'التوبة: 105')),
}
SERIES = [('ta', 'كتاب التأسيس المعرفي: القرآن الكريم وبناء العلوم'),
          ('b1', 'الكتاب الأول: الأسس الوجودية والمعرفية والمنهجية للإدارة القرآنية'),
          ('b2', 'الكتاب الثاني: التطبيقات المؤسسية التفصيلية'),
          ('b3', 'الكتاب الثالث: التطبيقات القطاعية المتخصصة'),
          ('b8', 'الكتاب الرابع: النموذج الجامع للإدارة القرآنية'),
          ('b9', 'الكتاب الخامس: التطبيقات العملية المتكاملة للإدارة القرآنية')]
RIGHTS = ['جميع الحقوق محفوظة للمؤلف. لا يجوز نسخ أي جزء من هذا الكتاب أو نقله أو تخزينه', 'رقم الإيداع', 'طوبقت الآيات القرآنية']

# ---------- schema order helpers -------------------------------------------------
ORD = {
 'pPr': 'pStyle keepNext keepLines pageBreakBefore framePr widowControl numPr suppressLineNumbers pBdr shd tabs suppressAutoHyphens kinsoku wordWrap overflowPunct topLinePunct autoSpaceDE autoSpaceDN bidi adjustRightInd snapToGrid spacing ind contextualSpacing mirrorIndents suppressOverlap jc textDirection textAlignment textboxTightWrap outlineLvl divId cnfStyle rPr sectPr pPrChange',
 'rPr': 'rStyle rFonts b bCs i iCs caps smallCaps strike dstrike outline shadow emboss imprint noProof snapToGrid vanish webHidden color spacing w kern position sz szCs highlight u effect bdr shd fitText vertAlign rtl cs em lang eastAsianLayout specVanish oMath',
 'tblPr': 'tblStyle tblpPr tblOverlap bidiVisual tblStyleRowBandSize tblStyleColBandSize tblW jc tblCellSpacing tblInd tblBorders shd tblLayout tblCellMar tblLook',
 'tcPr': 'cnfStyle tcW gridSpan hMerge vMerge tcBorders shd noWrap tcMar textDirection tcFitText vAlign hideMark',
 'trPr': 'cnfStyle divId gridBefore gridAfter wBefore wAfter cantSplit trHeight tblHeader tblCellSpacing jc hidden',
 'sectPr': 'headerReference footerReference footnotePr endnotePr type pgSz pgMar paperSrc pgBorders lnNumType pgNumType cols formProt vAlign noEndnote titlePg textDirection bidi rtlGutter docGrid printerSettings',
}
ORD = {k: v.split() for k, v in ORD.items()}

def child(parent, tag, create=True):
    """Return parent's child w:tag, creating it in schema order."""
    e = parent.find(W(tag))
    if e is not None or not create:
        return e
    e = etree.Element(W(tag))
    if etree.QName(parent).localname not in ORD:      # w:tr / w:tc / w:p: properties come first
        parent.insert(0, e); return e
    order = ORD[etree.QName(parent).localname]
    me = order.index(tag)
    for i, c in enumerate(parent):
        ln = etree.QName(c).localname
        if ln in order and order.index(ln) > me:
            c.addprevious(e); return e
    parent.append(e); return e

def drop(parent, *tags):
    for t in tags:
        for e in parent.findall(W(t)):
            parent.remove(e)

def ppr(p):
    e = p.find(W('pPr'))
    if e is None:
        e = etree.Element(W('pPr')); p.insert(0, e)
    return e

def rpr(r):
    e = r.find(W('rPr'))
    if e is None:
        e = etree.Element(W('rPr')); r.insert(0, e)
    return e

def text(e):
    return ''.join(x.text or '' for x in e.iter(W('t')))

def runs(p):
    return [r for r in p.iter(W('r')) if r.find(W('t')) is not None or r.find(W('br')) is not None]

def sort_props(root):
    """Put the children of every property element into schema order (Word is strict about it)."""
    for tag, order in ORD.items():
        for e in root.iter(W(tag)):
            kids = list(e)
            def k(c):
                ln = etree.QName(c).localname if isinstance(c.tag, str) else ''
                return order.index(ln) if ln in order and etree.QName(c).namespace == W('x')[1:].split('}')[0] else len(order)
            srt = sorted(kids, key=k)
            if srt != kids:
                for c in kids: e.remove(c)
                for c in srt: e.append(c)

# ---------- colours ---------------------------------------------------------------
def rgb(h):
    return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))

def classify(h):
    r, g, b = rgb(h); hh, l, s = colorsys.rgb_to_hls(r, g, b)
    return hh * 360, l, s, max(r, g, b) - min(r, g, b)

def map_text(h):
    if not h or h.lower() == 'auto' or not re.fullmatch(r'[0-9A-Fa-f]{6}', h):
        return h
    h = h.upper()
    if h in ('FFFFFF', LGOLD, PALE):
        return h
    hue, l, s, chroma = classify(h)
    if chroma < 0.10:
        return INK if l < 0.30 else (GRAY if l < 0.80 else h)
    if l > 0.82:
        return h                       # pale text on dark ground: keep
    if hue < 18 or hue > 330:
        return RED
    if hue < 60:
        return GOLD
    return G

def map_fill(h):
    if not h or h.lower() == 'auto' or not re.fullmatch(r'[0-9A-Fa-f]{6}', h):
        return h
    h = h.upper()
    if h == 'FFFFFF':
        return h
    hue, l, s, chroma = classify(h)
    if l < 0.5:
        return GOLD if (chroma >= 0.10 and (hue < 60 or hue > 330)) else G
    if chroma < 0.06 or hue < 70 or hue > 260:
        return CREAM
    return TINT

def map_border(h):
    if not h or h.lower() == 'auto' or not re.fullmatch(r'[0-9A-Fa-f]{6}', h):
        return h
    return G if classify(h)[1] < 0.45 else BORDER

def recolor(root):
    for c in root.iter(W('color')):
        v = c.get(W('val'))
        if v: c.set(W('val'), map_text(v))
        for a in ('themeColor', 'themeShade', 'themeTint'):
            c.attrib.pop(W(a), None)
    for s in root.iter(W('shd')):
        f = s.get(W('fill'))
        if f: s.set(W('fill'), map_fill(f))
        for a in ('themeFill', 'themeFillShade', 'themeFillTint'):
            s.attrib.pop(W(a), None)
    for tag in ('top', 'bottom', 'left', 'right', 'insideH', 'insideV', 'start', 'end'):
        for b in root.iter(W(tag)):
            if b.getparent() is not None and etree.QName(b.getparent()).localname in ('pBdr', 'tcBorders', 'tblBorders'):
                v = b.get(W('color'))
                if v: b.set(W('color'), map_border(v))

def refont(root):
    for f in root.iter(W('rFonts')):
        cur = f.get(W('cs')) or f.get(W('ascii')) or f.get(W('hAnsi'))
        if cur in KEEPFONTS:
            continue
        for a in list(f.attrib):
            del f.attrib[a]
        for a in ('ascii', 'hAnsi', 'eastAsia', 'cs'):
            f.set(W(a), FONT)

# ---------- formatting primitives -----------------------------------------------
def fmt_run(r, size=None, color=None, bold=None, clear=False):
    rp = rpr(r)
    if clear:
        drop(rp, 'shd', 'highlight', 'u')
    if size is not None:
        child(rp, 'sz').set(W('val'), str(size)); child(rp, 'szCs').set(W('val'), str(size))
    if color is not None:
        c = child(rp, 'color'); c.attrib.clear(); c.set(W('val'), color)
    if bold is not None:
        for t in ('b', 'bCs'):
            e = child(rp, t)
            if bold: e.attrib.pop(W('val'), None)
            else: e.set(W('val'), '0')

def run_size(r):
    rp = r.find(W('rPr'))
    if rp is None: return None
    z = rp.find(W('szCs'))
    if z is None: z = rp.find(W('sz'))
    return int(z.get(W('val'))) if z is not None and z.get(W('val'), '').isdigit() else None

def is_bold(r):
    rp = r.find(W('rPr'))
    if rp is None: return False
    for t in ('b', 'bCs'):
        e = rp.find(W(t))
        if e is not None and e.get(W('val'), '1') not in ('0', 'false'):
            return True
    return False

def norm_sizes(p, target, lo=20, hi=32):
    for r in runs(p):
        s = run_size(r)
        if s is None or lo <= s <= hi:
            fmt_run(r, size=target)

def fmt_par(p, jc=None, before=None, after=None, line=None, pbb=None, keep=None, shd='keep', border='keep', ind='keep'):
    pp = ppr(p)
    if pbb is not None:
        if pbb: child(pp, 'pageBreakBefore').attrib.pop(W('val'), None)
        else: drop(pp, 'pageBreakBefore')
    if keep:
        child(pp, 'keepNext')
    if shd is None:
        drop(pp, 'shd')
    elif shd != 'keep':
        s = child(pp, 'shd'); s.attrib.clear(); s.set(W('val'), 'clear'); s.set(W('color'), 'auto'); s.set(W('fill'), shd)
    if border is None:
        drop(pp, 'pBdr')
    elif border != 'keep':
        drop(pp, 'pBdr'); b = child(pp, 'pBdr')
        for side, (sz, col, space) in border.items():
            e = etree.SubElement(b, W(side)); e.set(W('val'), 'single'); e.set(W('sz'), str(sz)); e.set(W('space'), str(space)); e.set(W('color'), col)
    if before is not None or after is not None or line is not None:
        sp = child(pp, 'spacing')
        for a in ('beforeAutospacing', 'afterAutospacing', 'beforeLines', 'afterLines'):
            sp.attrib.pop(W(a), None)
        if before is not None: sp.set(W('before'), str(before))
        if after is not None: sp.set(W('after'), str(after))
        if line is not None: sp.set(W('line'), str(line)); sp.set(W('lineRule'), 'auto')
    if ind is None:
        drop(pp, 'ind')
    elif ind != 'keep':
        drop(pp, 'ind'); e = child(pp, 'ind')
        for k, v in ind.items(): e.set(W(k), str(v))
    if jc is not None:
        child(pp, 'jc').set(W('val'), jc)
    child(pp, 'bidi')

def new_par(txt='', size=28, color=INK, bold=False, jc='center', before=0, after=120, line=276):
    p = etree.Element(W('p'))
    fmt_par(p, jc=jc, before=before, after=after, line=line)
    if txt:
        r = etree.SubElement(p, W('r')); rp = etree.SubElement(r, W('rPr'))
        f = etree.SubElement(rp, W('rFonts'))
        for a in ('ascii', 'hAnsi', 'eastAsia', 'cs'): f.set(W(a), FONT)
        fmt_run(r, size=size, color=color, bold=bold); child(rp, 'rtl')
        t = etree.SubElement(r, W('t')); t.text = txt; t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
    return p

# ---------- building blocks --------------------------------------------------------
def panel(label, title, sub=''):
    tbl = etree.Element(W('tbl'))
    tp = etree.SubElement(tbl, W('tblPr'))
    child(tp, 'bidiVisual'); w = child(tp, 'tblW'); w.set(W('type'), 'dxa'); w.set(W('w'), str(TW))
    child(tp, 'jc').set(W('val'), 'center')
    bd = child(tp, 'tblBorders')
    for s in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = etree.SubElement(bd, W(s)); e.set(W('val'), 'nil')
    lay = child(tp, 'tblLayout'); lay.set(W('type'), 'fixed')
    g = etree.SubElement(tbl, W('tblGrid')); etree.SubElement(g, W('gridCol')).set(W('w'), str(TW))
    tr = etree.SubElement(tbl, W('tr')); trp = etree.SubElement(tr, W('trPr'))
    h = child(trp, 'trHeight'); h.set(W('val'), '11200'); h.set(W('hRule'), 'exact')
    tc = etree.SubElement(tr, W('tc')); tcp = etree.SubElement(tc, W('tcPr'))
    cw = child(tcp, 'tcW'); cw.set(W('type'), 'dxa'); cw.set(W('w'), str(TW))
    s = child(tcp, 'shd'); s.set(W('val'), 'clear'); s.set(W('color'), 'auto'); s.set(W('fill'), G)
    m = child(tcp, 'tcMar')
    for side in ('top', 'left', 'bottom', 'right'):
        e = etree.SubElement(m, W(side)); e.set(W('w'), '500'); e.set(W('type'), 'dxa')
    child(tcp, 'vAlign').set(W('val'), 'center')
    tc.append(new_par('❖', 40, LGOLD, False, after=300))
    if label:
        tc.append(new_par(label, 60, LGOLD, True, after=200))
        tc.append(new_par('────────', 24, LGOLD, False, after=300))
    tc.append(new_par(title, 84 if len(title) < 26 else 64, 'FFFFFF', True, after=300, line=240))
    if sub:
        tc.append(new_par(sub, 30, PALE, False, after=0))
    return tbl

def style_panel(tbl):
    """Re-dress an existing dark single-cell panel to the house panel."""
    tc = tbl.find('.//' + W('tc'))
    s = child(child(tc, 'tcPr'), 'shd'); s.set(W('fill'), G)
    ps = [p for p in tc.findall(W('p')) if text(p).strip()]
    for p in ps:
        t = text(p).strip()
        for r in runs(p):
            if t == '❖': fmt_run(r, 40, LGOLD, False)
            elif set(t) <= set('─'): fmt_run(r, 24, LGOLD, False)
        fmt_par(p, jc='center')
    body = [p for p in ps if text(p).strip() not in ('❖',) and not set(text(p).strip()) <= set('─')]
    for i, p in enumerate(body):
        if i == 0 and text(p).strip().startswith('الباب'):
            for r in runs(p): fmt_run(r, 60, LGOLD, True)
        elif i <= 1:
            for r in runs(p): fmt_run(r, 84 if len(text(p)) < 26 else 64, 'FFFFFF', True)
        else:
            for r in runs(p): fmt_run(r, 30, PALE, False)

def cover_par(d, img):
    p = d.add_paragraph(); r = p.add_run(); r.add_picture(img, width=Mm(210), height=Mm(297))
    pe = p._p; inline = pe.find('.//' + qn('wp:inline'))
    WP = 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'
    a = etree.Element('{%s}anchor' % WP, nsmap={'wp': WP})
    for k, v in dict(distT='0', distB='0', distL='0', distR='0', simplePos='0', relativeHeight='0', behindDoc='1',
                     locked='1', layoutInCell='1', allowOverlap='1').items():
        a.set(k, v)
    sp = etree.SubElement(a, '{%s}simplePos' % WP); sp.set('x', '0'); sp.set('y', '0')
    for ax in ('H', 'V'):
        ph = etree.SubElement(a, '{%s}position%s' % (WP, ax)); ph.set('relativeFrom', 'page')
        etree.SubElement(ph, '{%s}posOffset' % WP).text = '0'
    a.append(inline.find(qn('wp:extent')))
    ee = etree.SubElement(a, '{%s}effectExtent' % WP)
    for k in 'ltrb': ee.set(k, '0')
    etree.SubElement(a, '{%s}wrapNone' % WP)
    a.append(inline.find(qn('wp:docPr')))
    gf = inline.find(qn('wp:cNvGraphicFramePr'))
    a.append(gf if gf is not None else etree.Element('{%s}cNvGraphicFramePr' % WP))
    a.append(inline.find(qn('a:graphic')))
    inline.addprevious(a); inline.getparent().remove(inline)
    fmt_par(pe, before=0, after=0, line=240)
    pe.getparent().remove(pe)
    return pe

def find_verse(body, start):
    for p in body.iter(W('p')):
        t = text(p)
        i = t.find(start)
        if i < 0: continue
        a = t.rfind('﴿', 0, i + 1); b = t.find('﴾', i)
        if a >= 0 and b > 0: return t[a:b + 1]
        b = t.find('﴾', i)
        seg = t[i:b] if b > 0 else t[i:]
        return '﴿' + seg.strip() + '﴾'
    raise SystemExit('verse not found: ' + start)

# ---------- main -------------------------------------------------------------------
def tc_info(p):
    ins = ''.join(x.text or '' for x in p.iter(W('instrText')))
    m = re.search(r'\bTC\s+"([^"]*)"(.*)', ins)
    if not m: return None
    l = re.search(r'\\l\s*(\d)', m.group(2))
    return m.group(1), int(l.group(1)) if l else 1

def main(key, src, out, img):
    B = BOOK[key]
    d = docx.Document(src); body = d.element.body
    sid = {s.style_id: s.name for s in d.styles}
    stylename = lambda p: sid.get((p.find(W('pPr') + '/' + W('pStyle')).get(W('val')) if p.find(W('pPr') + '/' + W('pStyle')) is not None else ''), '')
    verse = find_verse(body, B['verse'][0])
    rights = {}
    for p in body.iter(W('p')):
        t = text(p).strip()
        for k in RIGHTS:
            if t.startswith(k) and k not in rights: rights[k] = t

    # ---- 1. front matter -------------------------------------------------------
    kids = list(body)
    toc_i = next(i for i, e in enumerate(kids) if e.tag == W('p') and text(e).strip() in ('المحتويات', 'فهرس المحتويات'))
    for e in kids[:toc_i]:
        if e.find('.//' + W('sectPr')) is None: body.remove(e)
    toc_title = kids[toc_i]
    for t in toc_title.iter(W('t')):
        t.text = t.text.replace('فهرس المحتويات', 'المحتويات')
    front = [cover_par(d, img)]
    tp = [new_par('موسوعة الإدارة القرآنية', 40, GOLD, True, before=1300, after=60),
          new_par('تفسير موضوعي تطبيقي', 24, GRAY, False, after=360),
          new_par('❖', 28, LINE, False, after=360),
          new_par(B['label'], 36, GOLD, True, after=160),
          new_par(B['title'], 56 if len(B['title']) < 34 else 48, G, True, after=200, line=264),
          new_par(B['sub'], 30, GRAY, False, after=900),
          new_par(verse, 32, G, False, after=40, line=300),
          new_par('[' + B['verse'][1] + ']', 22, GRAY, False, after=1400),
          new_par('تأليف', 24, GRAY, False, after=40),
          new_par('م. وليد عبدالله حواله', 40, INK, True, after=0)]
    fmt_par(tp[0], pbb=True)
    front += tp
    box = dict(top=(6, LINE, 6), bottom=(6, LINE, 6), left=(6, LINE, 8), right=(6, LINE, 8))
    six = [new_par('الموسوعة في ستة كتب', 30, G, True, before=600, after=120)]
    fmt_par(six[0], pbb=True)
    for k, name in SERIES:
        six.append(new_par(('◆  ' if k == key else '') + name, 25, G if k == key else INK, k == key, after=40))
    for p in six:
        fmt_par(p, shd=CREAM, border=box)
    front += six
    cp = [new_par('موسوعة الإدارة القرآنية — ' + next(n for k, n in SERIES if k == key), 24, INK, True, before=2600, after=60),
          new_par('تأليف: م. وليد عبدالله حواله', 22, INK, False, after=60),
          new_par('الطبعة الأولى: 1448هـ / 2026م', 22, INK, False, after=300)]
    for k in RIGHTS:
        if k in rights: cp.append(new_par(rights[k], 20, GRAY, False, after=160))
    front += cp
    last = cp[-1]
    for e in reversed(front):
        body.insert(0, e)
    # front section break: copy the final section properties
    fsect = copy.deepcopy(body.find(W('sectPr')))
    drop(fsect, 'headerReference', 'footerReference', 'titlePg', 'pgNumType')
    child(fsect, 'type').set(W('val'), 'nextPage')
    ppr(last).append(fsect)
    fmt_par(toc_title, jc='center', before=0, after=360, pbb=False, shd=None, border=None)
    for r in runs(toc_title): fmt_run(r, 44, G, True, clear=True)

    # ---- 2. global colour and font passes -------------------------------------
    recolor(body); refont(body)

    # ---- 3. headings, openers, panels -----------------------------------------
    def level(p):
        st = stylename(p)
        tc = tc_info(p)
        if key == 'ta':
            return {'Heading 1': 'open', 'Heading 2': 'sec', 'Heading 3': 'sub'}.get(st)
        if key == 'b1':
            return {1: 'open', 2: 'sec'}.get(tc[1]) if tc else None
        if key in ('b2', 'b3'):
            return {1: 'open', 2: 'open', 3: 'sec'}.get(tc[1]) if tc else None
        if tc: return 'open'
        return {'Heading 2': 'sec', 'Heading 3': 'sub'}.get(st)

    kids = [e for e in body if e.tag == W('p') or e.tag == W('tbl')]
    roles = {}
    for e in kids:
        if e.tag == W('p') and e not in front and e is not toc_title:
            lv = level(e)
            if lv: roles[e] = lv

    def jc_of(p):
        j = p.find(W('pPr') + '/' + W('jc'))
        return j.get(W('val')) if j is not None else ''

    def light_fill(p):
        s = p.find(W('pPr') + '/' + W('shd'))
        f = s.get(W('fill')) if s is not None else None
        return f if f and f not in ('FFFFFF', 'auto') else None

    def max_size(p):
        z = [run_size(r) for r in runs(p)]
        z = [x for x in z if x]
        return max(z) if z else 28

    handled = set()
    opened = 0
    for idx, e in enumerate(kids):
        if roles.get(e) != 'open' or e in handled:
            continue
        t = text(e).strip()
        prev = e.getprevious()
        # ta part carriers: hidden heading + existing panel
        if key == 'ta' and t.startswith('الباب') and max_size(e) <= 4:
            nxt = e.getnext()
            if nxt is not None and nxt.tag == W('tbl'):
                style_panel(nxt)
            continue
        # b8/b9: remove the series/book kicker lines that open each section
        if key in ('b8', 'b9'):
            q = prev
            while q is not None and q.tag == W('p') and q.find('.//' + W('sectPr')) is None and \
                    q.find('.//' + W('drawing')) is None and q.find('.//' + W('fldChar')) is None and \
                    (not text(q).strip() or text(q).strip() == 'موسوعة الإدارة القرآنية' or text(q).strip().startswith(B['label'] + ':')):
                pq = q.getprevious(); body.remove(q); q = pq
            prev = q
        # block: anchor + following centred short paragraphs
        block = [e]; q = e.getnext()
        while q is not None and q.tag == W('p') and q not in roles and q.find('.//' + W('drawing')) is None \
                and len(text(q)) < 300 and (jc_of(q) == 'center' or not text(q).strip()) and q.find('.//' + W('sectPr')) is None:
            block.append(q); q = q.getnext()
        while len(block) > 1 and not text(block[-1]).strip():
            body.remove(block.pop())
        for q in block[1:]:
            if not text(q).strip(): body.remove(q); block.remove(q)
        sect_start = prev is not None and prev.find('.//' + W('sectPr')) is not None
        # parts in b2/b3: the anchor alone, followed by a chapter anchor -> panel page
        if key in ('b2', 'b3') and t.startswith('الباب') and len(block) == 1:
            label, _, title = t.partition(':')
            if not title: label, title = '', t
            fmt_par(e, before=0, after=0, line=240, pbb=True, shd=None, border=None, jc='center')
            for r in runs(e): fmt_run(r, 2, 'FFFFFF', False, clear=True)
            pn = panel(label.strip(), title.strip()); e.addnext(pn)
            nx = pn.getnext()
            if nx is not None and nx.tag == W('p'): roles.setdefault(nx, None); fmt_par(nx, pbb=True)
            continue
        # roles inside the block
        label = title = None; subs = []; verses = []
        brk = [b for b in e.iter(W('br')) if b.get(W('type')) not in ('page', 'column')]
        if key == 'ta' and brk:
            label = e          # label and title share one paragraph, split at the break
        elif len(block) > 1 and (re.match(r'^الفصل\s+\S+(\s+\S+)?$', t) or max_size(block[1]) > max_size(e)):
            label = e; title = block[1]; rest = block[2:]
        else:
            title = e; rest = block[1:]
        if key == 'ta' and brk:
            rest = block[1:]
        for q in rest:
            f = light_fill(q)
            if '﴿' in text(q) or (f and classify(f)[1] > 0.7): verses.append(q)
            else: subs.append(q)
        first = block[0]
        # part panel before «مقدمة الباب …» in b8/b9
        if key in ('b8', 'b9') and t.startswith('مقدمة الباب') and title is not None:
            carrier = new_par('', 2, 'FFFFFF', False, before=0, after=0, line=240)
            if not sect_start: fmt_par(carrier, pbb=True)
            first.addprevious(carrier)
            carrier.addnext(panel(t.replace('مقدمة ', '', 1), text(title).strip(), text(subs[0]).strip() if subs else ''))
            sect_start = False
        fmt_par(first, pbb=not sect_start, before=1200)
        if label is not None:
            fmt_par(label, jc='center', after=80, shd=None, border=None, keep=True, line=276)
            if key == 'ta' and brk:
                seen = False
                for r in runs(e):
                    if r.find(W('br')) is not None and r.find(W('t')) is None: seen = True; continue
                    if seen: fmt_run(r, 48, G, True, clear=True)
                    else: fmt_run(r, 32, GOLD, True, clear=True)
                    if r.find(W('br')) is not None: seen = True
                fmt_par(e, after=160)
            else:
                for r in runs(label): fmt_run(r, 32, GOLD, True, clear=True)
        if title is not None:
            fmt_par(title, jc='center', after=160, shd=None, border=None, keep=True, line=264)
            for r in runs(title): fmt_run(r, 48 if len(text(title)) < 60 else 40, G, True, clear=True)
            if label is None: fmt_par(title, before=1200)
        for q in subs:
            fmt_par(q, jc='center', after=80, shd=None, border=None, keep=True, line=276)
            for r in runs(q): fmt_run(r, 30, GRAY, False, clear=True)
        anchor_last = subs[-1] if subs else (title if title is not None else label)
        orn = new_par('❖', 26, LINE, False, before=60, after=240); anchor_last.addnext(orn)
        for i, q in enumerate(verses):
            fmt_par(q, jc='center', before=0, after=0 if i < len(verses) - 1 else 360, line=300, shd=CREAM,
                    border=dict(top=(6, LINE, 6), bottom=(6, LINE, 6)), ind={'left': 567, 'right': 567})
            for r in runs(q): fmt_run(r, 32, G, False, clear=True)
        handled.update(block); opened += 1

    # sections and sub-sections
    for e, lv in list(roles.items()):
        if lv == 'sec' and e.getparent() is not None:
            fmt_par(e, jc='right', before=360, after=160, line=264, keep=True, shd=None,
                    border=dict(bottom=(6, LINE, 4)), ind=None)
            for r in runs(e): fmt_run(r, 32, G, True, clear=True)
        elif lv == 'sub' and e.getparent() is not None:
            fmt_par(e, jc='right', before=240, after=100, line=264, keep=True, shd=None, border=None, ind=None)
            for r in runs(e): fmt_run(r, 28, GOLD, True, clear=True)

    # ---- 4. body paragraphs and boxes --------------------------------------------
    special = set(front) | set(roles) | handled | {toc_title}
    for e in list(body):
        if e.tag != W('p') or e in special: continue
        t = text(e).strip()
        if not t or e.find('.//' + W('drawing')) is not None:
            continue
        f = light_fill(e); jc = jc_of(e)
        if f:
            col = LINE if f == CREAM else '9DBFA9'
            fmt_par(e, border=dict(top=(4, col, 4), bottom=(4, col, 4), left=(4, col, 6), right=(4, col, 6)), after=40, line=240)
            norm_sizes(e, 25)
        elif jc == 'center' and t.startswith('﴿'):
            norm_sizes(e, 29, 22, 36)
            for r in runs(e): fmt_run(r, color=G)
            fmt_par(e, before=120, after=160, line=300)
        else:
            rs = runs(e)
            if len(t) > 300 and rs and all(is_bold(r) for r in rs):
                for r in rs: fmt_run(r, bold=False)
            short_head = len(t) < 110 and rs and all(is_bold(r) for r in rs) and jc != 'center'
            norm_sizes(e, 26)
            if short_head:
                for r in rs:
                    if (run_size(r) or 26) > 28: fmt_run(r, size=28)
                fmt_par(e, before=160, after=60, line=240, keep=True)
            else:
                pp = e.find(W('pPr'))
                has_num = pp is not None and pp.find(W('numPr')) is not None
                if jc in ('', 'both', 'right', 'left', 'start', 'distribute', 'lowKashida', 'mediumKashida') and len(t) > 90 and not has_num:
                    fmt_par(e, jc='both')
                fmt_par(e, before=0, after=110, line=240)
                ind = pp.find(W('ind')) if pp is not None else None
                if ind is not None: ind.attrib.pop(W('firstLine'), None); ind.attrib.pop(W('firstLineChars'), None)

    # ---- 5. tables, images ----------------------------------------------------------
    for tbl in body.iter(W('tbl')):
        cells = list(tbl.iter(W('tc')))
        tp_ = child(tbl, 'tblPr')
        grid = tbl.find(W('tblGrid'))
        tot = sum(int(g.get(W('w'), '0')) for g in grid.findall(W('gridCol'))) if grid is not None else 0
        if tot > TW:
            k = TW / tot
            for g in grid.findall(W('gridCol')): g.set(W('w'), str(int(int(g.get(W('w'))) * k)))
            for wnode in list(tbl.iter(W('tcW'))) + [tp_.find(W('tblW'))]:
                if wnode is not None and wnode.get(W('type')) == 'dxa':
                    wnode.set(W('w'), str(int(int(wnode.get(W('w'), '0')) * k)))
            tw = tp_.find(W('tblW'))
            if tw is not None and tw.get(W('type')) == 'dxa' and int(tw.get(W('w'), '0')) > TW: tw.set(W('w'), str(TW))
            ti = tp_.find(W('tblInd'))
            if ti is not None: tp_.remove(ti)
        h = tbl.find('.//' + W('trHeight'))
        is_panel = len(cells) == 1 and h is not None and int(h.get(W('val'), '0')) >= 8000
        if is_panel or tbl.getparent().tag == W('tc'):
            continue
        if len(cells) > 1:
            bd = child(tp_, 'tblBorders')
            for c in list(bd): bd.remove(c)
            for s in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
                x = etree.SubElement(bd, W(s)); x.set(W('val'), 'single'); x.set(W('sz'), '4'); x.set(W('space'), '0'); x.set(W('color'), BORDER)
            for tcp in tbl.iter(W('tcPr')):
                drop(tcp, 'tcBorders')
            cm = child(tp_, 'tblCellMar')
            for c in list(cm): cm.remove(c)
            for s, v in (('top', 50), ('left', 100), ('bottom', 50), ('right', 100)):
                x = etree.SubElement(cm, W(s)); x.set(W('w'), str(v)); x.set(W('type'), 'dxa')
            first = tbl.find(W('tr'))
            fills = [c.find(W('tcPr') + '/' + W('shd')) for c in first.findall(W('tc'))]
            if fills and all(f is not None and f.get(W('fill')) in (G, GOLD) for f in fills):
                child(child(first, 'trPr'), 'tblHeader')
                for r in first.iter(W('r')): fmt_run(r, color='FFFFFF')
        else:
            tcp = cells[0].find(W('tcPr'))
            s = tcp.find(W('shd')) if tcp is not None else None
            if s is not None and s.get(W('fill')) == G:
                pass
            else:
                bd = child(tp_, 'tblBorders')
                for c in list(bd): bd.remove(c)
                for side in ('top', 'left', 'bottom', 'right'):
                    x = etree.SubElement(bd, W(side)); x.set(W('val'), 'single'); x.set(W('sz'), '6'); x.set(W('space'), '0'); x.set(W('color'), LINE)
                if tcp is not None: drop(tcp, 'tcBorders')
        for p in tbl.iter(W('p')):
            for r in runs(p):
                s = run_size(r)
                if s is None or 18 <= s <= 30: fmt_run(r, size=22 if len(cells) > 1 else 24)
            sp = ppr(p).find(W('spacing'))
            if sp is not None and sp.get(W('lineRule')) in (None, 'auto') and sp.get(W('line')):
                sp.set(W('line'), '240')
    for ext in body.iter(qn('wp:extent')):
        cx, cy = int(ext.get('cx')), int(ext.get('cy'))
        if ext.getparent().tag == qn('wp:inline') and cx > TW_EMU:
            k = TW_EMU / cx; ext.set('cx', str(TW_EMU)); ext.set('cy', str(int(cy * k)))
            for x in ext.getparent().iter(qn('a:ext')):
                x.set('cx', str(TW_EMU)); x.set('cy', str(int(cy * k)))

    # ---- 6. table of contents ---------------------------------------------------------
    lv_of = {}
    for p in body.iter(W('p')):
        tc = tc_info(p)
        if tc: lv_of[re.sub(r'\s+', ' ', tc[0]).strip()] = tc[1]
        elif key == 'ta' and stylename(p) in ('Heading 1', 'Heading 2'):
            lv_of[re.sub(r'\s+', ' ', text(p)).strip()] = 1 if stylename(p) == 'Heading 1' else 2
    base = {'b1': 0, 'b2': 0, 'b3': 0}.get(key, 0)
    toc_ps = []
    depth, inside, cur = 0, False, []
    for x in body.iter(W('fldChar'), W('instrText')):
        if x.tag == W('instrText'):
            if not inside and re.search(r'\bTOC\b', x.text or '') and depth == 1:
                inside = True
            continue
        typ = x.get(W('fldCharType'))
        if typ == 'begin': depth += 1
        elif typ == 'end':
            depth -= 1
            if inside and depth == 0:
                break
        if inside:
            p = next(a for a in x.iterancestors(W('p')))
            toc_ps.append(p)
    if toc_ps:
        allp = list(body.iter(W('p')))
        i0, i1 = allp.index(toc_ps[0]), allp.index(toc_ps[-1])
        if x is not None and x.tag == W('fldChar') and x.get(W('fldCharType')) == 'end':
            i1 = allp.index(next(a for a in x.iterancestors(W('p'))))
        toc_ps = [p for p in allp[i0:i1 + 1] if p is not toc_title]
    for sdt in body.iter(W('sdt')):
        if sdt.find('.//' + W('docPartGallery')) is not None:
            toc_ps += [p for p in sdt.iter(W('p')) if p is not toc_title]
    styl = {}
    for n in (1, 2, 3):
        st = next((s for s in d.styles if s.name.lower() == f'toc {n}'), None)
        if st is None:
            from docx.enum.style import WD_STYLE_TYPE
            st = d.styles.add_style(f'toc {n}', WD_STYLE_TYPE.PARAGRAPH); st.hidden = False
        styl[n] = st
    for p in toc_ps:
        t = re.sub(r'\s+', ' ', re.sub(r'[\d٠-٩]+\s*$', '', text(p))).strip()
        if not t: continue
        rs = runs(p)
        n = lv_of.get(t)
        if n is None:
            n = 1 if rs and all(is_bold(r) for r in rs) else 2
        n = min(3, max(1, n - base))
        pp = ppr(p); keep_tabs = pp.find(W('tabs'))
        for c in list(pp):
            if etree.QName(c).localname not in ('pStyle', 'tabs', 'rPr'): pp.remove(c)
        ps = child(pp, 'pStyle'); ps.set(W('val'), styl[n].style_id)
        if keep_tabs is not None:
            for tb in keep_tabs:
                if int(tb.get(W('pos'), '0')) > TW - 200: tb.set(W('pos'), str(TW))
        child(pp, 'bidi')
        for r in rs:
            rp = r.find(W('rPr'))
            if rp is not None: drop(rp, 'sz', 'szCs', 'color', 'b', 'bCs', 'rFonts', 'shd', 'highlight')
    for n, (sz, col, b, before, indent) in {1: (26, G, True, 120, 0), 2: (25, INK, False, 20, 360), 3: (23, GRAY, False, 0, 720)}.items():
        st = styl[n]; st.font.name = FONT; st.font.bold = b
        el = st.element
        rp = el.get_or_add_rPr()
        f = rp.find(W('rFonts'))
        if f is None: f = etree.SubElement(rp, W('rFonts'))
        for a in ('ascii', 'hAnsi', 'eastAsia', 'cs'): f.set(W(a), FONT)
        for t_ in ('sz', 'szCs'): drop(rp, t_)
        child(rp, 'sz').set(W('val'), str(sz)); child(rp, 'szCs').set(W('val'), str(sz))
        if b: child(rp, 'bCs')
        c = child(rp, 'color'); c.attrib.clear(); c.set(W('val'), col)
        pp = el.get_or_add_pPr()
        fmt_par(pp.getparent(), before=before, after=20, line=240, jc='both')
        if indent: fmt_par(pp.getparent(), ind={'right': indent})

    # ---- 7. styles, footnotes ---------------------------------------------------------
    st_el = d.styles.element
    recolor(st_el); refont(st_el)
    dd = st_el.find(W('docDefaults'))
    rd = dd.find(W('rPrDefault'))
    if rd is None: rd = etree.SubElement(dd, W('rPrDefault'))
    rp = rd.find(W('rPr'))
    if rp is None: rp = etree.SubElement(rd, W('rPr'))
    f = rp.find(W('rFonts'))
    if f is None: f = child(rp, 'rFonts')
    f.attrib.clear()
    for a in ('ascii', 'hAnsi', 'eastAsia', 'cs'): f.set(W(a), FONT)
    child(rp, 'sz').set(W('val'), '26'); child(rp, 'szCs').set(W('val'), '26')
    for s in d.styles:
        if s.name.lower() in ('heading 1', 'heading 2', 'heading 3'):
            r_ = s.element.get_or_add_rPr(); c = child(r_, 'color'); c.attrib.clear(); c.set(W('val'), G)
        if s.name.lower() in ('footnote text',):
            r_ = s.element.get_or_add_rPr()
            child(r_, 'sz').set(W('val'), '22'); child(r_, 'szCs').set(W('val'), '22')
    for rel in d.part.rels.values():
        if rel.is_external: continue
        part = rel.target_part
        if not part.content_type.endswith(('footnotes+xml', 'endnotes+xml')): continue
        root = part._element if hasattr(part, '_element') else etree.fromstring(part.blob)
        recolor(root); refont(root)
        for fn in root:
            if fn.get(W('type')) in ('separator', 'continuationSeparator', 'continuationNotice'):
                continue
            for p in fn.iter(W('p')):
                for r in runs(p):
                    s = run_size(r)
                    if s is None or 16 <= s <= 28: fmt_run(r, size=21)
                fmt_par(p, before=0, after=30, line=240)
        sort_props(root)
        if not hasattr(part, '_element'): part._blob = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)

    # ---- 8. page setup, running heads, folio --------------------------------------
    for s in body.iter(W('sectPr')):
        drop(s, 'headerReference', 'footerReference', 'titlePg')
        pg = child(s, 'pgSz'); pg.attrib.clear(); pg.set(W('w'), '11906'); pg.set(W('h'), '16838')
        m = child(s, 'pgMar'); m.attrib.clear()
        for k, v in dict(top=1418, right=1134, bottom=1304, left=1134, header=680, footer=567, gutter=0).items(): m.set(W(k), str(v))
        drop(s, 'cols'); c = child(s, 'cols'); c.set(W('space'), '708')
    secs = d.sections
    hf_front = secs[0]
    hf_front.header.is_linked_to_previous = False; hf_front.footer.is_linked_to_previous = False
    secs[1].header.is_linked_to_previous = False; secs[1].footer.is_linked_to_previous = False
    hdr = secs[1].header._element; ftr = secs[1].footer._element
    for x in list(hdr): hdr.remove(x)
    for x in list(ftr): ftr.remove(x)
    hp = new_par('', jc='center', after=0, line=240)
    for i, (t, col) in enumerate([('موسوعة الإدارة القرآنية', GRAY), ('   ◆   ', LINE), (B['head'], GRAY)]):
        q = new_par(t, 19, col, False)
        hp.append(q.find(W('r')))
    fmt_par(hp, border=dict(bottom=(4, LINE, 4)))
    hdr.append(hp)
    fp = new_par('•  ', 22, LINE, False, after=0, line=240)
    def fld(code):
        out_ = []
        for typ in ('begin', None, 'separate', 'end'):
            r = etree.Element(W('r')); rp = etree.SubElement(r, W('rPr')); ff = etree.SubElement(rp, W('rFonts'))
            for a in ('ascii', 'hAnsi', 'eastAsia', 'cs'): ff.set(W(a), FONT)
            fmt_run(r, 24, G, True)
            if typ is None:
                it = etree.SubElement(r, W('instrText')); it.text = ' ' + code + ' '; it.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
            elif typ == 'separate':
                fc = etree.SubElement(r, W('fldChar')); fc.set(W('fldCharType'), typ)
                out_.append(r); r = etree.Element(W('r')); r.append(copy.deepcopy(rp)); etree.SubElement(r, W('t')).text = '1'
            else:
                fc = etree.SubElement(r, W('fldChar')); fc.set(W('fldCharType'), typ)
            out_.append(r)
        return out_
    for r in fld('PAGE'): fp.append(r)
    fp.append(new_par('  •', 22, LINE, False).find(W('r')))
    ftr.append(fp)
    for s in secs[2:]:
        s.header.is_linked_to_previous = True; s.footer.is_linked_to_previous = True

    # ---- 9. mark and save ---------------------------------------------------------------
    st = d.settings.element
    dv = st.find(W('docVars'))
    if dv is None:
        dv = etree.Element(W('docVars'))
        after = ('rsids', 'mathPr', 'attachedSchema', 'themeFontLang', 'clrSchemeMapping', 'doNotIncludeSubdocsInStats',
                 'doNotAutoCompressPictures', 'forceUpgrade', 'captions', 'readModeInkLockDown', 'smartTagType',
                 'schemaLibrary', 'shapeDefaults', 'doNotEmbedSmartTags', 'decimalSymbol', 'listSeparator')
        nxt = next((c for c in st if etree.QName(c).localname in after), None)
        if nxt is not None: nxt.addprevious(dv)
        else: st.append(dv)
    v = etree.SubElement(dv, W('docVar')); v.set(W('name'), 'design6'); v.set(W('val'), '1')
    for u in st.findall(W('updateFields')): st.remove(u)
    uf = etree.Element(W('updateFields')); uf.set(W('val'), 'true')      # Word refreshes the TOC page numbers on open
    nxt = next((c for c in st if etree.QName(c).localname in ('hdrShapeDefaults', 'footnotePr', 'endnotePr', 'compat', 'docVars', 'rsids')), None)
    if nxt is not None: nxt.addprevious(uf)
    else: st.append(uf)
    d.core_properties.title = next(n for k, n in SERIES if k == key)
    d.core_properties.subject = 'موسوعة الإدارة القرآنية — ستة كتب'
    sort_props(body); sort_props(d.styles.element)
    for rel in d.part.rels.values():
        if not rel.is_external and hasattr(rel.target_part, '_element'): sort_props(rel.target_part._element)
    d.save(out)
    fontembed.embed(out, {FONT: {'Regular': '/root/.fonts/Amiri-Regular.ttf', 'Bold': '/root/.fonts/Amiri-Bold.ttf'}})
    print(key, 'openers', opened, 'sections', sum(1 for v in roles.values() if v == 'sec'), 'toc', len(toc_ps))

if __name__ == '__main__':
    main(*sys.argv[1:5])

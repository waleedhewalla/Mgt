"""Assemble the six-book edition: apply every rw6/<book>/edits/*.json (+ rw6/<book>/front.json) to the source,
then rename the book in headers/footers/core properties (b8 -> الرابع, b9 -> الخامس), and write to book6/.

usage: python3 assemble6.py [book ...]     (default: all six)
"""
import sys, os, glob, json, re, subprocess, zipfile, shutil, tempfile

RW = '/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/rw6'
T = os.path.dirname(os.path.abspath(__file__))
OUT = '/home/user/Mgt/book6'
NAMES = {
    'ta': 'موسوعة_الإدارة_القرآنية_التأسيس_المعرفي.docx',
    'b1': 'موسوعة_الإدارة_القرآنية_الكتاب_الأول_الإطار_النظري.docx',
    'b2': 'موسوعة_الإدارة_القرآنية_الكتاب_الثاني_التطبيقات_المؤسسية.docx',
    'b3': 'موسوعة_الإدارة_القرآنية_الكتاب_الثالث_التطبيقات_القطاعية.docx',
    'b8': 'موسوعة_الإدارة_القرآنية_الكتاب_الرابع_النموذج_الجامع.docx',
    'b9': 'موسوعة_الإدارة_القرآنية_الكتاب_الخامس_التطبيقات_العملية.docx',
}
RENAME = {'b8': [('الكتاب الثامن', 'الكتاب الرابع')], 'b9': [('الكتاب التاسع', 'الكتاب الخامس')],
          'ta': [('سلسلة المعرفة الحضارية', 'موسوعة الإدارة القرآنية')]}
# images replaced by new drawings: book -> {media part name: new png}
IMAGES = {'b3': {'fig39.png': f'{T}/fig6_path_b3_38.png', 'fig43.png': f'{T}/fig6_path_b3_42.png'},
          'b2': {'fig19.png': f'{T}/fig6_b2_levels15.png'}}
# figures whose labels carried Latin codes, redrawn with the Arabic names (tools/print/design/codefigs.py)
for _b, _figs in {'b2': ['02', '04', '30', '36', '37', '44', '45', '48'],
                  'b3': ['05', '13', '25', '26', '27', '28', '29', '30', '32', '35', '36', '38', '41']}.items():
    for _n in _figs:
        IMAGES[_b][f'fig{_n}.png'] = f'{T}/fig6_{_b}_fig{_n}.png'


HARMONIZE = {'b9': [(r'(?<!\S)عهد الخلفاء(\s*،\s*ر\d)', r'عهد الخلفاء الراشدين\1'),
                    (r'(?<!\S)الراشدون(\s*،\s*ر\d)', r'عهد الخلفاء الراشدين\1'),
                    (r'(?<!\S)القصص(\s*،\s*ق\d)', r'قصص الأنبياء\1'),
                    (r'(?<!\S)الحضارة(\s*،\s*ح\d)', r'الحضارة الإسلامية\1')]}


COMMON = [(r'\.؛', '؛')]


def harmonize(path, rules):
    import docx
    from docx.oxml.ns import qn
    from lxml import etree
    from edits6 import regex_par
    d = docx.Document(path)
    part = next(r.target_part for r in d.part.rels.values() if r.reltype.endswith('/footnotes'))
    root = part._element if hasattr(part, '_element') else etree.fromstring(part.blob)
    n = 0
    for scope in (d.element.body, root):
        for p in scope.iter(qn('w:p')):
            for rx, rep in rules:
                n += regex_par(p, rx, rep)
    if not hasattr(part, '_element'):
        part._blob = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
    d.save(path)
    print('   labels harmonized:', n)


def rename(path, b):
    """Arabic names for the encyclopedia's own coded terms (names6.json); also cross-book fixes (harmony6.json).
    Body, tables, footnotes and TC field text; reference lists and URLs are skipped."""
    import json, re, docx
    from docx.oxml.ns import qn
    from lxml import etree
    from edits6 import regex_par
    rules, always = [], []
    for jf in ('names6.json', 'harmony6.json'):
        fp = os.path.join(T, jf)
        if os.path.exists(fp):
            for r in json.load(open(fp)):
                bk = r.get('books', 'all')
                if bk == 'all' or b in bk:
                    (always if r.get('refs') else rules).append((re.compile(r['pat']), r['to']))
    if not rules and not always:
        return
    d = docx.Document(path)
    part = next(r.target_part for r in d.part.rels.values() if r.reltype.endswith('/footnotes'))
    root = part._element if hasattr(part, '_element') else etree.fromstring(part.blob)
    W_T, W_I = qn('w:t'), qn('w:instrText')
    REFH = re.compile(r'^(المراجع|قائمة المراجع|المصادر والمراجع|ثبت المراجع|المراجع العربية|المراجع الأجنبية)\s*$')
    STOP = re.compile(r'^(فهرس|الملحق|ملحق|مسرد|معجم)')
    YEAR = re.compile(r'(?<!\d)(1[89]\d\d|20\d\d|١[٨٩][٠-٩][٠-٩]|٢٠[٠-٩][٠-٩])(?!\d)')
    n = 0; skip = False
    def heading(p):
        st = p.find(qn('w:pPr') + '/' + qn('w:pStyle'))
        return st is not None and st.get(qn('w:val')) in ('Heading1', '1', 'Heading 1')
    for p in d.element.body.iter(qn('w:p')):
        txt = ''.join(t.text or '' for t in p.iter(W_T))
        tt = txt.strip()
        if REFH.match(tt):
            skip = True
        elif skip and (heading(p) or STOP.match(tt)):
            skip = False
        for rx, rep in always:
            n += regex_par(p, rx, rep)
        cite = skip and bool(YEAR.search(txt))
        live = always if (cite or 'http' in txt) else rules + always
        if not (cite or 'http' in txt):
            for rx, rep in rules:
                n += regex_par(p, rx, rep)
        for ins in p.iter(W_I):
            if ins.text:
                new = ins.text
                for rx, rep in live:
                    new = rx.sub(rep, new)
                if new != ins.text:
                    ins.text = new; n += 1
    for p in root.iter(qn('w:p')):
        txt = ''.join(t.text or '' for t in p.iter(W_T))
        for rx, rep in always:
            n += regex_par(p, rx, rep)
        if 'http' in txt or re.search(r'\(\d{4}\)', txt) and re.search(r'[A-Za-z]{4,}', txt):
            continue    # Latin citations
        for rx, rep in rules:
            n += regex_par(p, rx, rep)
    if not hasattr(part, '_element'):
        part._blob = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
    d.save(path)
    print('   arabic names / harmony:', n)


# rows added to index tables: book -> [(first cell of the row to insert after, [cell texts])]
ROWS = {'b9': [('الكهف: 23–24', ['الكهف: 40–41', 'فَعَسَىٰ رَبِّي أَن يُؤْتِيَنِ خَيْرًا مِّن جَنَّتِكَ…', 'ف20']),
               ('القصص: 77', ['لقمان: 15', 'وَإِن جَاهَدَاكَ عَلَىٰ أَن تُشْرِكَ بِي مَا لَيْسَ لَكَ بِهِ عِلْمٌ فَلَا تُطِعْهُمَا…', 'ف4']),
               ('لقمان: 15', ['لقمان: 16', 'يَا بُنَيَّ إِنَّهَا إِن تَكُ مِثْقَالَ حَبَّةٍ مِّنْ خَرْدَلٍ…', 'خاتمة الكتاب'])],
        # ta: chapter 21 (rw6/zilal/ta/2900_newch.json) in the part-5 map, the part-5 table, the book summary and the index
        'ta': [('٢٠ — الإدارة حالة أولى', ['٢١ — موقع الموسوعة', 'ما الذي يميّز الموسوعة بين كتب الإدارة ونظرياتها؟',
                                          'الموازنة بخمسة اتجاهات وبأقرب النظريات الجارة، في نقطة البدء والمنهج وقابلية الفحص، واختبار النسبة (الاستغناء، Redundancy Test)',
                                          'أربع علامات تمايز تُحاسَب، وما لا تدّعيه الموسوعة']),
               ('تصميم تجربتين (ادعاءات مزروعة؛ مؤسستان متقاربتان)',
                ['تحديد موقع الموسوعة بين كتب الإدارة ونظرياتها بعلامات معلنة', 'حكم قارئ مستقل يطبّق اختبار النسبة على نتائجها ونتائج غيرها']),
               ('الخامس (ف٢٠)', ['الخامس (ف٢١)', 'موقع الموسوعة بين كتب الإدارة ونظرياتها: أربع علامات تمايز، وما لا تدّعيه',
                                 'تحديد موقع يُحاسَب بالفرضية الصفرية، لا نتيجة اختبار']),
               ((1, '٢٠'), ['', '٢١', 'موقع الموسوعة: ما الذي يميّزها بين كتب الإدارة ونظرياتها؟'])]}


def add_rows(path, rows):
    import copy, docx
    from docx.oxml.ns import qn
    d = docx.Document(path)
    W_T = qn('w:t'); n = 0
    for anchor, cells in rows:
        hit = None
        col, key = anchor if isinstance(anchor, tuple) else (0, anchor)   # anchor: text of cell 0, or (column, text)
        for tr in d.element.body.iter(qn('w:tr')):
            tcs = tr.findall(qn('w:tc'))
            if len(tcs) > col and ''.join(t.text or '' for t in tcs[col].iter(W_T)).strip() == key:
                hit = tr
        if hit is None:
            print('   ROW ANCHOR NOT FOUND', anchor); continue
        new = copy.deepcopy(hit)
        for tc, text in zip(new.findall(qn('w:tc')), cells):
            ps = tc.findall(qn('w:p'))
            for extra in ps[1:]: tc.remove(extra)
            ts = list(ps[0].iter(W_T))
            if not ts:          # empty cell in the copied row
                if text:
                    r = ps[0].makeelement(qn('w:r'), {}); t = r.makeelement(W_T, {}); t.text = text
                    r.append(t); ps[0].append(r)
                continue
            ts[0].text = text
            for t in ts[1:]: t.text = ''
        hit.addnext(new); n += 1
    d.save(path)
    print('   rows added:', n)


def sync_toc_cache(src, path):
    """Where a TC entry changed, rewrite the cached TOC line (before the first TC) to the new text."""
    import docx
    from docx.oxml.ns import qn
    from edits6 import regex_par
    def tcs(d):
        return [re.sub(r'^\s*TC\s+"(.*?)".*$', r'\1', x.text or '') for x in d.element.body.iter(qn('w:instrText'))
                if (x.text or '').strip().startswith('TC ')]
    a, d = tcs(docx.Document(src)), docx.Document(path)
    b = tcs(d)
    import difflib
    pairs = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == 'replace' and i2 - i1 == j2 - j1:
            pairs += list(zip(a[i1:i2], b[j1:j2]))
        elif tag != 'equal':
            print('   TOC entries', tag, ':', ' | '.join(x[:50] for x in (a[i1:i2] + b[j1:j2])))
    P = [p for p in d.element.body.iterchildren() if p.tag == qn('w:p')]
    first = next(i for i, p in enumerate(P) if any((x.text or '').strip().startswith('TC ') for x in p.iter(qn('w:instrText'))))
    n = 0
    for old, new in pairs:
        if old == new: continue
        for p in P[:first]:
            if regex_par(p, re.escape(old.split(': ', 1)[-1] if False else old), new.replace('\\', '\\\\')):
                n += 1; break
        else:
            print('   TOC line not found for:', old[:80])
    d.save(path)
    print('   TOC cache lines synced:', n)


def swap_images(path, mapping):
    import docx
    from docx.oxml.ns import qn
    from PIL import Image
    d = docx.Document(path)
    A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
    WP = '{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}'
    done = 0
    for blip in d.element.body.iter(A + 'blip'):
        part = d.part.related_parts[blip.get(qn('r:embed'))]
        name = str(part.partname).split('/')[-1]
        if name not in mapping:
            continue
        new = mapping[name]
        part._blob = open(new, 'rb').read()
        w, h = Image.open(new).size
        drawing = blip
        while drawing is not None and drawing.tag not in (WP + 'inline', WP + 'anchor'):
            drawing = drawing.getparent()
        ext = drawing.find(WP + 'extent')
        cx = int(ext.get('cx')); cy = int(cx * h / w)
        ext.set('cy', str(cy))
        for e in drawing.iter(A + 'ext'):
            if e.get('cx') == str(cx): e.set('cy', str(cy))
        done += 1
    d.save(path)
    print('   images replaced:', done)


def rezip(path, fn):
    tmp = path + '.tmp'
    with zipfile.ZipFile(path) as zi, zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as zo:
        for it in zi.infolist():
            data = zi.read(it.filename)
            if re.match(r'word/(header|footer)\d*\.xml$|docProps/(core|app)\.xml$', it.filename):
                data = fn(data.decode('utf-8')).encode('utf-8')
            zo.writestr(it, data)
    os.replace(tmp, path)


def main():
    books = sys.argv[1:] or list(NAMES)
    sp = json.load(open(f'{RW}/spans.json'))
    os.makedirs(OUT, exist_ok=True)
    for b in books:
        src = '/home/user/Mgt/book/' + sp[b]['file']
        files = sorted(glob.glob(f'{RW}/{b}/edits/*.json'))
        if os.path.exists(f'{RW}/{b}/front.json'):
            files.append(f'{RW}/{b}/front.json')
        out = f'{OUT}/{NAMES[b]}'
        tmp1, tmp2 = out + '.e.docx', out + '.p.docx'
        r = subprocess.run(['python3', f'{T}/edits6.py', src, tmp1] + files, capture_output=True, text=True)
        print(f'== {b}: {len(files)} edit files', r.stdout.strip(), r.stderr.strip()[-1500:])
        subprocess.run(['python3', f'{T}/prune_notes.py', tmp1, tmp2], check=True)
        subprocess.run(['python3', f'{T}/normalize_notes.py', tmp2, out], check=True)
        os.remove(tmp1); os.remove(tmp2)
        if b in RENAME:
            def fn(s, pairs=RENAME[b]):
                for a, c in pairs:
                    s = s.replace(a, c)
                return s
            rezip(out, fn)
        post = f'{RW}/post/{b}.json'
        if os.path.exists(post):   # edits whose IDs refer to the assembled file itself
            r = subprocess.run(['python3', f'{T}/edits6.py', out, out + '.q.docx', post], capture_output=True, text=True)
            print('   post:', r.stdout.strip(), r.stderr.strip()[-800:]); os.replace(out + '.q.docx', out)
        # language pass (Zilal style): edits keyed to the file as it stands here; snapshot kept for the editors
        zdir = f'{RW}/zilal/{b}'
        os.makedirs(f'{RW}/zilal/snap', exist_ok=True)
        shutil.copy(out, f'{RW}/zilal/snap/{b}.docx')
        zf = sorted(glob.glob(f'{zdir}/*.json'))
        if zf:
            r = subprocess.run(['python3', f'{T}/edits6.py', out, out + '.z.docx'] + zf, capture_output=True, text=True)
            print('   zilal:', r.stdout.strip()[-300:], r.stderr.strip()[-800:]); os.replace(out + '.z.docx', out)
        rename(out, b)
        harmonize(out, HARMONIZE.get(b, []) + COMMON)
        if b != 'ta':
            sync_toc_cache(src, out)
        if b in ROWS:
            add_rows(out, ROWS[b])
        if b in IMAGES:
            swap_images(out, IMAGES[b])
        # series design: cover, title and copyright pages, house style (design6.py)
        cover = f'{T}/design/covers/cover_{b}.jpg'
        if not os.path.exists(cover):
            subprocess.run(['node', f'{T}/design/covers.js', f'{T}/design/covers'], check=True)
        r = subprocess.run(['python3', f'{T}/design6.py', b, out, out + '.d.docx', cover], capture_output=True, text=True)
        print('   design:', r.stdout.strip(), r.stderr.strip()[-800:]); os.replace(out + '.d.docx', out)
        # footnotes in reading order, so LibreOffice prints each note under its own marker
        r = subprocess.run(['python3', f'{T}/fnorder.py', out], capture_output=True, text=True)
        print('  ', r.stdout.strip(), r.stderr.strip()[-800:])


if __name__ == '__main__':
    main()

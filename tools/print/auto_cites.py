"""Generate footnote ops (for footnotes.py) for the regular inline citation patterns of a book.

usage: python3 auto_cites.py <book.docx> <ops.json> <log.tsv>
Patterns:
  1. verse reference after a quotation ﴿…﴾ or anywhere in prose: «(السورة: ٢١)», «[السورة: 21–23]», «(السورة:٢١)»
     -> note «سورة السورة، الآية ٢١.» (digits kept as written)
  2. a paragraph that is only a verse reference, right after a verse paragraph (epigraph style)
     -> note on the verse paragraph, reference paragraph deleted
  3. takhrij in brackets: «(رواه …)», «(متفق عليه)», «(أخرجه …)» -> note; when the nearest «…» quotation
     before it is found in the named collections, the hadith numbers are added
     (standard numbering; Muslim by Abd al-Baqi)
  4. author-date «(Fiedler, 1967)» / «(Hersey & Blanchard, 1969)» -> note with the full entry from the
     book's reference list when found, else «Fiedler (1967).»
Everything else (Arabic book citations in prose, numbered note systems, undocumented claims) is left to review.
"""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import docx
from docx.oxml.ns import qn
from surahs import SURAHS
from arnorm import norm

HAD = os.environ.get('HADITH_DIR', '/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/res/hadith')
COLS = {'البخاري': 'bukhari', 'مسلم': 'muslim', 'أبو داود': 'abudawud', 'أبي داود': 'abudawud', 'الترمذي': 'tirmidhi',
        'النسائي': 'nasai', 'ابن ماجه': 'ibnmajah', 'مالك': 'malik'}
SUR = '|'.join(sorted((re.escape(s) for s in SURAHS), key=len, reverse=True))
NUM = r'[0-9٠-٩]+'
VREF = re.compile(r'\s?[\(\[]\s*(?:سورة\s+)?(' + SUR + r')\s*:\s*(' + NUM + r'(?:\s*[–\-]\s*' + NUM + r')?)\s*[\)\]]')
ONLY_REF = re.compile(r'^\s*[\(\[]?\s*(?:سورة\s+)?(' + SUR + r')\s*:\s*(' + NUM + r'(?:\s*[–\-]\s*' + NUM + r')?)\s*[\)\]]?\s*$')
TAKH = re.compile(r'\s?\(((?:رواه|أخرجه|متفق عليه)[^()]{0,80})\)')
AUTH = re.compile(r'\s?\(([A-Z][A-Za-z\'\-]+(?:,? (?:&|and) [A-Z][A-Za-z\'\-]+| et al\.)?),? (\d{4}[a-z]?)\)')
_H = {}


def hadiths(c):
    if c not in _H:
        _H[c] = [(norm(h['text']), dict(h, _c=c)) for h in json.load(open(f'{HAD}/ara-{c}.json'))['hadiths']]
    return _H[c]


from hnum import std_number


def hnum(h):
    return std_number(h['_c'], h)


def verse_note(s, a):
    if re.search(r'[–\-]', a):
        rng = re.sub(r'\s*[–-]\s*', '–', a)
        return f'سورة {s}، الآيات {rng}.'
    return f'سورة {s}، الآية {a}.'


def takhrij_note(inner, before):
    inner = inner.strip()
    names = [c for k, c in COLS.items() if k in inner]
    if inner.startswith('متفق عليه'):
        names = ['bukhari', 'muslim']
    names = list(dict.fromkeys(names))
    quotes = re.findall(r'«([^«»]{8,})»', before[-400:])
    if not names or not quotes or 'معلّق' in inner or 'معلق' in inner:
        return inner.rstrip('.') + '.', False
    qtxt = norm(quotes[-1])
    frag = max(re.split(r'\s?…\s?|\.\.\.', qtxt), key=len)
    if len(frag) < 12:
        return inner.rstrip('.') + '.', False
    found = []
    for c in names:
        hits = [h for t, h in hadiths(c) if frag in t]
        if hits:
            found.append((c, hits[0]))
    if len(found) != len(names):
        return inner.rstrip('.') + '.', False
    ar = {'bukhari': 'البخاري', 'muslim': 'مسلم', 'abudawud': 'أبو داود', 'tirmidhi': 'الترمذي', 'nasai': 'النسائي',
          'ibnmajah': 'ابن ماجه', 'malik': 'مالك في الموطأ'}
    if inner.startswith('متفق عليه'):
        rest = inner[len('متفق عليه'):].strip(' ،')
        return f'متفق عليه: رواه البخاري ({hnum(found[0][1])})، ومسلم ({hnum(found[1][1])})' + (f'، {rest}' if rest else '') + '.', True
    # keep every qualifier the author wrote; insert each number right after the first mention of its collection
    out = inner
    for c, h in found:
        key = next(k for k, v in COLS.items() if v == c and k in out)
        i = out.index(key) + len(key)
        out = out[:i] + f' ({hnum(h)})' + out[i:]
    return out.rstrip('.') + '.', True


def ref_list(paras):
    """paragraphs that look like bibliography entries (Latin author, year)"""
    out = []
    for t in paras:
        if re.search(r'[A-Z][A-Za-z\-]+,\s?[A-Z]', t) and re.search(r'\(?\d{4}\)?', t) and len(t) < 400:
            out.append(t)
    return out


def main():
    src, out, logp = sys.argv[1:4]
    d = docx.Document(src)
    body = d.element.body
    items = []  # (id, text, element-kind)
    pi = ti = 0
    for el in body.iterchildren():
        if el.tag == qn('w:p'):
            items.append((f'P{pi}', ''.join(t.text or '' for t in el.iter(qn('w:t'))))); pi += 1
        elif el.tag == qn('w:tbl'):
            ti += 1
            tbl = docx.table.Table(el, d)
            for r, row in enumerate(tbl.rows):
                seen_tc = set()
                for c, cell in enumerate(row.cells):
                    if id(cell._tc) in seen_tc:
                        continue
                    seen_tc.add(id(cell._tc))
                    items.append((f'T{ti}.{r}.{c}', ''.join(t.text or '' for t in cell._tc.iter(qn('w:t')))))
    refs = ref_list([t for i, t in items if i.startswith('P')])
    ops, log = [], []
    for k, (iid, t) in enumerate(items):
        if not t.strip():
            continue
        # 2. epigraph reference line
        m = ONLY_REF.match(t)
        if m and iid.startswith('P') and k > 0 and items[k - 1][1].strip().endswith('﴾') and items[k - 1][0].startswith('P'):
            ops.append({'id': items[k - 1][0], 'end': True, 'note': verse_note(m.group(1), m.group(2))})
            ops.append({'id': iid, 'op': 'delete'})
            log.append((iid, 'epigraph', t.strip(), '')); continue
        if ONLY_REF.match(t):
            continue  # a bare reference elsewhere (e.g. index tables): leave
        seen = {}
        for rx, kind in ((VREF, 'verse'), (TAKH, 'takhrij'), (AUTH, 'author')):
            for m in rx.finditer(t):
                old = m.group(0)
                occ = seen.get(old, 0); seen[old] = occ + 1
                if kind == 'verse':
                    note = verse_note(m.group(1), m.group(2)); found = ''
                elif kind == 'takhrij' and re.match(r'متفق عليه\s+(?!و)[^،]', m.group(1)):
                    continue  # «متفق عليه في …» is ordinary prose, not takhrij
                elif kind == 'takhrij':
                    note, ok = takhrij_note(m.group(1), t[:m.start()]); found = 'numbered' if ok else 'plain'
                else:
                    name, year = m.group(1), m.group(2)
                    if name in ('ISO', 'January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September',
                                'October', 'November', 'December'):
                        continue
                    first = re.split(r',| &| and| et al', name)[0]
                    full = next((r for r in refs if first in r and year in r), None)
                    note = re.sub(r'^[0-9٠-٩]+\.\s*', '', full.strip()) if full else f'{name} ({year}).'
                    found = 'full' if full else 'short'
                op = {'id': iid, 'old': old, 'new': '', 'note': note}
                if t.count(old) > 1:
                    op['occ'] = 0  # earlier identical ones are already removed when this op runs
                ops.append(op)
                log.append((iid, kind, old.strip(), found))
    # several identical `old`s in one paragraph: replacing occurrence k shifts later ones, so apply from last to first
    def key(o):
        return (o['id'], -(o.get('occ') or 0))
    ops.sort(key=lambda o: 0)
    json.dump(ops, open(out, 'w'), ensure_ascii=False, indent=1)
    with open(logp, 'w') as f:
        for r in log:
            f.write('\t'.join(r) + '\n')
    from collections import Counter
    print(os.path.basename(src), Counter((r[1], r[3]) for r in log))


if __name__ == '__main__':
    main()

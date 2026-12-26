"""Check edit files of the six-book restructuring.

usage: python3 check6.py <book> <start> [<start> ...]      (book: ta b1 b2 b3 b8 b9)
Applies rw6/<book>/edits/<start>.json for the given units to a temp copy of the source, then exports each unit's
region of the result and lists: skipped edits, footnotes left without reference, and every hit of the
FORBIDDEN (must be zero), CHECK (verify the meaning: new Book 4/5 only) and SENSITIVE (committee wording) patterns.
"""
import sys, os, json, re, subprocess, tempfile

RW = '/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/rw6'
T = os.path.dirname(os.path.abspath(__file__))
FORBID = [r'الكتابي?ن? (السادس|السابع|الثامن|التاسع|العاشر)(?! عشر)', r'الكتب من (الرابع|الخامس)',
          r'(سبعة|ثمانية|تسعة|عشرة) (كتب|مجلدات)', r'الكتب (السبعة|الثمانية|التسعة|العشرة)', r'المجلد العاشر',
          r'كتاب المقارنة', r'الإدارة النبوية في السيرة', r'الإدارة في عهد الخلفاء الراشدين', r'الإدارة في قصص الأنبياء',
          r'الإدارة في الحضارة الإسلامية', r'(?<![\w\.])ك[6-9](?![\d\w])', r'الكتاب الخاتم', r'كتاب خاتم',
          r'(السابع|السادس|الثامن|التاسع) من موسوعة']
CHECK = [r'الكتابي?ن? (الرابع|الخامس)(?! عشر)', r'(?<![\w\.])ك[45](?![\d\w])', r'(الرابع|الخامس) من موسوعة']
SENS = [r'تعارض بين النص', r'النص والتجربة', r'المشتق من القرآن', r'(اختبار|تكذيب|فشل|يفشل|يُختبر|تُختبر|يختبر) (النص|القرآن)',
        r'النص (يفشل|في الاختبار)', r'القرآن (يفشل|في الاختبار)', r'يصطدم النص']


def main():
    book, starts = sys.argv[1], [int(x) for x in sys.argv[2:]]
    sp = json.load(open(f'{RW}/spans.json'))[book]
    src = '/home/user/Mgt/book/' + sp['file']
    units = {a: b for a, b in sp['units']}
    files, edits = [], []
    for s in starts:
        f = f'{RW}/{book}/edits/{s:04d}.json'
        if os.path.exists(f):
            files.append(f); edits += json.load(open(f, encoding='utf-8'))
        else:
            print('no edit file for', s)
    tmp = tempfile.mkdtemp(prefix='chk6_')
    out = f'{tmp}/o.docx'
    r = subprocess.run(['python3', f'{T}/edits6.py', src, out] + files, capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip()[-2000:])
    if not os.path.exists(out):
        return
    def newidx(i):
        n = i
        for e in edits:
            if 'id' not in e or not str(e['id']).startswith('P'):
                continue
            a = int(e['id'][1:]); op = e.get('op')
            if op in ('insert_after', 'insert_before') and a < i: n += 1
            if op == 'insert_before' and a == i: pass
            if op == 'delete' and a < i: n -= 1
        return n
    for s in starts:
        a, b = newidx(s), newidx(units[s])
        md = f'{tmp}/u{s}.md'
        subprocess.run(['python3', f'{T}/chexport.py', out, str(a), str(b), md], capture_output=True)
        txt = open(md, encoding='utf-8').read()
        print(f'== unit {s} (now P{a}–P{b}): words {len(txt.split("=== NOTES ===")[0].split())}')
        for kind, pats in (('FORBIDDEN', FORBID), ('CHECK', CHECK), ('SENSITIVE', SENS)):
            for line in txt.split('\n'):
                for p in pats:
                    for m in re.finditer(p, line):
                        tag = line.split(' ')[0]
                        print(f'  {kind} {tag} …{line[max(0, m.start() - 60):m.end() + 40]}…')


if __name__ == '__main__':
    main()

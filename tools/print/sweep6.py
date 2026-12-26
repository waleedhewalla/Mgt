"""Whole-book sweep of the six-book edition: body, notes, TC fields, headers/footers, properties.
usage: python3 sweep6.py <docx> ..."""
import sys, re, zipfile, subprocess, tempfile, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check6 import FORBID, CHECK, SENS
T = os.path.dirname(os.path.abspath(__file__))
for f in sys.argv[1:]:
    print('=====', os.path.basename(f))
    md = tempfile.mktemp(suffix='.md')
    n = sum(1 for _ in __import__('docx').Document(f).element.body.iterchildren())
    subprocess.run(['python3', f'{T}/chexport.py', f, '0', str(n), md], capture_output=True)
    lines = open(md, encoding='utf-8').read().split('\n')
    z = zipfile.ZipFile(f)
    for name in z.namelist():
        if re.match(r'word/(header|footer)\d*\.xml$|docProps/core\.xml$', name):
            lines.append(f'@{name} ' + re.sub(r'<[^>]+>', '', z.read(name).decode()))
    for m in re.finditer(r'<w:instrText[^>]*>([^<]*TC[^<]*)</w:instrText>', z.read('word/document.xml').decode()):
        lines.append('@TC ' + m.group(1))
    cnt = {}
    for kind, pats in (('FORBIDDEN', FORBID), ('CHECK', CHECK), ('SENSITIVE', SENS)):
        for line in lines:
            for p in pats:
                for m in re.finditer(p, line):
                    cnt[kind] = cnt.get(kind, 0) + 1
                    if kind != 'CHECK' or '-v' in os.environ.get('SW', ''):
                        print(f'  {kind} {line.split(" ")[0]} …{line[max(0, m.start() - 70):m.end() + 40]}…')
    print('  counts', cnt)

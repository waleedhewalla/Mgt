"""Check language-pass (Zilal) edits.
usage: python3 zcheck.py <book> <edits.json> [...]
Applies the files to rw6/zilal/snap/<book>.docx (a temp copy) and reports: applied/skipped edits,
footnotes left without reference, forbidden/sensitive hits (sweep6) and Quran quotations that no longer match."""
import sys, os, subprocess, tempfile, csv, collections
T = os.path.dirname(os.path.abspath(__file__))
Z = '/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/rw6/zilal'
book, files = sys.argv[1], sys.argv[2:]
snap = f'{Z}/snap/{book}.docx'
tmp = tempfile.mkdtemp(prefix='zc_')
out = f'{tmp}/{book}.docx'
r = subprocess.run(['python3', f'{T}/edits6.py', snap, out] + files, capture_output=True, text=True)
print(r.stdout.strip()[-3000:]); print(r.stderr.strip()[-1500:])
if not os.path.exists(out): sys.exit(1)
s = subprocess.run(['python3', f'{T}/sweep6.py', out], capture_output=True, text=True).stdout
print('\n'.join(l for l in s.splitlines() if 'FORBID' in l or 'SENS' in l or 'counts' in l)[-2000:])
def verses(f, tsv):
    subprocess.run(['python3', f'{T}/check_verses.py', f, tsv], capture_output=True, text=True)
    return [row for row in csv.reader(open(tsv, encoding='utf8'), delimiter='\t') if len(row) > 3 and ('NOT_FOUND' in row[1] or 'PARTIAL' in row[1])] if os.path.exists(tsv) else []
base = verses(snap, f'{tmp}/base.tsv'); now = verses(out, f'{tmp}/now.tsv')
bs = collections.Counter(x[3] for x in base)
new = [x for x in now if bs[x[3]] == 0]
print('Quran quotations not matching the mushaf: before', len(base), 'after', len(now))
for x in new[:20]: print('   NEW', x[:4])

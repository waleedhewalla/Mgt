"""Assemble a rewritten book from chimport units: python3 assemble_rw.py <book_key> <out.docx>
Reads spans.json and rw/<key>/out/*.md (units without an output are left unchanged)."""
import json, os, subprocess, sys
RW = os.environ.get('RW', '/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/rw')
T = os.path.dirname(os.path.abspath(__file__))
k, out = sys.argv[1], sys.argv[2]
sp = json.load(open(f'{RW}/spans.json'))[k]
src = os.path.join(os.environ.get('SRC_DIR', '/home/user/Mgt/book'), sp['file'])
args, missing = [], []
for a, b in sp['units']:
    md = f'{RW}/{k}/out/{a:04d}.md'
    if os.path.exists(md):
        args += [str(a), str(b), md]
    else:
        missing.append(a)
print('units rewritten', len(args) // 3, 'missing', missing)
tmp1, tmp2 = out + '.1.docx', out + '.2.docx'
r = subprocess.run(['python3', f'{T}/chimport.py', src, tmp1] + args, capture_output=True, text=True)
print(r.stdout[-3000:], r.stderr[-2000:])
subprocess.run(['python3', f'{T}/prune_notes.py', tmp1, tmp2], check=True)
subprocess.run(['python3', f'{T}/normalize_notes.py', tmp2, out], check=True)
os.remove(tmp1); os.remove(tmp2)

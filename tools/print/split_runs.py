"""After apply_edits: split single-run numbered list entries ("N.  text") into a number run
(keeps the template's number formatting) and a body run (formatting copied from the body run
of the nearest two-run sibling entry). Only touches paragraphs between the given P ids.
usage: python3 split_runs.py <in.docx> <out.docx> <firstP> <lastP>   (IDs in the OUTPUT file)"""
import sys,copy,re,docx
from docx.oxml.ns import qn
d=docx.Document(sys.argv[1]); a,b=int(sys.argv[3][1:]),int(sys.argv[4][1:])
P=[p for p in d.element.body.iterchildren() if p.tag.endswith('}p')]
b=min(b,len(P)-1)
def runs(p): return p.findall(qn('w:r'))
def txt(r): return ''.join(t.text or '' for t in r.iter(qn('w:t')))
fixed=0
for i in range(a,b+1):
    rs=runs(P[i])
    if len(rs)!=1: continue
    m=re.match(r'^(\d+\.\s+)(.+)$',txt(rs[0]),re.S)
    if not m: continue
    sib=None
    for j in list(range(i-1,a-1,-1))+list(range(i+1,b+1)):
        s=runs(P[j])
        if len(s)==2 and re.match(r'^\d+\.\s+$',txt(s[0])): sib=s[1]; break
    if sib is None: continue
    body=copy.deepcopy(sib)
    for ch in list(body):
        if ch.tag!=qn('w:rPr'): body.remove(ch)
    t=body.makeelement(qn('w:t'),{}); t.text=m.group(2); t.set('{http://www.w3.org/XML/1998/namespace}space','preserve'); body.append(t)
    for t0 in rs[0].iter(qn('w:t')): t0.text=''
    next(rs[0].iter(qn('w:t'))).text=m.group(1)
    rs[0].addnext(body); fixed+=1
d.save(sys.argv[2]); print('split',fixed)

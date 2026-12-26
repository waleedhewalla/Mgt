"""Dump paragraph formatting signatures: python3 pdump.py book.docx [start] [n]"""
import sys, re, docx
from docx.oxml.ns import qn
W=lambda t: qn('w:'+t)
def sig(p, sid):
    pp=p.find(W('pPr')); st='-'; jc=''; shd=''; ind=''
    if pp is not None:
        s=pp.find(W('pStyle')); st=sid.get(s.get(W('val')),'?') if s is not None else '-'
        j=pp.find(W('jc')); jc=j.get(W('val')) if j is not None else ''
        h=pp.find(W('shd')); shd=h.get(W('fill')) if h is not None else ''
        b=pp.find(W('pBdr')); ind+='B' if b is not None else ''
        sp=pp.find(W('spacing'))
        if sp is not None: ind+=f"s{sp.get(W('before'),'')}/{sp.get(W('after'),'')}/{sp.get(W('line'),'')}"
        if pp.find(W('pageBreakBefore')) is not None: ind+='PBB'
    sz=set(); col=set(); bold=False
    for r in p.iter(W('r')):
        rp=r.find(W('rPr'))
        if rp is None: continue
        z=rp.find(W('szCs')); 
        if z is not None: sz.add(z.get(W('val')))
        c=rp.find(W('color'))
        if c is not None: col.add(c.get(W('val')))
        if rp.find(W('b')) is not None or rp.find(W('bCs')) is not None: bold=True
    tc=re.findall(r'TC .*?\\l\s*(\d)', ''.join(x.text or '' for x in p.iter(W('instrText'))))
    intbl=any(a.tag==W('tc') for a in p.iterancestors())
    t=''.join(x.text or '' for x in p.iter(W('t'))).strip()
    return f"{st[:10]:10} jc={jc[:6]:6} sz={','.join(sorted(sz))[:12]:12} col={','.join(sorted(col))[:14]:14} {'B' if bold else ' '} shd={shd:6} {ind} {'T' if intbl else ' '} tc={''.join(tc)} | {t[:60]}"
if __name__=='__main__':
    d=docx.Document(sys.argv[1]); sid={s.style_id:s.name for s in d.styles}
    P=list(d.element.body.iter(W('p'))); a=int(sys.argv[2]) if len(sys.argv)>2 else 0; n=int(sys.argv[3]) if len(sys.argv)>3 else 40
    pat=sys.argv[4] if len(sys.argv)>4 else None
    for i,p in enumerate(P):
        if pat:
            t=''.join(x.text or '' for x in p.iter(W('t'))).strip()
            if re.search(pat,t): 
                for j in range(max(0,i-a),min(len(P),i+n)): print(j, sig(P[j],sid))
                print('---'); 
            continue
        if a<=i<a+n: print(i, sig(p,sid))

import json,re,sys,difflib
S=sys.argv[1]; Q=json.load(open(f'{S}/qsimple/alf_simple.json'))
M='ۖۗۘۙۚۛۜ'
def sk(w): return re.sub('[^\u0621-\u064a]','',w.replace('ٱ','ا')).replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ى','ي').replace('ة','ه')
def sk2(w): return sk(w).replace('ا','').replace('ي','').replace('و','')
V={}
for k,v in Q.items():
  sw=v['simple'].split(); uw=[];marks=[]
  for t in v['uth'].split():
    if all(c in M+'\u06e9' for c in t):
      if uw: marks[-1]+=''.join(c for c in t if c in M)
      continue
    uw.append(t); marks.append(''.join(c for c in t if c in M))
  sm=[''] * len(sw)
  a=[sk2(w) for w in uw]; b=[sk2(w) for w in sw]
  for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
    if tag=='equal':
      for x in range(i2-i1): sm[j1+x]=marks[i1+x]
    elif tag=='replace':
      if marks[i2-1]: sm[j2-1]=marks[i2-1]
  V[k]=([sk(w) for w in sw],sm)
t=open(f'{S}/r3fmd/{sys.argv[2]}.md').read()
out={}
for q in set(re.findall('﴿([^﴾]+)﴾',t)):
  if any(c in q for c in M) or '۝' in q: continue
  qw=q.split(); core=[w.rstrip('…') for w in qw]; qs=[sk(w) for w in core]
  if len(qw)<3 or '' in qs: continue
  hits=[(k,i) for k,(sw,mk) in V.items() for i in range(len(sw)-len(qs)+1) if sw[i:i+len(qs)]==qs]
  if len(hits)!=1: continue
  k,i=hits[0]; mk=V[k][1]; new=[];add=0
  for j,w in enumerate(qw):
    new.append(w)
    if j<len(qw)-1 and mk[i+j]: new.append(mk[i+j]); add+=1
  if add: out[q]=' '.join(new); print(k,'|',' '.join(new)[:110])
json.dump(out,open(f'{S}/stopm/{sys.argv[2]}.json','w'),ensure_ascii=False,indent=0)
print(len(out))

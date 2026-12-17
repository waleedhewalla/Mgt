import sys,re,os,glob
RW=sys.argv[1]
for k in sys.argv[2:]:
    src={}
    for f in glob.glob(f'{RW}/{k}/src/*.md'):
        for l in open(f):
            m=re.match(r'@P(\d+)(?:\s+\[[^\]]*\])*\s*(.*)',l)
            if m: src[int(m.group(1))]=m.group(2)
    for f in sorted(glob.glob(f'{RW}/{k}/out/*.md')):
        caps=[]
        for l in open(f):
            t=None
            m=re.match(r'@keep P(\d+)',l)
            if m: t=src.get(int(m.group(1)),'')
            m2=re.match(r'@as P\d+\s+(.*)',l)
            if m2: t=m2.group(1)
            if l.startswith('@cap '): t=l[5:]
            if t:
                c=re.match(r'\s*جدول\s+([\dخ]+)\.(\d+)',t)
                if c: caps.append((c.group(1),int(c.group(2))))
        last={};bad=[]
        for c,n in caps:
            if c in last and n<last[c]: bad.append(f'{c}.{n}<{c}.{last[c]}')
            last[c]=max(n,last.get(c,0))
        if bad: print(k,os.path.basename(f),bad)

import docx,re,json,sys
from docx.oxml.ns import qn
sys.path.insert(0,'/home/user/Mgt/tools/print')
from arnorm import norm
src=sys.argv[1]
d=docx.Document(src)
RT='http://schemas.openxmlformats.org/officeDocument/2006/relationships/footnotes'
part=next(r.target_part for r in d.part.rels.values() if r.reltype==RT)
from lxml import etree
fx=etree.fromstring(part.blob)
fn={f.get(qn('w:id')):''.join(t.text or '' for t in f.iter(qn('w:t'))) for f in fx.findall(qn('w:footnote'))}
ORD=['الأول','الثاني','الثالث','الرابع','الخامس','السادس','السابع','الثامن','التاسع','العاشر','الحادي عشر','الثاني عشر','الثالث عشر','الرابع عشر','الخامس عشر','السادس عشر','السابع عشر','الثامن عشر','التاسع عشر','العشرون']
# walk body, assign chapter
chap=0; texts={}  # chapter -> text blob
pi=0; ids=[]
AD=str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789')
stop=False
for el in d.element.body.iterchildren():
    t=''.join(x.text or '' for x in el.iter(qn('w:t')))
    notes=' '.join(fn.get(r.get(qn('w:id')),'') for r in el.iter(qn('w:footnoteReference')))
    if el.tag==qn('w:p'):
        s=t.strip()
        m=re.fullmatch(r'الفصل (.+)',s)
        if m and m.group(1) in ORD: chap=ORD.index(m.group(1))+1
        if s.startswith('الملحق (أ)') or s.startswith('خاتمة الكتاب'): chap=0 if s.startswith('الملحق') else chap
        if 'أولًا: فهرس الآيات' in s: stop=True
        if not stop: pass
        ids.append(('P%d'%pi,el,s)); pi+=1
    if not stop and chap:
        texts[chap]=texts.get(chap,'')+' '+(t+' '+notes).translate(AD)
NT={c:norm(v) for c,v in texts.items()}
def chs(pred):
    return [c for c in sorted(texts) if pred(c)]
ops=[]; sec=None; miss=[]
started=False
for pid,el,s in ids:
    if 'أولًا: فهرس الآيات' in s: started=True
    if not started: continue
    if re.match(r'^(صحيح|سنن|موطأ|جامع)',s): sec=s
    if 'ص 0' not in s: continue
    c=[]
    m=re.search(r'\[([^\]:]+): ?([\d٠-٩]+)',s)
    if m and 'رقم' not in s:
        su=m.group(1).strip(); a=m.group(2).translate(AD)
        c=chs(lambda k: re.search(r'(?:سورة )?'+re.escape(su)+r'[،:]\s*(?:الآية|الآيتان|الآيات)?\s*'+a+r'(?!\d)',texts[k]) or re.search(r'\['+re.escape(su)+r': ?'+a+r'\]',texts[k]))
        if not c:
            q=re.search(r'﴿([^﴾]+)﴾',s)
            if q:
                w=norm(q.group(1)).split(); probe=' '.join(w[:4])
                c=chs(lambda k: probe in NT[k])
    else:
        m=re.search(r'رقم (\d+)',s.translate(AD))
        if m and sec:
            col={'البخاري':'البخاري','مسلم':'مسلم','داود':'داود','الترمذي':'الترمذي','ماجه':'ماجه','النسائي':'النسائي'}
            key=next((v for k,v in col.items() if k in sec),None)
            n=m.group(1)
            c=chs(lambda k: re.search(key+r'[^؛.]{0,160}?(?:رقم|\(|،|و)\s*'+n+r'(?!\d)',texts[k]))
            if not c:
                q=re.search(r'«([^»]+?)…?»',s)
                if q:
                    w=norm(q.group(1)).split(); probe=' '.join(w[:4]); c=chs(lambda k: probe in NT[k])
        else:
            nm=s.split(':')[0].strip()
            c=chs(lambda k: norm(nm) in NT[k])
    if c:
        rep=('الفصل %d'%c[0]) if len(c)==1 else 'الفصول '+'، '.join(str(x) for x in c)
        ops.append({'id':pid,'old':'ص 0','new':rep})
    else: miss.append((pid,s[:90]))
json.dump(ops,open('ops_idx.json','w'),ensure_ascii=False)
print('ops',len(ops),'missing',len(miss)); [print(' ',m) for m in miss]

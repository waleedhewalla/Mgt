"""Check property-element order and duplicates in a .docx (Word refuses some misorders)."""
import sys, zipfile, collections
from lxml import etree
sys.path.insert(0, __file__.rsplit('/', 2)[0])
from design6 import ORD
NS = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
for f in sys.argv[1:]:
    z = zipfile.ZipFile(f); bad = collections.Counter(); ex = {}
    for n in z.namelist():
        if not n.startswith('word/') or not n.endswith('.xml'): continue
        root = etree.fromstring(z.read(n))
        for tag, order in ORD.items():
            for e in root.iter(NS + tag):
                names = [etree.QName(c).localname for c in e if etree.QName(c).namespace == NS[1:-1]]
                known = [x for x in names if x in order]
                idx = [order.index(x) for x in known]
                rep = [x for x in set(known) if known.count(x) > 1 and x not in ('headerReference', 'footerReference')]
                if idx != sorted(idx) or rep:
                    bad[(n, tag)] += 1; ex.setdefault((n, tag), (names, rep))
    print(f.rsplit('/', 1)[-1], 'OK' if not bad else dict(bad))
    for k, v in list(ex.items())[:4]: print('   ', k, v)

"""Embed TrueType fonts into a .docx (ECMA-376 obfuscated .odttf parts).
usage: embed(path, {"Amiri": {"Regular": ttf, "Bold": ttf, ...}})"""
import zipfile, uuid, re, shutil, os
KIND = {"Regular": "embedRegular", "Bold": "embedBold", "Italic": "embedItalic", "BoldItalic": "embedBoldItalic"}
def _obfuscate(data, guid):
    h = guid.replace('-', '')            # 32 hex digits, no braces
    key = bytes(int(h[i:i+2], 16) for i in range(30, -2, -2))   # reversed byte order
    b = bytearray(data)
    for i in range(32):
        b[i] ^= key[i % 16]
    return bytes(b)
def embed(path, fonts):
    zin = zipfile.ZipFile(path); items = {n: zin.read(n) for n in zin.namelist()}; zin.close()
    ft = items['word/fontTable.xml'].decode('utf8')
    rels_name = 'word/_rels/fontTable.xml.rels'
    rels = items.get(rels_name, b'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"></Relationships>').decode('utf8')
    ct = items['[Content_Types].xml'].decode('utf8')
    if 'Extension="odttf"' not in ct:
        ct = ct.replace('<Default ', '<Default Extension="odttf" ContentType="application/vnd.openxmlformats-officedocument.obfuscatedFont"/><Default ', 1)
    n = len([k for k in items if k.startswith('word/fonts/')])
    for fam, styles in fonts.items():
        refs = ''
        for st, ttf in styles.items():
            n += 1; guid = str(uuid.uuid4()).upper(); rid = f'rIdFont{n}'
            items[f'word/fonts/font{n}.odttf'] = _obfuscate(open(ttf, 'rb').read(), guid)
            rels = rels.replace('</Relationships>', f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/font" Target="fonts/font{n}.odttf"/></Relationships>')
            refs += f'<w:{KIND[st]} r:id="{rid}" w:fontKey="{{{guid}}}"/>'
        ft = re.sub(r'<w:font w:name="%s">.*?</w:font>' % re.escape(fam), '', ft, flags=re.S)
        entry = f'<w:font w:name="{fam}"><w:charset w:val="00"/><w:family w:val="auto"/><w:pitch w:val="variable"/>{refs}</w:font>'
        ft = ft.replace('</w:fonts>', entry + '</w:fonts>')
    if 'xmlns:r=' not in ft[:600]:
        ft = ft.replace('<w:fonts ', '<w:fonts xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" ', 1)
    items['word/fontTable.xml'] = ft.encode('utf8'); items[rels_name] = rels.encode('utf8')
    items['[Content_Types].xml'] = ct.encode('utf8')
    st = items['word/settings.xml'].decode('utf8')
    if '<w:embedTrueTypeFonts' not in st:
        pre = ['writeProtection', 'view', 'zoom', 'removePersonalInformation', 'removeDateAndTime',
               'doNotDisplayPageBoundaries', 'displayBackgroundShape', 'printPostScriptOverText',
               'printFractionalCharacterWidth', 'printFormsData']
        pos = re.search(r'<w:settings[^>]*>', st).end()
        for t in pre:
            m = re.search(r'<w:%s\b[^>]*?(/>|>.*?</w:%s>)' % (t, t), st, re.S)
            if m: pos = max(pos, m.end())
        st = st[:pos] + '<w:embedTrueTypeFonts/>' + st[pos:]
        items['word/settings.xml'] = st.encode('utf8')
    tmp = path + '.tmp'
    with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as z:
        for k, v in items.items(): z.writestr(k, v)
    shutil.move(tmp, path)

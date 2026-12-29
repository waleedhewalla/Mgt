"""Check that each footnote printed in a PDF is the note its marker points to in the DOCX.
usage: python3 check_pdf_notes.py <book.docx> <book.pdf>
Reads the notes in marker order from the DOCX, then walks the PDF text (pdftotext -layout) page by
page. Note k must appear, on the page of note k-1 or a few pages later, as a line carrying the
number k and the start of the DOCX note's text. Latin-script notes print their number after the
text, and some layouts put the number alone on its own line, so both are handled.
Prints how many notes matched in order and the first mismatches; exits 1 on any mismatch."""
import sys, re, subprocess, zipfile, html

BIDI = '\u200e\u200f\u202a\u202b\u202c\u202d\u202e\u2066\u2067\u2068\u2069'


def norm(s):
    s = re.sub('[\u064b-\u0652\u0670\u0640]', '', s).replace('İ', 'I').replace('ı', 'i')
    return ''.join(c for c in s if c.isalpha())


def docx_notes(p):
    z = zipfile.ZipFile(p)
    d = z.read('word/document.xml').decode()
    f = z.read('word/footnotes.xml').decode()
    notes = {i: html.unescape(''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>', b)))
             for i, b in re.findall(r'<w:footnote [^>]*w:id="(-?\d+)"[^>]*>(.*?)</w:footnote>', f, re.S)}
    return [notes.get(i, '') for i in re.findall(r'<w:footnoteReference[^>]*w:id="(\d+)"', d)]


def main(dx, pdf):
    want = docx_notes(dx)
    txt = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True).stdout
    pages = []
    for page in txt.split('\f'):
        lines = [re.sub('^[\u064b-\u0652«]+ ?', '', l.translate({ord(c): None for c in BIDI}).strip()) for l in page.split('\n')]
        out = []
        for i, s in enumerate(lines):
            if s.isdigit():  # a number alone: its text is on a nearby line
                s = s + ' ' + ' '.join(x for x in lines[max(0, i - 2):i] + lines[i + 1:i + 3] if x)
            if s:
                out.append(s)
        pages.append(out)

    def hit(s, k):
        if str(k + 1) not in re.findall(r'(?<![\d(:/.\-])(\d{1,4})(?![\d:/\-])', s):
            return False
        latin = re.match(r'[\s.،؛]*[A-Za-zİ]', want[k]) or re.match(r'[.\s،؛]*[A-Za-zİ]', s)
        if not latin and not re.match(r'%d(\D|$)' % (k + 1), s):
            return False  # an Arabic note line starts with its number
        exp, full_e, full_b = norm(want[k])[:8], norm(want[k]), norm(s)
        return not exp or exp in full_b or (len(full_b) >= 8 and full_b[:8] in full_e)

    k, ok, bad, p = 0, 0, [], 0
    while k < len(want) and p < len(pages):
        found = next((q for q in range(max(0, p - 1), min(p + (60 if ok == 0 else 60), len(pages))) if any(hit(s, k) for s in pages[q])), None)
        if found is None:
            wrong = next((s for q in range(p, min(p + 60, len(pages))) for s in pages[q]
                          if re.match(r'%d\D' % (k + 1), s)), 'not found')
            bad.append((k + 1, wrong[:50], want[k][:50]))
            k += 1
            continue
        ok += 1; k += 1; p = max(p, found)
    bad += [(i + 1, 'not reached', want[i][:50]) for i in range(k, len(want))]
    print(f'notes in docx {len(want)}, matched in order {ok}, unmatched {len(want)-ok}')
    for b in bad[:8]:
        print('  MISMATCH', b)
    return len(bad)


if __name__ == '__main__':
    sys.exit(1 if main(sys.argv[1], sys.argv[2]) else 0)

set -e
S=${1:-/tmp/b5}; mkdir -p $S
cd /home/user/Mgt
python3 tools/b5/mkindex.py
python3 tools/b5/build_b5.py $S/a.docx
python3 tools/b5/fnmark.py $S/a.docx $S/fn.json
python3 tools/print/footnotes.py $S/a.docx $S/b.docx $S/fn.json
python3 tools/print/auto_cites.py $S/b.docx $S/ac.json $S/ac.tsv
python3 tools/print/footnotes.py $S/b.docx $S/c.docx $S/ac.json
python3 tools/print/normalize_notes.py $S/c.docx $S/d.docx
python3 tools/print/front_matter.py $S/d.docx $S/e.docx b5
python3 /mnt/skills/public/docx/scripts/office/validate.py $S/e.docx --original $S/a.docx | tail -3

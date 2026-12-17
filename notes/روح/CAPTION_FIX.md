# Caption-order fix (brief for fix agents)

Problem: in some rewritten units, tables were moved into «في ميزان المنهج» so a lower-numbered table caption (e.g. «جدول 7.1») now appears AFTER a higher-numbered one (7.4). Captions must appear in numeric order within each chapter/khatima, as in the original book.

For each file you are given (rw/<key>/out/<file>.md; the original export is rw/<key>/src/<file>.md):
1. Run: python3 /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/mdcap.py /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/rw <key>   — lists out-of-order captions per file.
2. For each out-of-order table: move the table (@T line), its caption line, and the sentences that present its content back into the body, at the point where it sat in the source relative to the other tables (look at src). Give it a one-sentence introduction in the chapter's voice. Leave in «في ميزان المنهج» the tallies/verdict text, now referring to the table by number («انظر الجدول 7.1»). Alternative when cleaner: move the later, higher-numbered tables into the ميزان section after it — whichever keeps the body readable. Never renumber captions, never change a number, verdict, table or caption text.
3. Keep every footnote id exactly once; no table placed twice or dropped.
4. Dry run: cd /home/user/Mgt/tools/print && python3 chimport.py <book.docx> <tmp.docx> <start> <end> <file.md> [more spans]  — spans end-exclusive; must give no WARN and no "footnotes lost their reference". Use a private temp folder under the scratchpad.
5. Re-run mdcap.py: your files must no longer appear.
Edit the out/*.md files in place. Report briefly: files fixed, any judgement calls.

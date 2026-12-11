# Book Eight (النموذج الجامع للإدارة القرآنية: من النص إلى المؤسسة القائمة): review AND fix, one pass

Source (do NOT modify): /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b8/new.docx
ID dump of the same file: b8/dump.txt (P<i> body paragraphs, T<k>.<r>.<c> cells, from /home/user/Mgt/tools/print/dump.py).
Text with footnote refs [^n] + footnotes: b8/new.txt; your part: b8/part<X>.txt. Verse check output: b8/verses.tsv.
Tools: /home/user/Mgt/tools/print/{qfind.py,check_verses.py,hsearch.py,tafsir.py,openiti.py,taqrib.txt} (read docstrings).
Previous reviews (same author, same method, for patterns of error): /home/user/Mgt/notes/مراجعة-المسودة-الثانية-للكتاب-الخامس.md and /home/user/Mgt/notes/مراجعة-المسودة-الثالثة-للكتاب-السادس.md

## What the publisher asked (applies here)
1. Much information is undocumented: every factual/interpretive claim needs a reference. This draft has 335 footnotes for
   34k words. It is the series' closing synthesis: a unified model and register built from Books 1–7, applied to contemporary
   institutions (modern waqf, market regulation, Islamic banks and Shari'a boards, scientific institutions, institutional zakat,
   health professions, family firms, listed-company governance, ombudsman/mazalim, supreme audit institutions, secular settings).
   Add footnotes for: facts about contemporary institutions, laws and standards (AAOIFI, IFSB, Basel, OECD Principles of Corporate
   Governance, INTOSAI ISSAI/Lima & Mexico declarations, Ombudsman (IOI), WHO, national laws — cite exactly only what you can
   confirm; otherwise soften), case facts (company failures, scandals, institutions named), statistics, classical quotations
   (openiti.py), hadith (hsearch.py), and every claim about what Books 1–7 say (check the revised book files below), modern management works and concepts (author, title, publisher, year — only what you can confirm; otherwise soften
   or remove the claim), and cross-references to earlier books of the series.
2. Documentation must be in footnotes, not the body. Bracketed verse refs «[يوسف: 50]» are converted later by script — ignore
   them. Everything else (hadith numbers, «(ابن كثير)», author-year) you move into footnotes.

## House rules
- Quran wording must be exact (check every quotation flagged NOT_FOUND/SHORT in verses.tsv for your paragraphs; fix wording).
- Source ranks (as in Books 4–5): Abu Mikhnaf, Sayf ibn Umar, al-Waqidi, and anecdotal adab works (العقد الفريد، الأغاني، المستطرف…)
  are not a basis for a principle; when used, name them and their reliability in the footnote. Famous anecdotes ("قصة …") must be
  traced to a source or flagged as unverified/softened («يُروى»).
- Companions (الإمساك عما شجر بينهم) as in Book Five: no ranking of Companions, no judging intentions (Muawiya, Ali, al-Hasan...).
- Revised book files to check claims against: Book Seven /home/user/Mgt/book/موسوعة_الإدارة_القرآنية_الكتاب_السابع_بعد_المراجعة.docx
  (register now 180 counted; principles 5.5 and 5.8 out of count). Do NOT recompute the unified register yourself — a central
  agent will — but flag any number you see that depends on Books 5–7 registers.
- Comparisons with earlier books of the series: Book Five's register was revised (now 205 counted principles, 24 «خارج الحساب»;
  revised file /home/user/Mgt/book/موسوعة_الإدارة_القرآنية_الكتاب_الخامس_المسودة_الثانية_بعد_المراجعة.docx) and Book Six was
  revised (/home/user/Mgt/book/موسوعة_الإدارة_القرآنية_الكتاب_السادس_بعد_المراجعة.docx). Do NOT recompute register
  comparisons/tallies yourself (a central agent will); but fix any quotation of those books' text/titles that is wrong.
- No em dashes (—) in text: replace with comma, colon, or parentheses as the sentence needs; in empty table cells use «لا شيء».
- Cover/drafts: «مسودة أولى موثقة» and other production wording must not remain (the appendix «وثائق للمراجعة قبل الطبع» is handled by part D) (cover becomes «الطبعة الأولى، 1448هـ / 2026م»,
  handled by part A).
- Do NOT touch the principle register's counts/tallies unless a principle is removed; if you remove/downgrade a principle, list it
  in your report (ID + reason) so the tallies can be recomputed centrally.

## Output (write to b8/ops_<X>_notes.json and b8/ops_<X>_text.json; if file writing is refused, put each array in your final
report in ```json blocks with the filename on the line above)
- ops_<X>_notes.json — fixes to EXISTING footnotes (tools/print/fix_notes_id.py format):
  [{"id": "P241", "match": "<unique substring of that paragraph's note>", "new": "<full new note text>"}]
- ops_<X>_text.json — tools/print/footnotes.py format: plain edit {"id","old","new"}; new note {"id","old","new","note"} or
  {"id","anchor","note"}; delete {"id","op":"delete"}. Never insert paragraphs. `old`/`anchor` must occur exactly once in that
  paragraph/cell (or give "occ"); ops on one paragraph must not overlap.
- Footnote style: «سورة آل عمران، الآية 137.» / «أخرجه البخاري، كتاب …، باب …، رقم N.» / «الطبري، تاريخ الرسل والملوك،
  حوادث سنة 75هـ.» / «الماوردي، الأحكام السلطانية، الباب …» / modern: «Kotter, J. P. (1996). Leading Change. Harvard Business School Press.»
- Dry run before finishing: copy new.docx to your temp path; fix_notes_id.py src out notes.json; footnotes.py out out2 text.json;
  nothing may be skipped.
Final report (short): counts; the most serious problems found (with evidence); principles removed/downgraded; what you could not
fix and why.

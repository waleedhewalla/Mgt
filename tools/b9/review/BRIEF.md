# Book Nine (التطبيقات العملية المتكاملة للإدارة القرآنية: دليل إداري شامل لوظائف المؤسسة): review AND fix, one pass

NOTE: the author's file was labelled Book Ten; the author decided it is Book NINE. All «الكتاب العاشر» were already changed to
«الكتاب التاسع» (body, headers, notes) and the intro paragraph about the unwritten comparison book (formerly «رقم التاسع») was
reworded. If you see any remaining reference implying ten books or this being the tenth, fix it.

Source (do NOT modify): /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b9/new.docx
ID dump of the same file: b9/dump.txt (P<i> body paragraphs, T<k>.<r>.<c> cells, from /home/user/Mgt/tools/print/dump.py).
Text with footnote refs [^n] + footnotes: b9/new.txt; your part: b9/part<X>.txt. Verse check output: b9/verses.tsv.
Tools: /home/user/Mgt/tools/print/{qfind.py,check_verses.py,hsearch.py,tafsir.py,openiti.py,taqrib.txt} (read docstrings).
Previous reviews (same author, same method, for patterns of error): /home/user/Mgt/notes/مراجعة-المسودة-الثانية-للكتاب-الخامس.md and /home/user/Mgt/notes/مراجعة-المسودة-الثالثة-للكتاب-السادس.md

## What the publisher asked (applies here)
1. Much information is undocumented: every factual/interpretive claim needs a reference. This draft has 265 footnotes for
   20k words and 188 tables. It is a practical manual: for each organizational function (vision/mission, values charter,
   governance, decision & shura, strategy & budget, risk & compliance, hiring, pay & incentives, development & succession,
   operations & quality, procurement, marketing & customer protection, finance, internal control & audit, zakat/waqf/impact,
   change & AI, crises, integration) it gives principles from the series, a companion (fictional) organization, templates,
   indicators. Add footnotes for: management standards and frameworks (ISO 9001/31000/37001/37301, COSO, IIA Standards, IFRS,
   AAOIFI, OECD, GRI…; cite exactly only what you can confirm), modern management works, laws, statistics, hadith (hsearch.py),
   classical quotations (openiti.py), and every principle code or claim from Books 1–8 (check against the revised book files
   below; principle codes quoted from Books 5–7 must match their revised registers, and principles marked «خارج الحساب» there
   must not be presented as established; say so), modern management works and concepts (author, title, publisher, year — only what you can confirm; otherwise soften
   or remove the claim), and cross-references to earlier books of the series.
2. Documentation must be in footnotes, not the body. Bracketed verse refs «[يوسف: 50]» are converted later by script — ignore
   them. Everything else (hadith numbers, «(ابن كثير)», author-year) you move into footnotes.

## House rules
- Quran wording must be exact (check every quotation flagged NOT_FOUND/SHORT in verses.tsv for your paragraphs; fix wording).
- Source ranks (as in Books 4–5): Abu Mikhnaf, Sayf ibn Umar, al-Waqidi, and anecdotal adab works (العقد الفريد، الأغاني، المستطرف…)
  are not a basis for a principle; when used, name them and their reliability in the footnote. Famous anecdotes ("قصة …") must be
  traced to a source or flagged as unverified/softened («يُروى»).
- Companions (الإمساك عما شجر بينهم) as in Book Five: no ranking of Companions, no judging intentions (Muawiya, Ali, al-Hasan...).
- Revised book files to check claims against: Book Eight /home/user/Mgt/book/موسوعة_الإدارة_القرآنية_الكتاب_الثامن_بعد_المراجعة.docx; Book Seven /home/user/Mgt/book/موسوعة_الإدارة_القرآنية_الكتاب_السابع_بعد_المراجعة.docx
  (register now 180 counted; principles 5.5 and 5.8 out of count). Do NOT recompute the unified register yourself — a central
  agent will — but flag any number you see that depends on Books 5–7 registers.
- Comparisons with earlier books of the series: Book Five's register was revised (now 205 counted principles, 24 «خارج الحساب»;
  revised file /home/user/Mgt/book/موسوعة_الإدارة_القرآنية_الكتاب_الخامس_المسودة_الثانية_بعد_المراجعة.docx) and Book Six was
  revised (/home/user/Mgt/book/موسوعة_الإدارة_القرآنية_الكتاب_السادس_بعد_المراجعة.docx). Do NOT recompute register
  comparisons/tallies yourself (a central agent will); but fix any quotation of those books' text/titles that is wrong.
- No em dashes (—) in text: replace with comma, colon, or parentheses as the sentence needs; in empty table cells use «لا شيء».
- Cover/drafts: «مسودة أولى موثقة» and other production wording must not remain  (cover becomes «الطبعة الأولى، 1448هـ / 2026م»,
  handled by part A).
- Do NOT touch the principle register's counts/tallies unless a principle is removed; if you remove/downgrade a principle, list it
  in your report (ID + reason) so the tallies can be recomputed centrally.

## Output (write to b9/ops_<X>_notes.json and b9/ops_<X>_text.json; if file writing is refused, put each array in your final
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

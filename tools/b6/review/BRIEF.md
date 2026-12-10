# Book Six (الإدارة في قصص الأنبياء): review AND fix, one pass

Source (do NOT modify): /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b6/new.docx
ID dump of the same file: b6/dump.txt (P<i> body paragraphs, T<k>.<r>.<c> cells, from /home/user/Mgt/tools/print/dump.py).
Text with footnote refs [^n] + footnotes: b6/new.txt; your part: b6/part<X>.txt. Verse check output: b6/verses.tsv.
Tools: /home/user/Mgt/tools/print/{qfind.py,check_verses.py,hsearch.py,tafsir.py,openiti.py,taqrib.txt} (read docstrings).
Previous book's equivalent review (same author, same method, for patterns of error): /home/user/Mgt/notes/مراجعة-المسودة-الثانية-للكتاب-الخامس.md

## What the publisher asked (applies here)
1. Much information is undocumented: every factual/interpretive claim needs a reference. This draft has only 234 footnotes for
   86k words. Add footnotes for: tafsir claims (who said it: الطبري، ابن كثير، القرطبي، ابن عاشور، السعدي… verify with tafsir.py
   and openiti.py), hadith (verify text+number with hsearch.py; Muslim = Abd al-Baqi numbering), historical/biblical-background
   claims, modern management works and concepts (author, title, publisher, year — only what you can confirm; otherwise soften
   or remove the claim), and cross-references to earlier books of the series.
2. Documentation must be in footnotes, not the body. Bracketed verse refs «[يوسف: 50]» are converted later by script — ignore
   them. Everything else (hadith numbers, «(ابن كثير)», author-year) you move into footnotes.

## House rules
- Quran wording must be exact (check every quotation flagged NOT_FOUND/SHORT in verses.tsv for your paragraphs; fix wording).
- Israiliyyat: never build a principle on them; if mentioned, say so and cite the tafsir that reports/rejects them.
- Prophets: no attribution of sin or bad intention beyond what the Quran states; follow Ahl al-Sunna wording on عصمة.
- No em dashes (—) in text: replace with comma, colon, or parentheses as the sentence needs; in empty table cells use «لا شيء».
- Cover/drafts: «مسودة ثالثة موثقة» must not remain (cover becomes «الطبعة الأولى، 1448هـ / 2026م», handled by part A).
- Do NOT touch the principle register's counts/tallies unless a principle is removed; if you remove/downgrade a principle, list it
  in your report (ID + reason) so the tallies can be recomputed centrally.

## Output (write to b6/ops_<X>_notes.json and b6/ops_<X>_text.json; if file writing is refused, put each array in your final
report in ```json blocks with the filename on the line above)
- ops_<X>_notes.json — fixes to EXISTING footnotes (tools/print/fix_notes_id.py format):
  [{"id": "P241", "match": "<unique substring of that paragraph's note>", "new": "<full new note text>"}]
- ops_<X>_text.json — tools/print/footnotes.py format: plain edit {"id","old","new"}; new note {"id","old","new","note"} or
  {"id","anchor","note"}; delete {"id","op":"delete"}. Never insert paragraphs. `old`/`anchor` must occur exactly once in that
  paragraph/cell (or give "occ"); ops on one paragraph must not overlap.
- Footnote style: «سورة يوسف، الآية 50.» / «أخرجه البخاري، كتاب …، باب …، رقم N.» / «ابن كثير، تفسير القرآن العظيم، تفسير
  سورة يوسف، الآية 50.» / modern: «Kotter, J. P. (1996). Leading Change. Harvard Business School Press.»
- Dry run before finishing: copy new.docx to your temp path; fix_notes_id.py src out notes.json; footnotes.py out out2 text.json;
  nothing may be skipped.
Final report (short): counts; the most serious problems found (with evidence); principles removed/downgraded; what you could not
fix and why.

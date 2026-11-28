# Brief: documentation in footnotes (publisher's notes)

The publisher returned two notes on all five books:
1. «هناك معلومات كثيرة غير موثقة بالمراجع، ونود منكم مراعاة التوثيق.» Much information is not documented with a source.
2. «التوثيق المرجعي موجود بالمتن، ونود منكم وضعه حواشي بأسفل الصفحات.» The documentation is inline in the body; move it into footnotes at the bottom of the pages.

The author decided that **all documentation goes into footnotes, verse references included.**

A first automatic pass is already done on each book:
- Every verse reference «(السورة: ٢١)» and every epigraph reference line is now a real footnote: «سورة …، الآية …».
- Bracketed takhrij «(رواه …)» became footnotes; where the quotation was found in the collections, hadith numbers were added.
- (Author, year) references became footnotes with the full reference-list entry.

You work on the **converted** file, `A_<key>.docx`. Its dump with IDs is `A_<key>.txt`. Both are in `/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/fn/`. Already-converted citations no longer appear in the text; footnote contents are not in the dump.

## Your job, for your assigned paragraph range

### A. Move all remaining inline documentation into footnotes
Inline documentation is anything in the running text, table cells or captions whose job is to say where something comes from:
- Bracketed sources: «(ابن كثير، تفسير القرآن العظيم)», «(الفروق، الفرق ٣٦)», «(تفسير الإسراء:9)», «(ج2 ص81)».
- «Ref: Taylor (1911). …» inside table cells.
- Stand-alone reference paragraphs that sit after a body paragraph. Examples: «Locke, K. & Golden-Biddle, K. (1997). …», «Gadamer, H-G. (1960/2004). Truth and Method …», «ابن عاشور، التحرير والتنوير (تفسير الإسراء:9): "…"».
- In التأسيس المعرفي: numbered markers «[10]» in the text, and each chapter's closing «الهوامش» / «هوامش الفصل وحدوده» list.
  - Turn every list entry into a footnote attached where the text uses that source. That place is the [n] marker, the first mention of the author or work, or the end of the paragraph that relies on it.
  - Then delete the list paragraphs and the list heading.
  - An entry that only states a limit of the chapter («حدود الفصل: …», «اقتراح من المؤلف …») is not documentation. Leave it in place, or move it to the end of the chapter conclusion as a plain paragraph.
- Drop ✓ marks when you convert. The footnote is the documentation now.

What stays in the text:
- **Attribution that is part of the sentence**, e.g. «ويرى ابن عاشور في التحرير والتنوير أن …». Keep it, and add a footnote with the exact place if you can verify it.
- **Cross-references inside the book or series**, e.g. «(الفصل السادس)», «(انظر 5.4)», «(الكتاب الأول، الفصل الخامس)». These are navigation, not documentation.

### B. Complete takhrij footnotes
Some automatic takhrij footnotes have no numbers, and some quoted hadiths have no takhrij at all.
- Find each one in the collections with `python3 hsearch.py "عبارة" bukhari,muslim`. Use the standard numbering hsearch prints; for Muslim it is Abd al-Baqi's.
- Write the note as «رواه البخاري (6408)، ومسلم (2689).». Add the grading where the book relies on it, e.g. «رواه الترمذي (2517) وقال: حديث غريب.».
- To fix a numberless automatic note, you cannot edit footnotes directly. Report the paragraph IDs and the corrected note text in a separate list in your report; the coordinator regenerates those notes.

### C. Document what is undocumented
Read your range for factual claims that carry no source. These include:
- quotations;
- views attributed to a scholar or school;
- historical events, dates and numbers;
- definitions attributed to someone;
- research findings and statistics;
- claims about institutions.

For each one:
- **VERIFIED.** Find the source with the tools (verses, hadith, tafsir, OpenITI, WebSearch for modern works) and add a footnote. Give exact places where you verified them; never invent a page.
- **REPHRASED.** If no source can be found, soften the sentence so it no longer asserts what cannot be documented (a plain text edit, no note).
- **REMOVED.** If the claim is not needed, remove it.

Not every sentence needs a note. The book's own arguments, definitions and analysis are the author's and need none. Document what a reader or editor would ask «من أين هذا؟» about.

## Footnote style (Arabic academic publishing)
- **Quran:** «سورة البقرة، الآية 286.» Already done automatically; keep the same form for any you add.
- **Hadith:** «رواه البخاري (6408)، ومسلم (2689).» / «متفق عليه: رواه البخاري (…)، ومسلم (…).»
- **Classical book:** author, title, then the place.
  - «ابن كثير، تفسير القرآن العظيم، تفسير سورة هود، الآية 9.»
  - «القرافي، الفروق، الفرق السادس والثلاثون.»
  - «الشاطبي، الموافقات، ج2، ص81.» Volume and page only when you verified them in the text you used.
- **Modern book:** «Fiedler, F. E. (1967). A Theory of Leadership Effectiveness. New York: McGraw-Hill.»; Arabic: «طه عبد الرحمن، روح الدين، المركز الثقافي العربي، 2012.»
- **Repeat citation:** a repeat of the same source in the same chapter may be short: «ابن كثير، تفسير القرآن العظيم، الموضع السابق.»
- **Language and punctuation:** Arabic notes in Arabic punctuation; no em dash (—).

## Ops file
Write the ops for `footnotes.py` (see its docstring) as a JSON list:
```
{"id": "P65", "old": " (ابن كثير، تفسير سورة هود)", "new": "", "note": "ابن كثير، تفسير القرآن العظيم، تفسير سورة هود، الآية 9."}
{"id": "P65", "anchor": "عبارة تنتهي عندها الحاشية", "note": "…"}
{"id": "P65", "end": true, "note": "…"}
{"id": "P66", "op": "delete"}
{"id": "P70", "old": "جملة تُخفَّف", "new": "الصيغة الجديدة"}          (plain edit, no note)
```
Rules:
- `old` and `anchor` must occur exactly once in the paragraph text in the dump; otherwise give `"occ": k`.
- One op per citation.
- Before finishing, run `python3 footnotes.py A_<key>.docx /tmp/test_out.docx your_ops.json` from `tools/print/`, then fix every SKIP. Use a scratch output path, not the book.
- Stay inside your paragraph range, and within it, touch every table cell whose table starts there.

## Report
In Arabic. Include:
- counts: inline citations converted, takhrij completed, undocumented claims VERIFIED / REPHRASED / REMOVED;
- the list of automatic takhrij notes to regenerate, as ID, then old note, then new note;
- anything left open.

Final message: a few lines with the counts and file paths.

# Rewrite brief: giving the encyclopedia its spirit and its thread (full treatment)

The author (م. وليد عبدالله حواله) found the ten volumes of «موسوعة الإدارة القرآنية» «جافة، ليس بها روح، وغير مترابطة».
He approved a FULL rewrite of every chapter following the pilot, plus the series thread. You rewrite the units assigned to you.

## Read first
- Treatment rules (15 rules + before/after examples): /home/user/Mgt/notes/روح/قواعد-المعالجة.md
- The approved pilot (Book 6, ch.6): /home/user/Mgt/notes/روح/عينة-الفصل-السادس-من-الكتاب-السادس.md
- Series thread texts (overview + «في الطريق إلى هذا الكتاب» + «من هذا الكتاب إلى ما بعده» per volume):
  /home/user/Mgt/notes/روح/خيط-الموسوعة.md
- Per-volume map and the list of cross-volume inconsistencies: /home/user/Mgt/notes/روح/خريطة-الكتب-والتناقضات.md

## Author's decisions (apply)
1. Full treatment of every chapter as in the pilot: living opening (a scene or a moment of تدبر; «تخيّل…» allowed but NEVER
   adding facts, names, numbers or events not in the sources), verses lead and are reflected upon before principles, direct
   address to the reader at times (أنت، مؤسستك، حين تجلس غدًا…), smooth rhythm (join choppy sentences, vary length,
   connectives), a line receiving the reader from the previous chapter and a closing passage handing him to the next.
2. Voice «نحن» (or impersonal) instead of «يقيس الكتاب / يسجل الكتاب / يرى الكتاب». Method bookkeeping (register codes,
   tallies, percentages, prediction codes ت1…, ranks, «خارج الحساب», QSA/QLT card verdicts) moves out of the running text into
   ONE closing section per chapter: «## في ميزان المنهج» — keep EVERY number, verdict and principle there (nothing lost).
   Tables stay (place them with @T where they fit, usually in that section, introduced in one sentence).
3. The encyclopedia = nine published volumes after the foundation volume (التأسيس المعرفي + Books 1–9); a tenth volume, the
   comparison with contemporary management schools, is in preparation (no number promised). Book 8 closes the analytical part;
   Book 9 is the practical manual. Where a unit says otherwise («عشرة كتب», «الكتاب الخاتم» as if last, «الأخير»), fix it.
4. Fix the inconsistencies listed in خريطة-الكتب-والتناقضات.md that fall inside your units (e.g. Book 3's constants,
   QMF's Arabic name «الإطار الإداري القرآني (QMF)», the component order of Book 1, Book 6's omission of Book 3, verdict words).

## Hard rules (accuracy)
- No new facts, figures, tafsir attributions, hadith or historical reports. Every existing claim keeps its footnote.
- Quran: every quotation exact — verify each with `python3 /home/user/Mgt/tools/print/qfind.py "phrase"`.
  Hadith: `python3 /home/user/Mgt/tools/print/hsearch.py "phrase"` (Muslim = Abd al-Baqi numbering).
- Respect the prophets (no attribution of sin), the Companions (الإمساك عما شجر بينهم; no ranking, no judging intentions).
- Keep the numbering of sections that carry numbers (e.g. «6.4 …») because other chapters, tables and indexes refer to them;
  keep every table caption text (indexes refer to them). Do not renumber tables.
- Length: each unit within ±15% of its source length.

## Input / output format (the import tool is /home/user/Mgt/tools/print/chimport.py — read its docstring)
Source of each unit: /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/rw/<book>/src/<start>.md
  lines «@P<n> [style] [ALIGN…] [SIZE…] text» with [^id] footnote refs, «@T<k>» + rows (read-only), then «=== NOTES ===».
Write your rewrite to: …/scratchpad/rw/<book>/out/<start>.md using ONLY these blocks:
  @keep P<n>   (chapter-number line, chapter title, images, section breaks, empty spacer lines you want to keep)
  @as P<n> text   (reword a specially formatted line — title, subtitle, centered epigraph — keeping its look)
  @T<k>        (place table k; every table of the unit must be placed exactly once, or «@drop T<k>» only if truly redundant)
  ## heading  /  ### heading  /  @cap caption  /  lines starting with ﴿ (verse lines)  /  plain body paragraphs
  In text: [^id] = existing footnote (keep every id of the source, attached to its claim), [^+ note text] = new footnote
  (only for verified references, e.g. a verse you newly quote: «[^+ سورة يوسف، الآية 15.]»), **bold**.
Always @keep every [IMAGE] and [SECTION-BREAK] paragraph, and the chapter-number/title lines (or @as them).

## Thread insertions
- The unit that starts a volume (its introduction) begins with «## في الطريق إلى هذا الكتاب» + that volume's text from
  خيط-الموسوعة.md (convert its verse footnote markers to [^+ …]). For Book 1, put «## مدخل الموسوعة: خريطة الرحلة» (with its
  table as plain paragraphs or a markdown-like list — you cannot create new tables; write the table as short paragraphs) BEFORE it.
  Adjust these texts so they agree with decision 3.
- The last unit of a volume ends with «## من هذا الكتاب إلى ما بعده» + that volume's text (placed after the book's conclusion).

## Check before finishing (each unit)
1. Dry run: `python3 /home/user/Mgt/tools/print/chimport.py <book.docx> <tmp>/t.docx <start> <end> <out.md> [more units…]`
   — no WARN except intentional ones; «footnotes lost their reference» must be empty (or justified in your report).
2. Every verse and hadith you wrote checked with the tools.
Report briefly per unit: words before/after, any footnote intentionally dropped (should be none), anything uncertain.

## Notes learned from wave 1
- Books without Heading styles (e.g. Book One): `##`/`###` now fall back automatically to a bold heading template, but the
  safest is `@as P<n>` on an existing heading of the right look. When you `@as` a heading that carries a table-of-contents
  field (TC), the TOC entry text is updated to your new text automatically.
- If the span's longest paragraph is a boxed/italic style, plain lines copy that style: write ordinary text with `@as P<n>` of
  a plain body paragraph instead. Verse lines (﴿…) copy the span's first in-body verse paragraph; check the look in the dry run.
- Keep chapters' existing closing/bridge sections; do not duplicate bridges. Keep personal, signed passages of the author in
  his first person.
- Use your own working folder for helper scripts and test files: …/scratchpad/work_<book>_<first unit>/ (the scratchpad is shared by parallel agents). Only your out/<start>.md files go into rw/<book>/out/.

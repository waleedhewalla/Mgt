Part D (P1356 to the end) is reviewed and fixed. The dry run applied every op with nothing skipped: fix_notes_id 4/4 and footnotes.py 73/73 on the main files, 5/5 and 5/5 on the cross-part files. The footnote count ends at 336, with one new note.

**Files** (all in /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b8/):
- `ops_D_notes.json`: 4 fixes to existing notes 314, 316, 330 and 305.
- `ops_D_text.json`: 73 ops. One is a new note, at P1520, citing Book 1 for the claim about how the encyclopedia began.
- `ops_D_notes_crosspart.json`: 5 fixes to notes in other parts (notes 126, 193, 271, 156, 159).
- `ops_D_text_crosspart.json`: 5 suggested text ops in other parts (P640, P893 with a new note, P908, T78.2.1, P1208). These are proposals for you to decide on. They may overlap ops from parts B and C on the same paragraphs, so merge them by hand.
- The ops script is `/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b8d/mk.py`.

**Brief items (1) to (5):**
1. **Appendix (د) deleted:** P1576 to P1585 and table T139, plus TOC line P52. I deleted P1585, which holds that unit's section break; appendix C's own break at P1575 stays. The three open items it listed were checked; only web-search summaries were reachable, because the proxy blocks the official sites. The results went into notes:
   - **Saudi Anti-Commercial Fraud Law (note 126):** article 16 sets a fine up to 500,000 riyals or prison up to 2 years. Aggravated cases go up to 1 million riyals and 3 years; the article number for those was not confirmed, so the note doesn't give one. The body text in P640 says fines «تتجاوز المليون» (exceed a million). That is wrong, and the proposed fix is «تصل إلى مليون ريال».
   - **Egyptian medical ethics regulation 238/2003 (note 193):** it does forbid a doctor to ask for or accept a reward for prescribing a particular product or referring patients to a particular hospital, pharmacy or lab. The article number is not confirmed. So the "box left open" in chapter 12 (P893, P908, T78.2) can be closed; that is the cross-part text proposal.
   - **Geneina appeal (note 271):** on 22 December 2016 the New Cairo misdemeanour appeals court upheld the conviction with the sentence suspended. The only source is press reporting (Daily News Egypt). P1208 says no appeal ruling was found, and a fix is proposed.
   - **Kuwait decree-law 151/2025 on the Zakat House:** confirmed; no change needed.
2. **Appendix (ج) is now «بروتوكول المراجعة المستقلة»,** about one page, following the Books 5–6 model. Sections: purpose, sample and coding, part (ز), and calculation, decision and publication rules. Tables T136–T138, their captions and two sub-headings are deleted, and the subtitle is rewritten. The name also changed in TOC P51, P1401, P1493 and note 305.
3. **Production wording removed:** references section seven (P1689 and P1690, about the book's working map), so P1592 now says «ستة أقسام» instead of seven; and «وُلّدت هذه الفهارس آليًّا» in P1698.
4. **References:** these fixes are made:
   - P1597, Book 2 subtitle: the real one is «من الحوكمة القرآنية إلى قياس الأثر المؤسسي».
   - P1671, Morsy: the February 2013 piece is "Al-Azhar on the Tightrope". The title in the draft belongs to his July 2011 article, and the 2012-decree claim in note 159 only fits the 2013 piece. Notes 156 and 159 are fixed the same way.
   - P1605: added the Sawt al-Umma newspaper (صوت الأمة) publication of the 2019 constitutional text.

   Cited but not listed, and I could not insert entries:
   - Daily News Egypt (2016), from the new text in note 271.
   - Any classical, hadith or tafsir works and modern management books that parts A–C add. The reference list has no section for them.
5. **Indexes:**
   - Removed «ملحق د» from 12 cells (T141.5/10/13/14/15/16/21/22/24/29/30/31 and T142.17).
   - Removed «ملحق ج» where the institution no longer appears in the cut appendix (T141.3/9/11/17/29 and T142.3).
   - Added missing units: T141.7 gets ملحق أ and ملحق ب; T141.5 gets ف19 and ملحق ب; T141.2 and T141.27 get ف19.
   - The verse index is missing الأعلى 2–3 (chapter 3 epigraph) and المطففين 1–3 (chapter 8 epigraph). Rows cannot be inserted.

**Most serious problems found in part D:**
- **T117.3, first prediction (ت1):** under the reading that counts the guarantor register as failure, the non-Islamic count was «4 أو 1». It should be «7 أو 1», because events ب, ج and د concern bodies coded «غير معلن» in Appendix B. The verdict is still «معلّق».
- **Book 2 subtitle is wrong across the book:** «المؤسسة القرآنية من الإطار إلى الممارسة الحية» appears in notes 2, 13, 18, 22 and others in parts A–C. I only fixed note 314 and P1597.
- **Notes 73, 86 and 88 (parts A/B):** they cite Book 5 «حزمة المراجعة المستقلة، جدول ج.1». The revised Book 5 has «الملحق (ج): بروتوكول المراجعة المستقلة» and no table ج.1.
- **Other text fixes:**
  - Note 330 now points to Book 5's appendix (ج), and to Book 6's chapter 19 appendix sample plus appendix (ج).
  - Note 316 now cites Book 7's conclusion to Part 3 («آليتا سقوط القيد») as well as chapter 21.
  - P1471 said «عشرة كتب»; it is now ثمانية (eight).
  - «في البلدين» in P1404 and P1465 is now «في البلدان المدروسة», to agree with P1518.
  - T120.1: the em dash is now «لا شيء».
  - T132.2: the TID v Blom court is now «المحكمة العليا للعدل في إنجلترا», the High Court.
  - T132.5: the 2022 Abraaj ruling was the DFSA's Financial Markets Tribunal, not a court.

**Principles removed or downgraded:** none.

**Numbers that depend on the Books 5–7 registers (not recomputed):**
- P1506: 620 principles from four books unified into 302, of which 4 appear across all the encyclopedia's material.
- Appendix C P1560: the sample of 60 is the whole Sira register plus 16 from Book 5, 16 from Book 6 and 15 from Book 7.
- P1563: 20 pairs linked by chapter 4.

**Left for you:**
- Chapter 6 still calls the package «حزمة المراجعين» (P256, P494–P502, T4.8, T15.6, T47.8, T54.6). That is the chapter's own term, not the appendix name, so I left it.
- TOC page numbers (P44–P54) are now stale.
- P1518 keeps one limitation sentence (documents mostly read from published copies, not official gazettes). I judged it an honest statement of method, not production wording.
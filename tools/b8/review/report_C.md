Part C (P954 to P1355, chapters 13 to 18 and the closings of parts 4 to 6) has 21 text edits (one of them a new footnote) and 14 corrected footnotes. The dry run applied everything with nothing skipped: fix_notes_id gave "fixed 14 skipped 0", footnotes.py gave "applied 21 skipped 0" and the document now has 336 footnotes.

Files:
- /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b8/ops_C_text.json
- /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b8/ops_C_notes.json
- Dry-run output: /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/c_tmp/o2.docx

The part was already well footnoted (91 notes). All 12 verses in the range are OK in verses.tsv. There are no hadith or production wording; the only em dash was cell T88.5.3, now «لا شيء».

**Most serious problems found and fixed:**
1. **Algosaibi case (P974, P975).**
   - The «34.6 مليار ريال» debt figure has no source; press reports give dollar figures from $9.2bn to $22bn. It is softened to «بمليارات الدولارات».
   - The phrase «ثابت ثبوتًا غالبًا قاطعًا» was presented as a direct quotation but could not be confirmed. It is now a paraphrase.
   - The judgment's "primary architects" finding concerns the partners as a group, not «أحد كبار الشركاء… بعد أن عجز». The text is rewritten, and «عجز» is changed to «غياب» in P976 and P990.
   - The December 2021 appeal was not a plain dismissal. It upheld the partners' knowledge but ordered a retrial on one narrow issue (a single transfer), and the text now says so.
   - The son-in-law detail («زوج ابنة أحد الشركاء المؤسسين») is unverified and is softened to «تزوج منها».
   - Notes 213, 215 and 216 now have exact dates and The National added.
2. **Note 242 (P1076)** used McLean and Elkind (2003) to document events of 2006 and 2010. It now cites the 17 October 2006 order vacating Lay's conviction, Skilling v. US (2010), and the Fifth Circuit's opinion on remand of 6 April 2011. The body now says Lay's conviction was vacated in October 2006.
3. **Saudi Industrial Export (P1028).** Searches confirm 12 convicted and fines of about SAR 8.9m. The prison terms conflict between sources ("اثنين ستة أشهر" against "three people, 3 to 6 months"), so the text now says «السجن أشهرًا لبعض المدانين». The SAR 12.36m figure could not be verified and is removed. Notes 230 and 231 add decision no. 3568/ل.س/2024 of 28 Nov 2024, Argaam and الاقتصادية.
4. **Geneina (P1207, P1208).** The text said no appeal judgment was found. The press reports that the New Cairo misdemeanour appeals court upheld the sentence (الجريدة, 22 Dec 2016). The text is corrected and the judgment is described as one against the man, not against the body that removed him. The book's reasoning that the case stays out of the failure register is unchanged.
5. **Baybars (P1146).** The text said he built Dar al-Adl «في القلعة». Book Seven and al-Maqrizi's Khitat (checked in OpenITI) both say «تحت القلعة», in 661H, and the text now follows them. Note 251 now cites al-Maqrizi and note 250 cites al-Mawardi, الأحكام السلطانية، الباب السابع.
6. **Book Three is overgeneralised (P1306).** It describes the hospital, not every institution, as «مؤسسة استخلاف» (Book Three, chapter 6). The sentence is rephrased.
7. **Saudi governance regulations.** The «عوارض الاستقلال» are in Article 20, not 19 (note 221 corrected).
8. **Other unverifiable details, softened or removed:**
   - Abraaj: the "$180m shortfall at provisional liquidation" sentence is removed.
   - Swedish ombudsman: the year 1941 for the term extension is dropped.
   - John Lewis: the «1%» rule for the Partnership Council could not be confirmed. P1289 and P1290 now speak of «موارد مخصصة بنص الدستور».
   - Board of Grievances: the composition of the administrative judiciary council is softened, and the unconfirmed article numbers are removed from note 254.
   - ElectroMitry (P963): the case could not be found. The anecdote is now marked «مركبة للتمثيل» and its specifics (age 23, at university) are removed.
9. **Additions:** a cross-reference note on «الفصل العاشر» (P1166); law 207/2017 in note 272; Royal Order أ/277 in note 274; the press-release number removed from note 241.

**Checked and correct:** the Book Five principle quotations (6.9, 12.3, 10.3, 10.5, all counted); the Book Seven references (ch. 5, 6, 13 «الرخصة التي صارت ملكًا», 16, 21); the Book Two chapter 13 title; Abraaj and Naqvi (DFSA 2019, FMT 12 Dec 2022, USD 135.6m, the "preached transparency" quotation, the $400m and $201m figures); the Enron counts; Egyptian constitution articles 185, 186, 190, 215 and 216; law 13/2017 and the July 2017 appointment; the Tiran and Sanafir dates; Nazaha's figures for March 2026; the Fagor study (Emerald, vol. 18, 2018); and all the modern works cited.

**Principles removed or downgraded:** none.

**Numbers that depend on Books 5 to 7:** P965 and P1201 cite Book Five principles 6.9, 12.3, 10.5 and 10.3. All are verified in the revised register.

**Not verified, left as written:**
- The Egyptian listing-rules article numbers (4, 6, 18, 37) and the exemption below EGP 100m.
- Saudi governance regulations article 51 (the independent audit-committee chair may be only a guiding provision) and articles 16 and 58.
- The JLP Constitution rule numbers 7, 10, 13, 18 and 19.
- The date and article of decree-law 89/2015.
- Note 207 (the ElectroMitry case itself).

Most primary pages (cma.org.sa, court PDFs, jo.se) could not be opened because the session's network blocks those hosts, so checks relied on search results.

P1352 («ولم يُسمَّ المراجعان المستقلان حين كُتب الباب») reads as a methodological statement and is left in place; the central agent may want to look at it.
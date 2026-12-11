## Part C (P815–P1217, chapters 13–19 and the closings of parts 4–6): finished

**Output files** (the dry run applied every op with nothing skipped):
- `/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b9/ops_C_notes.json`: 17 fixes to existing footnotes.
- `/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b9/ops_C_text.json`: 19 ops, of which 8 add new footnotes and 11 are text edits.
- The dry run went new.docx, then fix_notes_id.py ("fixed 17 skipped 0"), then footnotes.py ("applied 19 skipped 0", footnotes now 273). The test outputs are in `/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b9C/`.

**What I checked**
- **Principle codes:** every code in tables T98, T103, T110, T116, T121, T128 and T133 (from Books 5, 6 and 7) against the revised registers. All codes and wordings match except the two out-of-count principles below.
- **Book Eight cross-references:** the five guarantor questions are in table 20.2 of Book 8, the patterns «الاسم بلا قيد» and «الأداة بلا قيد» exist there, and the sharia-board, waqf and zakat chapters are 9, 7 and 11.
- **Hadith:** checked with hsearch.
- **Tafsir:** Ibn Kathir on البقرة 282, النساء 5 and التوبة 60.
- **Quran:** all quotations in this range are OK.
- **Modern references:** Kraljic, ISO, OECD, COSO, Cressey, IIA, Carroll, Porter–Kramer, Kotter, Lewin, ADKAR, NIST, Coombs and the laws are all correct as cited.

**Most serious problems found and fixed**
1. **Wrong law year [^185] (P1034):** Bayt al-Zakat was created by Law 123 of **2014**, not 2021. Book Eight P812 and its reference list give 2014, with Official Gazette no. 36 مكرر (ب), 9 Sept 2014. The note now quotes «تقدم طواعية» (as Book Eight quotes it), which supports "optional". **The same error is in the reference list at P1449 (part D), which still needs fixing.**
2. **Two Book Five principles presented as established, though the register marks both «خارج الحساب» (Sayf):**
   - **T116.4 (7.4):** replaced with the counted principle 3.19 («يُسمّى خطأ القائد خطأً، ولا يُسكت عنه لنجاحه»), with a footnote explaining the swap.
   - **T128.2 (13.4):** marked «(خارج الحساب)» with an explanatory footnote. P1121 is softened from «يُطبق مبدأ التخيير» to «يُستأنس بمعنى التخيير…».
3. **Wrong sources for the crisis principles (P1155):** the text said they came from «عام الرمادة… ومن قصة يوسف». In fact, 2.1 and 2.6 come from Book 5 chapter 2 (the Prophet's death and Saqifa). The Book 6 ones (14.2, 14.9, 16.6) come from chapters 14 and 16, not Yusuf. The text and [^207] are corrected.
4. **[^150] (P845):** it cited Book 8 chapter 12 (health profession) for «مال الوقف أشد حرمة», which that chapter does not discuss. It now cites Book 7 principle 10.7 and Book 8 chapter 7 (waqf).
5. **Guarantor question 4 misstated in P881 and P1163:** it was given as "does the decision-maker or actor benefit", but Book 8 table 20.2 asks whether the guarantor benefits from the violation it monitors. Both passages are reworded.
6. **Hadith fixes:**
   - **P831:** the quoted wording of the Ibn al-Lutbiyya hadith is Bukhari 2597, not 7174. The note now gives 2597 (wording), 7174 and Muslim 1832. «لعامل الصدقة» becomes «في عامل الصدقة», since he was speaking about the man from the minbar.
   - **Bab titles** added to Bukhari 2079, 2287 and Muslim 102, 1532, 1564.
   - **Amwas (P1171):** the hadith source is added (Bukhari 5729, Muslim 2219).
   - **«صدقة جارية» (T121.6):** source added (Muslim 1631).
7. **Zakat and waqf fiqh documentation (new notes):**
   - **Rate (P1034):** ربع العشر now cites Bukhari 1454.
   - **T121.4:** reading the waqf condition by its purpose now cites Ibn al-Qayyim, إعلام الموقعين 1/237–238 (Dar al-Kutub al-Ilmiyya 1991), checked in the OpenITI text.
   - **P1049:** the تمليك condition and the bar on spending zakat on general good works now cite al-Kasani, بدائع الصنائع 2/39 (OpenITI). The case of paying treatment costs on the patient's behalf is left to the sharia board.
   - **P1048:** the intention and authorization requirement cites the same Kasani passage, 2/39–40.
   - **P1038:** Ibn Kathir on 9:60 ("He did not leave its division to anyone else") supports the point that the recipients are fixed by text.
   - **AAOIFI SS 35 (P1048):** the cases in which a company pays zakat on its shareholders' behalf are summarized in the note without clause numbers.
8. **Smaller fixes:**
   - **Solar-year rate (P1034):** softened from 2.5775% to «نحو 2.577%», and the note shows the arithmetic.
   - **T121.3:** the Book 7 10.7 wording is restored («إلى حكم ملك الله»).
   - **New notes:** Tabari 162هـ added for ديوان الأزمّة (P1001); Ibn Kathir added on «قيامًا» (P951) and on آية الدين being the longest verse (P831); Book 8 chapter 9 added on paying the sharia board (P958). Book 8 chapter 11 cross-references are added to [^185] and [^189].
   - **Em dashes:** removed from the four ISO/COSO reference titles.
   - **P1026:** the nested «﴿٢٤﴾» inside the ornate brackets is changed to «(٢٤)». **The same form is in T185.35 (part D's index).**

**Principles removed or downgraded, for the central tally**
- **T116.4:** Book 5 principle 7.4 (out of count) is replaced by Book 5 principle 3.19.
- **T128.2:** Book 5 principle 13.4 is kept but now labelled «خارج الحساب».

No principle of Book 9 itself was removed.

**What I could not confirm**
- **Exact AAOIFI SS 35 wording or clause numbers:** the standard is members-only, so the content is described in summary form only.
- **IIFA resolutions:** none are cited.
- **The Egyptian law's own text:** the official text sites (manshurat.org, parlmany.com) are blocked in this session. The 2014 date rests on Book Eight's revised text and a web search result.
- **Page numbers for Kasani and Ibn al-Qayyim:** these come from the OpenITI page markers, which I read as end-of-page markers. They are worth a check against the printed editions.
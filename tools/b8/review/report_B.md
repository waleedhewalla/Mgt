Part B (P567–P953, chapters 7–12 and the closings of parts 2–3) is done. The dry run applied everything: fix_notes_id fixed 19 with 0 skipped, then footnotes.py applied 27 with 0 skipped, and the file now has 348 footnotes. All 10 Quran quotations in my range are OK in verses.tsv, so no wording changes were needed.

**Output files**
- /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b8/ops_B_notes.json: 19 fixes to existing footnotes.
- /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b8/ops_B_text.json: 27 ops. That is 14 text edits, 13 new footnotes, the 3 em-dash cells changed to «لا شيء», and 6 «(مN)» article refs moved out of table cells into footnotes.

**Most serious problems found**
1. **Book Seven's ت4 misreported (P652, note 132).** The text said ت4 «بقي معلّقًا». The revised Book Seven (ch. 21, Tables 21.5 and 21.7) says it «صمد بفارق إصلاح واحد (8 و7)» once the al-Waqidi report is excluded, and calls it fragile. I fixed the text and the note. The same error is in Part A at T11.9 («معلّق»), which is outside my range.
2. **Waqf fund law treated as a draft (P599).** The text called Egypt's waqf fund law something only approved in principle in May 2021. It was in fact issued as Law 145 of 2021 (3 September 2021). I updated the paragraph and made clear that the quoted wording comes from the published draft, not the issued text.
3. **Wrong Book Seven case (P577).** The text listed «تحول الإقطاع إلى وقف أهلي في الدولة المملوكية» as a recorded case. Book Seven's actual case is no. 11, «استيلاء النظار وأهل الدولة على ريع الأوقاف». I fixed it and made note 96 precise (cases 11, 25 and أ2).
4. **Wrong source for an al-Azhar claim (P778).** The claim about the 2012 decree «قبل أن ينعقد البرلمان بأيام» was cited to Morsy's July 2011 article, which predates the decree. I moved it to his February 2013 piece «Al-Azhar on the Tightrope». I deleted the unsupported clause «لم يتضمن ضمانات صريحة للاستقلال المالي», which also contradicted the text's own statement that the decree gave al-Azhar a separate budget.
5. **TID v Blom (ch. 9).** This was an appeal by HHJ Purle QC from Master Bragge's summary judgment, and I made the notes exact. Reuters reported (June 2010) that TID's own Shari'a board judged the wakala valid and told TID not to use Shari'a as a defence. I added this as a rank-5 source. It bears on T65.7 («الضامن… الأولى»): the internal guarantor objected after the fact. Someone should decide whether the card's verdict needs a note.
6. **Unverifiable claims softened.**
   - Saudi anti-fraud penalties («500 ألف… تتجاوز المليون») now follow the Ministry of Commerce's figure of up to 1 million riyals.
   - The SAMA Shari'a committee size («من ثلاثة إلى خمسة، ورئيسها مستقل») is removed; only the two-thirds-independent rule is kept, because it is confirmed.
   - «آخر تكوين» of the Saudi Council of Senior Scholars is now «تكوين».
   - P650's claim that Book Seven «فتح سجلًا للإصلاح» now refers to its ت4 table instead.
7. **Notes added:**
   - al-Mawardi, *al-Ahkam al-Sultaniyya*, chapter 20 on hisba and chapter 11 on zakat collection, checked against the OpenITI text.
   - al-Maqrizi, *Ighathat al-Umma*: the sale of offices including hisba, checked against OpenITI.
   - Whistleblower rewards abroad: the US False Claims Act and Dodd-Frank §922.
   - The IIFA 1986 Amman resolution on investing zakat. I cited it without a resolution number because the number could not be confirmed.
   - When the Egyptian medical liability law took effect (October 2025).
   - The HRW title is corrected to «A Move to Curb…».
   - Berle & Means added to note 205.
   - Note 166 is restyled as «سورة التوبة، الآية 60».

**Principles removed or downgraded:** none.

**Numbers that depend on the registers (for the central agent)**
- P829 and note 168 cite Book Five principles 9.4 and 8.6. I checked their wording against the revised Book Five and it is correct. The text also says 9.4 is one of the «المبادئ الأربعة» from chapter 4 (Table 4.5).
- The chapter-level tallies are Book Eight's own (ت1 «حالتان», the cases outside the two mechanisms) and I left them unchanged. The TID finding in point 5 may affect them.

**Could not fix or verify** (most web hosts are blocked; I used search summaries only)
- Note 99, the Egyptian Court of Cassation ruling, has no appeal number or date.
- Unconfirmed details:
  - The 15% fee under Law 209/2020 (one press source only).
  - The Saudi Awqaf statute's 10% cap and its article numbers.
  - Article 45 of Egypt's consumer protection law, the ban on staff incentives from fines.
  - «يتبع الوزير المختص = رئيس مجلس الوزراء» in Egypt's consumer protection law.
  - The 2012 al-Azhar decree's «40 عضوًا / سن الثمانين».
  - SAMA's three-year term and its notification rules.
  - The composition of Egypt's medical liability committee under article 9.
  - Royal Order أ/137 of 8/7/1391.
- Book Three references have no city or year. I left them in the style used elsewhere in the file.
- The table cells in Part A's T46 also contain em dashes; they are outside my range.
Part C (P894–P1237, chapters 10–13 and the closing of part 3, with the opening of part 4) is done. Both ops files are written, and the dry run applied every op with nothing skipped.

**Files**
- /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b7/ops_C_notes.json: 18 fixes to existing notes. fix_notes_id.py reported "fixed 18 skipped 0".
- /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b7/ops_C_text.json: 66 ops. footnotes.py reported "applied 66 skipped 0", and the footnote count went from 365 to 374. That is 9 new notes, 17 text or cell edits, and 40 table cells changed from "—" to «لا شيء». No em dash is left in P894–P1237.
- Dry-run output: /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/c7/o2.docx

**Most serious problems found and fixed**
1. **P906, Abu Yusuf's retraction.** The text said he took back his view on waqf "لما بلغه حديث عمر", citing al-Sarakhsi. The Mabsut (كتاب الوقف, at its opening) says something else: «لما حج مع الرشيد فرأى وقوف الصحابة بالمدينة ونواحيها رجع». I corrected the text and quoted Sarakhsi in note 159.
2. **P907, «حكم ملك الله».** This formula is not in the Mabsut, and the text gave it to Abu Yusuf alone. It is al-Marghinani's, in al-Hidaya, كتاب الوقف, and he gives it to both Abu Yusuf and Muhammad («وعندهما حبس العين على حكم ملك الله تعالى…»). I rewrote the sentence and re-cited note 160.
3. **P918, al-Maqrizi misreported.** The text had him blaming «النظار ومن يتصل بهم». In the Khitat (ذكر الأحباس) he blames «أهل الدولة», who took the waqf lands and paid the beneficiaries at most a tenth. In the same place he blames qadis who ordered «استبدال» of sound endowments for anyone who came with influence or money.
   - I corrected P918 and added «وأهل الدولة» to the case name in T74.2, P921 and P1180.
   - I added a clause to P926: the istibdal that the chapter presents as flexibility also became a door for seizing waqfs.
   - The case verdict («انفصال عن القيد») is unchanged, but the central agent should know the case is now partly "ruler's men" rather than only "nazirs".
4. **P976, al-Mawardi.** The text placed the hisba «بين القضاء والشرطة». Al-Mawardi says «واسطة بين أحكام القضاء وأحكام المظالم». Fixed.
5. **P926, wording.** «كنص الشارع في الفهم والدلالة» is now «في المفهوم والدلالة», the actual wording, with a new note to Ibn Abidin, رد المحتار, كتاب الوقف.
6. **Note 171 (P928) was impossible.** It cited İnalcık's *Classical Age 1300–1600* for Mahmud II's waqf ministry and Muhammad Ali in Egypt, both later than that book's period. I replaced it with Barnes (1986) and Baer (1962).
7. **Note 164 (P912).** It cited the same İnalcık book for Ottoman lawsuits brought against nazirs. I replaced it with Gerber (1994) and removed «كثيرة» from the text. Gerber's coverage of these suits is from memory, not checked.
8. **Note 191 (P1039), Khalid's dismissal.** Book Five's principle 7.1 is marked «دون الثانية (سيف)؛ خارج الحساب». I added that it rests on Sayf ibn Umar and is outside the count.
9. **Book Five principles quoted mid-sentence with words dropped.** I restored the exact text in seven cells:
   - T79.7 (9.4)
   - T79.8 (13.6)
   - T79.11 and T93.7 (13.12)
   - T86.2 and T100.3 (5.4)
   - T86.7 (16.11)
   - T100.5 (10.8)

   The layer of every Book Five principle cited in Part C matches the revised register.

**Checked and confirmed against the sources**
- **Quran:** all verse quotations, including P999 (al-Hadid 25).
- **Hadith (with hsearch):** Muslim 102, 1605 and 1631, Abu Dawud 3451, and Bukhari 2737 / Muslim 1632. I added Abu Ya'la (4386) for the itqan hadith; that number is from memory, not hsearch.
- **Classical texts, quotations checked word by word:** Ibn Taymiyya's الحسبة on pricing; al-Shayzari on the عريف (الباب الثاني) and the muhtasib's conditions (الباب الأول); al-Maqrizi's إغاثة الأمة, where «ولاية الحسبة» is explicitly among offices bought by bribe; al-Ghazali's المنقذ; Ibn Abi Usaybi'a on the year 319 and Sinan ibn Thabit; Ibn Battuta on الأخية الفتيان.
- **Ibn Khallikan:** confirms the dates 484 and 488 AH, and I added notes for them.
- **Within-chapter arithmetic:** all percentages and counts in T78/T85/T92, T103, T104, T105 and the second and third tallies check out.

**New notes added:** P905 (Kuran 2001), P926 ×2 (Ibn Abidin), P1035 and P1038 (Ibn Khallikan), P1041 (Ahmad Issa, for the Adudi and Nuri hospitals), P1093 (Massignon 1920 and Lewis 1937 on early guilds), T98.10 (Weber, *Economy and Society*, on social closure), and P1197 (Nizam al-Mulk, Siyasatnama ch. 5, on muqta's). Several other notes were enriched with exact quotations or places: 167, 170 (vol. 31, pp. 47–48), 178, 183, 185, 194, 204 (Baer 1970 IJMES on gedik), 205 (Pamuk 1987 on the 1838 treaty) and 208.

**Principles removed or downgraded:** none.

**Not fixed, left for the central pass**
- **Book Five total in T103.8.** It still says 229 for Book Five, while the revised register counts 205 (24 outside the count). The tallies that rely on 7.1 (P1066: «ثمانية… سبعة (88%)») also need recomputing.
- **Chapter numbers in the modern notes.** I could not verify the chapter numbers in the İnalcık notes 165 and 211, or in Berkey ch. 4 (note 196). I dropped Kuran's "ch. 6" because it was unverifiable. The web lookups returned no tables of contents, and nantilus.univ-nantes.fr has to be allowed in the session's network settings before that source can be tried.
- **«., ch.» in the modern notes.** Many modern notes in this file end the publisher with ".," before the chapter. I fixed it only in the notes I rewrote; a global script should fix the rest.
- **Note-only sources.** The Hidaya and رد المحتار editions named in the notes (دار إحياء التراث العربي; دار الفكر 1412هـ) are standard editions given from memory, not checked against a copy. Ahmad Issa (P1041) and the Siyasatnama chapter title (P1197) are cited at chapter level, not seen in the text.

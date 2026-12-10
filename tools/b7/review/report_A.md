## Part A report (P0–P547): review and fix

I wrote two output files, and the dry run applied every op with nothing skipped:
- /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b7/ops_A_notes.json has 27 fixes to existing footnotes.
- /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b7/ops_A_text.json has 57 ops: 49 text edits and 8 new footnotes.

In the dry run, fix_notes_id applied 27 and skipped 0. footnotes.py then applied 57 and skipped 0, bringing the footnotes from 365 to 373. The result has no em dashes in the body or the footnotes.

**Counts**
- **Quran:** all 12 quotations in my range are OK in verses.tsv, so nothing needed fixing.
- **Cover:** P2 now reads «تأليف: م. وليد…» and P7 reads «الطبعة الأولى، 1448هـ / 2026م».
- **Production wording:** I removed «مسودة» from P88. P89 «عن هذه المسودة» is now «عن التوثيق», and P90 is rewritten without draft language.
- **Empty table cells:** 8 cells that held only «—» now read «لا شيء» (T10.8, T19.7, T25.7, T32.10, columns 1 and 2).
- **Quotations from Books 5 and 6:** every Book 5 principle number and text quoted in T10, T19, T25 and T32 matches the revised register. I fixed three wrong references to Book 5:
  - P155: Book 5's top source rank is «الصحيحان والسنن والمسانيد بإسناد صحيح أو حسن», not only the two Sahihs.
  - P202 and P232: «فصله الأخير، فصل الصلح» is now «فصله التاسع عشر، فصل عام الجماعة», because chapter 20 is the synthesis.
- **Wording checked against sources:** I checked the quoted wording against the text with openiti.py (al-Tabari, al-Baladhuri, Ibn Saad, Ibn Abd al-Hakam, Ibn Khaldun, al-Mawardi, Ibn Taymiyya, Ibn Hisham, al-Iqd al-Farid, al-Fakhri, Fath al-Bari) and the hadith with hsearch.py. The footnotes now quote the verified wording.

**Most serious problems found and fixed**
1. **Al-Hasan's peace terms (P203, footnote 34).** The draft said the condition «سيرة الخلفاء الصالحين» was almost agreed on, and read al-Hasan's intent into it («طلب أن تبقى الطبقات»).
   - Bukhari 2704 gives no detailed terms. Fath al-Bari, citing Ibn Battal, has only «على إقامة كتاب الله وسنة نبيه».
   - I rewrote the paragraph. P234 no longer says «اشترطه الصلح».
2. **The Abu Mikhnaf report used as evidence (P333, P497, footnote 59).** The draft cited al-Hasan al-Basri's count of what was held against Muawiya. In al-Tabari, year 51, this comes «قال أبو مخنف عن الصقعب بن زهير عن الحسن» and uses the word «موبقة».
   - I took it out of the body, and the footnote now names Abu Mikhnaf and his standing.
   - The phrase «يذكرهما المسلمون… على أنهما خطأ» is softened, and P348 now says «الحالتين اللتين أُنكرتا».
3. **Hujr ibn Adi (P335, P389, footnote 62).** Aisha's objection was cited from al-Tabari, where it comes through Abu Mikhnaf. I re-sourced it to Ibn Saad's entry on Hujr: «بعثت عبد الرحمن بن الحارث… تسأله أن يخلّي سبيلهم».
   - Ibn Saad also says Hujr resisted the police with his men, said «إني على بيعتي لمعاوية لا أقيلها ولا أستقيلها», and that 70 notables of Kufa gave testimony against him.
   - So «أنكر ولم يخرج» is disputed. I added this and softened P389.
4. **Sayf ibn Umar used as a Book 5 reading (P319, footnote 50).** The draft said Uthman gave men a free choice about the sea campaign and that Muawiya took his family. That is Sayf's report, and Book 5's principles 13.4 and 13.5 built on it are now «خارج الحساب». The footnote now says so, and the authenticated basis is given as Bukhari 2788–2789 (Umm Haram).
5. **Misquotations corrected:**
   - P320: Ibn Abbas said «إنه فقيه» (Bukhari 3765), not «أصاب، إنه فقيه».
   - P212: Abu Bakr's speech reads «ما أطعت الله ورسوله…» (Ibn Hisham).
   - P323: corrected to the wording in al-Iqd al-Farid.
   - P214: Ibn Khaldun says the meanings of the caliphate lasted «لعهد معاوية ومروان وابنه عبد الملك وصدر من خلفاء بني العباس إلى الرشيد», with only the الوازع changing. He does not say they faded in the early Umayyad period.
   - P218: Ibn Taymiyya's actual position, «الخلافة واجبة، وإنما يجوز الخروج عنها بقدر الحاجة», and al-Mawardi's three positions are now given accurately.
6. **Al-Baladhuri on the Arabization of the diwan (P376).** The bribe was offered by Mardanshah, son of Zadhan Farrukh, after Zadhan was killed, not by «الكاتب الفارسي». Salih had first converted part of the accounts as a demonstration. The report is through al-Madaini, and I rewrote the paragraph to match.
7. **Other claims softened or corrected:**
   - P327: «سرجون… كاتبًا للروم» is not in the sources; corrected.
   - P431: the letter went to Hayyan ibn Shurayh, governor of Egypt (Ibn Saad).
   - P432: «عزل عمال الحجاج وحبس…» and the order not to execute anyone could not be confirmed as stated. I replaced them with Umar's documented advice to Sulayman (Ibn Abd al-Hakam).
   - P388: al-Tabari supports sending converts back to their villages. Keeping the jizya on them after conversion is not in that report, so the footnote now points to Dennett (1950).
8. **Restraint regarding the Companions (الإمساك):**
   - P296 states the restraint rule for Muawiya, citing Book 5 §1.5.
   - P235 adds Ibn Khaldun, «عدالته وصحبته مانعة من سوى ذلك», instead of looking for Muawiya's motive.
   - P219 now uses al-Hasan's own stated reason, «تركته لإرادة إصلاح المسلمين وحقن دمائهم» (Fath al-Bari 2704), instead of an inferred motive.
   - P334: «الغرض» is now «الأثر», with «لا يبحث في الباعث». Muslim 63 is added as evidence that the claimed lineage was objected to at the time.
   - P320 and P321: Ibn Taymiyya's statement is now framed as a comparison with the kings after Muawiya.
9. **New documentation added:**
   - Bukhari 3700 and 755 (Umar's will and the dismissal of Saad).
   - Al-Ismaili via Fath al-Bari on «سنة هرقل وقيصر», which is now also in the T9.5 source cell.
   - Al-Tabari, year 60, and al-Fakhri for the seal registry and the postal service.
   - Al-Baladhuri for the city of Wasit and the diwans.
   - Ibn Abd al-Hakam for Fatima's jewelry.
   - A cross-reference to Book 5, chapter 6.

**Principles downgraded (they need central recount)**
- **5.5** (the standing council of jurists) rests only on al-Waqidi. Both al-Tabari, year 87, and Ibn Saad give it through «محمد بن عمر».
- **5.8** (the pledge taken before the choice was announced: Sulayman's sealed letter and Raja ibn Haywa) also rests only on al-Waqidi, through al-Tabari, year 99, «محمد بن عمر».
- I changed the source cells T31.5.3 and T31.8.3 to «الثالثة من طريق الواقدي وحده؛ خارج الحساب» and noted al-Waqidi's standing in footnote 78. I did not change any counts.
- What needs recomputing: T31, P449, T35, P477–P482, T36, P452, the rows for 5.5 and 5.8 in T32, the T4 test (T28.4, P438, P491), and appendix (أ).

**What I could not fix, or left for the central agent**
- T35.5 still compares with Book 5 at «229 | 53% | 27% | 14% | 5%», and so do T4.1 and P479. P494 quotes «سبع عشرة بطاقة من عشرين». These are pre-revision Book 5 figures; the revised register has 205 counted principles. I left them for the central recount as instructed.
- T3 case 2 (Hujr) and principle 3.8 still read «لم يخرج», which Ibn Saad's account now qualifies. P349 now carries the scholars' interpretation, but the case's verdict in the tally may need review.
- Hasan al-Basri's sentence came out of P333, but the same kind of claim may come back in later parts.
- I could not verify the al-Jahshiyari and al-Qalqashandi references; al-Jahshiyari is not in the OpenITI files I could reach. I could not check the Ahmad 18406 wording (Hudhayfa) with hsearch, and Ibn al-Tiqtaqa's al-Fakhri is cited without an edition.
- The claim in P212 that Umar was questioned in the mosque, and the one in P285 about how Book 5 read the causes of the strife, have no footnote.
- The table of contents (P10–P56) still lists «الملحق (و): الإحالات التي تحتاج إلى مراجعة على المطبوع», which is production wording. It is for whoever owns that appendix, and the page numbers will change anyway.

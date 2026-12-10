## Part C (P1088–P1713, chapters 10–14 and the closing of Part 3): report

I wrote both output files, and the dry run applied every op with nothing skipped:
- `/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b6/ops_C_notes.json` holds 4 fixes to existing footnotes.
- `/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b6/ops_C_text.json` holds 128 ops:
  - 49 new footnotes: 41 on body anchors, 4 on table cells, and 4 that come with text replacements.
  - 6 plain text edits.
  - 73 empty table cells changed from «—» to «لا شيء».
- Dry run on a copy of new.docx: `fix_notes_id` reported 4 fixed and 0 skipped. `footnotes.py` reported 128 applied, 0 skipped, and 287 footnotes in total (234 + 53). After the run my range has 0 em dashes, and no paragraphs were inserted. The dry-run files are in `/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b6c/`.

### Most serious problems found and fixed
1. **P1275 and note 153, wrong collection.** The text says «وفي البخاري: ذروني ما تركتكم، فإنما هلك… بكثرة سؤالهم». That wording is Muslim 1337. Bukhari 7288 reads «دعوني ما تركتكم، إنما هلك… بسؤالهم». I changed the body to «وفي صحيح مسلم», rewrote the note (Muslim 1337, with Bukhari 7288 given as a close variant), and fixed table cell T65.12.2 to match.
2. **P1326 and note 158, wrong number.** The quoted wording «قام موسى النبي خطيبًا… إن عبدًا من عبادي…» is Bukhari 122 (كتاب العلم). Number 4725 has «إن موسى قام خطيبًا…». The note now cites 122 and gives 4725 as the second location.
3. **P1643 and note 178, wrong number.** The quoted «ما ينبغي لعبد أن يقول: إني خير من يونس» is the wording of Bukhari 3413. Number 3395 reads «لا ينبغي… أنا خير». The note now cites 3413.
4. **P1344, misattributed claim.** The text said «قال ابن حجر وغيره إن إنكار موسى كان في محله». The verified passage in فتح الباري (ج8, شرح الحديث 4725) actually says that Musa's promised patience meant following and accompanying al-Khidr, «لا الإنكار عليه فيما يخالف ظاهر الشرع». I rewrote the sentence to match and added the note.
5. **P1417, misquoted verse of poetry, no source.** The text had «ألم تر أن الله قال لمريم», attributed to «كتب الأدب». The source is الآلوسي on مريم 25, and the wording there is «أوحى لمريم». I fixed it and added the note.
6. **P1681, misplaced note 183.** The Hollander note («رصيد الاعتبار») was attached to the principles summary paragraph. I moved Hollander to P1642, where the concept is named, and repurposed note 183 for the transfer rule (ضابط النقل) in 14.14, citing القرطبي on ص 44.
7. **Documentation left in the body.** I moved these into footnotes:
   - P1654: «(الترمذي، 1331؛ أبو داود، 3582)», both verified.
   - Hadith numbers in table cells T65.12.2, T69.1.2, T73.9.2 and T84.9.2.
   - Hadith quotations in cells T67.3.1 (أبو داود 1960), T75.4.3 (البخاري 3668), T86.5.1 (البخاري 7308 ومسلم 1785) and T86.14.1 (البخاري 3693).
8. **Claims with no reference, now documented.** Each source was checked with tafsir.py, openiti.py or hsearch.py:
   - **Tafsir and Israiliyyat:**
     - شيخ مدين: ابن كثير، القصص 25.
     - عن جنب: ابن كثير، القصص 11.
     - لام العاقبة: القرطبي، القصص 8.
     - «لعل» as hope on the speakers' side: القرطبي، طه 44.
     - الضالين = الجاهلين: ابن كثير، الشعراء 20.
     - يوم الزينة: ابن كثير، طه 59.
     - غضب موسى: السعدي، الأعراف 150.
     - «سكت عنه الغضب» as metaphor: الزمخشري and ابن عاشور، الأعراف 154.
     - أحسّ: ابن كثير and القرطبي، آل عمران 52.
     - أبق: القرطبي، الصافات 140.
     - Ayyub's courtesy in his complaint: الآلوسي، ص 41.
     - The jurists' disagreement over the ضغث: القرطبي، ص 44.
     - The Dawud Israiliyyat (P1591) and the Ayyub Israiliyyat (P1664): ابن كثير plus أبو شهبة.
   - **Fiqh and creed:**
     - عصمة (P1590): ابن تيمية، مجموع الفتاوى، ج4، ص319.
     - أخف الضررين (P1358): السيوطي، الأشباه والنظائر.
     - «الخلاف شر» (P1288): أبو داود 1960.
     - The حديث الخضر saying «يرحم الله موسى…» (P1346): البخاري 122.
   - **Modern works:** I cited only works I could confirm.
     - DiMaggio & Powell 1983; Weick 1995 and 1984; Goleman 1995; Pearce & Conger 2003.
     - Owens, Johnson & Mitchell 2013; Senge 1990; Simon 1947 and Kahneman 2011; Morrison & Milliken 2000.
     - Greenleaf 1977; House & Howell 1992; Miller & Ross 1975; Edmondson 1999.
     - Reason 1997; Hollander 1958; Kruglanski & Webster 1996; Schön 1983.
   - **Cross-references to Books 1 and 2:** in P1126, P1180, P1232, P1289, P1378, P1453 and P1474. The chapter titles come from the Book 1 and Book 2 print files in `/home/user/Mgt/book/`.
9. **Softened claim.** P1607 said financial fraud «يبدأ في أغلب صوره بمستشار موثوق», which is unsupported. It now says «كثير من صور».

Other checks:
- **Quran wording:** all quotations in my range are OK or NOREF_OK. The 7 SHORT entries are single words.
- **Hadiths confirmed correct:** 2684, 2262, 4625, 3150, 3505, 3409 and 2731–2732.
- **Tafsir notes checked and correct:** notes 145 and 180.

### Principles removed or downgraded
None, and no tallies were touched. Nothing in the principle register rests on Israiliyyat:
- 14.9 is already downgraded because it rests on an interpretation; الرازي's view is now verified.
- 14.14 rests on the text of the verse, not on the report about Ayyub's wife.

### Not fixed, and why
- **Notes 140 and 150 (سيد قطب):** I could not verify them because the Zilal is not available in the tools. I left them as they are.
- **Note 186:** I left it as «ج8». OpenITI places the discussion at about pp. 303–304, but the page-marker convention there is uncertain. For the same reason, the فتح الباري note gives no page number.
- **General literature claims left without a source:** P1113, P1351, P1430, P1455, P1599, P1660, P1667 and P1676 (contract renegotiation). I found nothing I could confirm and they are low-risk, so I did not cite or soften them.
- **New sources for the bibliography:**
  - Arabic: الآلوسي، روح المعاني (دار الكتب العلمية 1415هـ); السعدي، تيسير الكريم الرحمن (الرسالة 1420هـ); السيوطي، الأشباه والنظائر (دار الكتب العلمية 1411هـ).
  - Modern works: all of the modern works listed in item 8 except Edmondson, DiMaggio & Powell, and Hollander, which the book already cites.
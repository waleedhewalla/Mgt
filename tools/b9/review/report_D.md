## Part D (P1218 to the end): report

**Output files**
- `/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b9/ops_D_notes.json`: 10 fixes to existing notes.
- `/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b9/ops_D_text.json`: 57 ops, 3 of them adding new notes.
- **Dry run:** I copied `new.docx`, ran `fix_notes_id.py` (fixed 10, skipped 0), then `footnotes.py` (applied 57, skipped 0). The file now has 268 footnotes.
- Register dumps and the comparison scripts are in `/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b9/D/`.

**Most serious problems found and fixed**
1. **Appendix ج did not match the revised registers.** All codes exist and map correctly. The chapter lists and totals match the governing-principles tables: 28/34, 25/31, 33/41, and 18 principles used in more than one chapter. But 27 of the 86 wordings were shortened or changed.
   - Some changes altered the meaning. For example, 7:8.4 dropped «الشهادة», and 6:17.1 was paraphrased. 5:10.12 dropped «يُحقق في الشكوى… بُرّئ علنًا».
   - All 27 cells now carry the full register wording.
   - P1397 no longer says the column follows the chapter text; it now states that the column is the register text.
2. **Book 5 principles 7.4 and 13.4 are «خارج الحساب»** (they rest only on Sayf ibn Umar), but they were presented as established.
   - Their cells are now flagged.
   - T183.1.1 now reads «28 (منها 2 خارج الحساب: 7.4 و13.4)». The counts themselves do not change.
   - **For other parts:** 7.4 is used in chapter 16 and 13.4 in chapter 18 (governing-principles tables). Those parts must flag them too.
   - Book 6 principle 14.2 is marked as merged with 3.9 and 10.2 in Book 6, chapter 19.
   - **Not removed or downgraded:** no principle.
3. **Quotes added from the register wording needed sources**, so I added three new notes:
   - 5:8.13, Umar's words «أتخافان…»: Bukhari 3700.
   - 7:11.5, «لا يحتكر إلا خاطئ»: Muslim 1605.
   - 7:5.3, the saying of Umar ibn Abd al-Aziz: Book 7, chapter 5.
   - 7:11.10 now quotes the verse as ﴿لِيَقُومَ النَّاسُ بِالْقِسْطِ﴾ [الحديد: 25].
4. **Production wording removed:**
   - «خريطة الكتاب، جدول خ.6» pointed to an unpublished planning document. Fixed in P1241, P1252 and P1298, and in notes 221, 222 and 227, which now point to table ك.2, the introduction and table 20.6.
   - P1300 said «تحتاج إلى مراجعة قبل النشر»; it is reworded as an instruction to readers.
   - P1522 said the indexes «وُلّدت آليًّا… وحدات»; reworded. The index column headers «الوحدات» are now «المواضع».
   - P1288 said «الكتاب الأخير», although the comparison book is still to come; reworded.
   - P1443 said «خريطة كتاب لم يُكتب بعد»; now «كتاب قيد الإعداد».
5. **Claims attributed to Book 8 were overstated (P1296, P1388; notes 226, 233).** The text said Book 8 «وجد أكثر الخلل في القيد بلا ضامن». Book 8's actual finding, in its conclusion under «الجواب», is tentative and based on six cases. Both paragraphs are softened and the notes now point there.
   - P1303 on Book 6 principle 18.13 is aligned with what Book 6 says (Luqman's counsel), and its note now names the chapter.
6. **Chapter 20, table 20.1:** the wording of 6:16.6 and 7:13.8 now matches the register.
7. **Other fixes:**
   - Notes 216 (EFQM's RADAR logic) and 217 (Deming's "Shewhart cycle") are made more precise.
   - Notes 248 and 255 had «الفصل العشرون»; now «العشرين».
   - Em dashes are removed from the reference entries for COSO and the ISO standards.
   - Drucker's 1954 publisher is corrected from Harper & Row to Harper & Brothers.
8. **Indexes:**
   - The verse index is correct against every verse reference in the text and notes. Its three empty «—» verse cells (البقرة 275 and 282, التوبة 60) now hold the verse wording.
   - In the models index, «نموذج المنطق» was corrected from ف17 to «ف3، ف17، ملحق ب».
   - All other model, hadith and term index entries are correct when spelling variants are counted.

**Checked and found correct, no change:** appendix أ (all 21 templates are identical to the chapter templates) and appendix ب (all 82 indicators match their chapters, and table ب.8 totals 82). There is no independent-review «حزمة» in this book. Every work cited in the current footnotes appears in the reference list.

**Could not fix (cannot insert paragraphs or table rows)**
- **Index rows needed:** the hadith index needs «لا يحتكر إلا خاطئ» (ملحق ج), and the verse index needs «الحديد: 25» (ملحق ج).
- **Same fixes needed in other parts:**
  - Notes 12 and 35 still say Harper & Row; they should say Harper & Brothers.
  - The em dashes in notes 17, 91, 128, 174, 198 and 206, and in the cover subtitle P4.
  - Note 214 (part C) still cites «خريطة هذا الكتاب، جدول خ.6».
  - Note 6 (part A) still says «خريطة كتاب لم يُكتب بعد».
- **References to add:** any work that other parts add in new footnotes must be added to the reference list centrally.
- **Not changed:** the glossary order puts «الاسم بلا قيد» after «الإنسان المسمى». Reordering would mean moving three footnotes, so I left it.
- **Numbers that depend on the Books 5–7 registers, for the central agent:** T183 (28/34, 25/31, 33/41) and P1406 (18 principles used in more than one chapter).
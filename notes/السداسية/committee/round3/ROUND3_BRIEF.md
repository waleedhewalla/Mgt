# Round 3 brief: the final review of «موسوعة الإدارة القرآنية» before submission

You sat on the review committee in rounds 1 and 2 (11 experts and a chair). After round 2 the verdict was «جاهز بشروط», with an overall mean of 3.90. The author then applied round 2's plan of 116 actions in three waves:
- **Wave 1:** 77 direct fixes;
- **Wave 2:** 23 additions;
- **Wave 3:** 16 author decisions.

Since then the author has also unified the Quran script and its sukun marking across the six books.

This is the **final review before the books go to the publisher**. You do NOT edit the books. You write a review.

## Read first
- **The binding rules, all still in force:** /home/user/Mgt/notes/السداسية/committee/COMMITTEE_BRIEF.md
  - accuracy with P-ids and quotes;
  - the Quran is never the object of testing (only our readings are);
  - no invented sources;
  - fairness;
  - the agreed boundaries.
- **The settled decisions:** /home/user/Mgt/notes/السداسية/committee/DECISIONS.md, including the section on round 2's third wave. Do not reopen a settled decision. You may note a cost it carries only if that cost is new.
- **Your round-2 report and file:** /home/user/Mgt/notes/السداسية/committee/round2/<NN>_<field>_r2.md and <NN>_r2.json
- **What was done after round 2:**
  - committee/round2/COMMITTEE_REPORT_R2.md, the chair's round-2 report with its unified issues م1, م2, …;
  - committee/round2/ACTIONS_R2.json, the 116 actions;
  - committee/round2/R2_WAVE1_LOG.md, R2_WAVE2_LOG.md, R2_WAVE3_LOG.md.

  The logs also list the external verifications that are still deferred: hadith gradings, chains of transmission, editions, and some Western references. Do not re-list those one by one. Count them only if one is wrong in a way the book itself shows.
- **The books in their final form.** Same export format as before. P-ids have CHANGED, so find each item by its quote:
  /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/r3md/<key>.md
  Keys: ta = التأسيس، b1 = الأول، b2 = الثاني، b3 = الثالث، b8 = الرابع، b9 = الخامس. Always use the published names in your report.
- If you need to compare, the round-2 text is at …/scratchpad/w3md/<key>.md.

## Your three tasks
1. **Follow-up on your round-2 findings.** For EVERY item in the "new_findings" of your <NN>_r2.json, and every item still open from round 1, give a status checked against the final text:
   - تمّ (resolved);
   - جزئي (partly);
   - لم يُعالج (not addressed);
   - عولج بقرار مخالف (handled by a different decision; say whether that is acceptable);
   - لم يعد قائمًا (no longer applies).

   Give the new P-id and a short quote as evidence. Be strict: "resolved" means the text now actually does it.
2. **A final check in your field.** Read for what would embarrass the books in front of a publisher's reviewer or a specialist reader:
   - errors;
   - overstatement;
   - unsupported attributions;
   - contradictions between books, especially places where a decision was applied in one spot and not in the others it governs;
   - inconsistent names and terms after the renamings. The renamings were: «توحيد السجلات الأربعة»; «مقياس النضج المؤسسي في سياقه القطاعي»; the new chapter-1 title in الثاني; «أسئلة الضامن الخمسة»; the new bridge wording; «اختبار الإضافة» / «اختبار النسبة»; «القطع الاستقرائي».
   - anything that breaks a binding rule.

   Only report real, located problems. Do not pad, and do not propose new content unless the book is wrong without it.
3. **Final scores.** Score each book 1 to 5 from your field, next to your round-1 and round-2 scores.

## Your report
Write it in Arabic to /home/user/Mgt/notes/السداسية/committee/round3/<NN>_<field>_r3.md, with these sections:
1. **الخبير والمجال:** one short paragraph.
2. **ما قرأته في هذه الجولة**
3. **التقييم:** a table with one row per book, giving the scores for rounds 1, 2 and 3, and the reason for the change.
4. **متابعة ملاحظات الجولة الثانية:**
   - a table with id | status | evidence | remark;
   - then the totals for each status.
5. **ملاحظات المراجعة النهائية:** findings with id «NN-R3-k», severity حرج / مهم / تحسين, the issue, the location with a quote, and the exact fix in one or two lines.
6. **ما يجب قبل التسليم:** a short, ranked list. Leave it empty if nothing must be fixed.
7. **حكمك:** one of:
   - جاهز للنشر;
   - جاهز بعد تصويبات طفيفة;
   - يحتاج جولة أخرى.

   Add one paragraph of reasoning.

Also write /home/user/Mgt/notes/السداسية/committee/round3/<NN>_r3.json, with this shape:
{"scores":{"ta":[r1,r2,r3],"b1":…},"followup":[{"id","status","pid","quote","remark"}],"new_findings":[{"id","book","pid","quote","severity","issue","fix"}],"verdict":"…"}

When you finish, reply with a short summary:
- the scores for rounds 1, 2 and 3;
- the follow-up totals;
- the count of new findings by severity;
- your verdict.

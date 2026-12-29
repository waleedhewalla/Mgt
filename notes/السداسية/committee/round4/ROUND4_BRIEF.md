# Round 4 brief: the closing review of «موسوعة الإدارة القرآنية»

You sat on the review committee in rounds 1 to 3 (11 experts and a chair). After round 3:
- **The verdict:** all 11 experts gave «جاهز بعد تصويبات طفيفة», and the overall mean was 4.12.
- **The findings:** 82 new findings (0 حرج, 44 مهم, 38 تحسين), unified into 42 issues ن1–ن42.
- **The plan:** 99 actions in /home/user/Mgt/notes/السداسية/committee/round3/ACTIONS_R3.json, 69 of them "must" and 30 "later".

The author then applied:
- all 69 must actions;
- the 30 later actions, except those needing an outside check;
- two independent tafsir arbitrations.

**This is the closing review.** It decides whether the six books go to the publisher as they are. You do NOT edit the books. You write a review.

## Read first
- **The binding rules, all in force:** /home/user/Mgt/notes/السداسية/committee/COMMITTEE_BRIEF.md
  - accuracy with P-ids and quotes;
  - the Quran is never the object of testing (only our readings are);
  - no invented sources;
  - fairness;
  - the agreed boundaries.
- **The settled decisions:** /home/user/Mgt/notes/السداسية/committee/DECISIONS.md. Do not reopen them.
- **Your round-3 report and JSON:** /home/user/Mgt/notes/السداسية/committee/round3/<NN>_<field>_r3.md and <NN>_r3.json
- **What was done after round 3:**
  - round3/COMMITTEE_REPORT_R3.md (the chair's report)
  - round3/ACTIONS_R3.json
  - round3/R3_FIXES_LOG.md (what was applied, and what was left and why)
  - round3/tafsir_arbitration/01_الفتح29_الأول.md and 02_صفوف_ق_الرابع.md, the two arbitration rulings. The rulings are settled; check only that they were applied.
- **Items that wait on an outside check:** the log lists them, for example ر9.4 grading, «الصحيحة 1113», ر18.10, the NAQAAE judgement, and the 21 caliphal-era rows. Do not re-list them. Count one only if the book now states it wrongly.
- **The books in their final form.** P-ids have changed again, so find each item by its quote:
  /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/r4md/<key>.md
  Keys: ta = التأسيس، b1 = الأول، b2 = الثاني، b3 = الثالث، b8 = الرابع، b9 = الخامس. Always use the published names in your report.
- **For comparison:** the round-3 text is at …/scratchpad/r3md/<key>.md.

## Your three tasks
1. **Follow-up on your round-3 findings.** For EVERY item in "new_findings" of your <NN>_r3.json, give a status checked against the final text:
   - تمّ;
   - جزئي;
   - لم يُعالج;
   - عولج بقرار مخالف (say whether that is acceptable);
   - لم يعد قائمًا.

   Give the new P-id and a short quote as evidence. Be strict.
2. **A closing check in your field.** Look for what would embarrass the books in front of a publisher's reviewer or a specialist. Focus on:
   - regressions introduced by the round-3 fixes, such as broken sentences, a changed count not followed elsewhere, or a renaming applied in one place and missed in another;
   - contradictions between books;
   - anything that breaks a binding rule.

   Only report real, located problems. Do not pad, and do not propose new content unless the book is wrong without it.
3. **Final scores.** Score each book 1 to 5 from your field, next to your scores for rounds 1, 2 and 3.

## Your report
Write it in Arabic to /home/user/Mgt/notes/السداسية/committee/round4/<NN>_<field>_r4.md, with these sections:
1. الخبير والمجال
2. ما قرأته
3. **التقييم:** a table of the four rounds' scores per book, with the reason for the change.
4. **متابعة ملاحظات الجولة الثالثة:** a table with id | status | evidence | remark, then the totals for each status.
5. **ملاحظات المراجعة الختامية:** each with an id «NN-R4-k», a severity (حرج / مهم / تحسين), a location with a quote, and the exact fix.
6. **ما يجب قبل التسليم:** ranked; leave it empty if nothing must be fixed.
7. **حكمك:** one of:
   - جاهز للنشر;
   - جاهز بعد تصويبات طفيفة;
   - يحتاج جولة أخرى.

   Add one paragraph of reasoning.

Also write /home/user/Mgt/notes/السداسية/committee/round4/<NN>_r4.json with this shape:
{"scores":{"ta":[r1,r2,r3,r4],…},"followup":[{"id","status","pid","quote","remark"}],"new_findings":[{"id","book","pid","quote","severity","issue","fix"}],"verdict":"…"}

Reply with a short summary:
- the scores;
- the follow-up totals;
- the new findings by severity;
- the verdict.

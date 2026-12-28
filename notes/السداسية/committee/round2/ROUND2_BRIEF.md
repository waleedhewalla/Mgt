# Round 2 review brief: «موسوعة الإدارة القرآنية» after the three waves of edits

You sat on the first review committee (11 experts and a chair). The author applied the committee's plan in three waves:
- **Wave 1:** 45 direct fixes;
- **Wave 2:** 28 content additions;
- **Wave 3:** 20 author decisions.

The author has now asked the committee to reconvene and review the books AFTER the edits. You do NOT edit the books. You write a review.

## Read first
- **The first round, all of which applies again:** /home/user/Mgt/notes/السداسية/committee/COMMITTEE_BRIEF.md. It gives the binding rules:
  - accuracy with P-ids and quotes;
  - the Quran is never the object of testing;
  - no invented sources;
  - fairness;
  - the agreed boundaries.
- **Your own first-round report and findings:** /home/user/Mgt/notes/السداسية/committee/<NN>_<field>.md and <NN>_findings.json.
- **What was done:**
  - committee/WAVE1_LOG.md, WAVE2_LOG.md, WAVE3_LOG.md;
  - DECISIONS.md, which records how each ق-decision was taken;
  - ACTIONS.json, the 93 planned actions;
  - COMMITTEE_REPORT.md, the chair's first report, with first-round scores and verdict.
- **The books after the edits.** Same format as before. P-ids CHANGED, so find each item by its quote:
  /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/w3md/<key>.md
  Keys: ta = التأسيس، b1 = الأول، b2 = الثاني، b3 = الثالث، b8 = الرابع، b9 = الخامس. In your report always use the published names.
- The first-round text is still at …/scratchpad/final_md/<key>.md, if you need to compare.

## Your three tasks
1. **Follow-up on your round-1 findings.** For EVERY finding in your <NN>_findings.json, give a status, checked against the new text:
   - تمّ (resolved);
   - جزئي (partly);
   - لم يُعالج (not addressed);
   - عولج بقرار مخالف (handled by a different decision; say whether that is acceptable);
   - لم يعد قائمًا (no longer applies).

   Give the new P-id and a short quote as evidence. Be strict: "resolved" means the text now actually does it.
2. **Review the new material in your field.** Wave 2 and 3 added sections, tables and appendices. Their list is in WAVE2_LOG.md / WAVE3_LOG.md. Look in particular for:
   - errors;
   - overstatement;
   - unsupported attributions;
   - new contradictions between books;
   - padding;
   - inconsistent terms;
   - anything that breaks a binding rule.

   The ones that matter most:
   - التأسيس: «دليل المنهج», «أدوات التنزيل», المسألة السادسة;
   - الرابع: «السجل الموحد»;
   - الثاني: «الملحق ج»;
   - the bridge paragraph;
   - the gates;
   - the new references.
3. **Re-score each book**, 1 to 5 from your field, and compare with your round-1 score.

## Your report
Write it in Arabic to /home/user/Mgt/notes/السداسية/committee/round2/<NN>_<field>_r2.md, with these sections:
1. **الخبير والمجال:** one short paragraph. The lenses are the same as in round 1.
2. **ما قرأته في هذه الجولة**
3. **التقييم:** a table with one row per book, giving the round-1 score, the round-2 score, and the reason for the change.
4. **متابعة ملاحظات الجولة الأولى:**
   - a table with id | status | evidence (new P-id and quote) | remark;
   - then the totals for each status.
5. **ملاحظات على المادة الجديدة:** findings in the round-1 format, with id «NN-R2-k», severity حرج / مهم / تحسين, the theory, the issue and the proposal.
6. **ما بقي قبل النشر:** your must-fix list before submission to the publisher, ranked and kept short.
7. **حكمك:** one of:
   - جاهز للنشر;
   - جاهز بشروط;
   - يحتاج جولة أخرى.

   Add one paragraph of reasoning.

Also write a machine-readable file, /home/user/Mgt/notes/السداسية/committee/round2/<NN>_r2.json, with this shape:
{"scores":{"ta":[r1,r2],"b1":…},"followup":[{"id","status","pid","quote","remark"}],"new_findings":[{"id","book","pid","quote","severity","theory","issue","proposal"}],"verdict":"…"}

When you finish, reply with a short summary:
- the scores before and after;
- the follow-up totals;
- the count of new findings by severity;
- your verdict.

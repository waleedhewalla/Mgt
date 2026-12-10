## Part E (P2338 to end): report

**Files**
- /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b6/ops_E_text.json has 218 ops: 15 new footnotes, 36 deletions (including whole tables T144, T178, T179, T180, T181 and T182), and the rest plain edits.
- /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b6/ops_E_notes.json has 3 fixes to existing notes: 224, 225 and 233.
- Generator script: /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b6/E_work/build.py

**Dry run:** fix_notes_id reported "fixed 3 skipped 0". footnotes.py reported "applied 218 skipped 0", with 249 footnotes afterwards. check_verses on the output shows no NOT_FOUND or SHORT in P2300 onwards, and there are no em dashes left from P2338 on.

**No principles removed or downgraded.**

### Most serious problems found and fixed

1. **The comparison with Book Five uses Book Five's old register.**
   - The revised Book Five (`book/…الخامس_المسودة_الثانية_بعد_المراجعة.docx`) now counts 205 principles. 24 were excluded as Sayf or al-Waqidi reports.
   - Its revised appendix D gives tool 110, ethical constraint 64, directional constraint 20, goal/reference 11.
   - Book Six still uses 229 = 122 / 62 / 33 / 12.
   - I updated the totals in T127, T136, P2403 and P2524 to the 205 basis, and added the exclusion to note 224.
   - **Still stale (needs recomputing centrally):** the pairwise comparison (T128, T189, P2404, P2406, P2585, P2959, and the "بين الكتابين" tables in the chapters of parts A–D).
     - 8 counterparts now have a different layer in Book Five: the pairs (Book Six → Book Five) 3.10→16.10, 4.8→6.5, 7.12→16.10, 12.2→5.12, 12.11→8.9, 13.3→8.10, 13.11→16.10 and 18.12→5.12.
     - 19 counterparts are now excluded in Book Five. For example 4.13, 6.6, 7.1, 7.6, 13.4 and 16.2 are Sayf or al-Waqidi.
     - So the figures 166 pairs, 62% agreement, and 29 higher / 34 lower no longer hold.
2. **Appendix C printed the reviewers' package in the book itself**: invitation letter T178, coding sheet T180, answer key T181, plus a timeline and report template. I cut it to a 4-section protocol: purpose, sample and reviewers (seed 19, 20/10/10/10), decision rules (P2911–P2915 kept, with a Cohen/Krippendorff footnote), and registration and publication. The registration date is left general ("مع إعداد هذه الطبعة"); the author has to decide it. Note 233 and P2527, P2552, P2632, P2642, P2884 and T200.11 now say "بروتوكول" instead of "حزمة". The ch19 sample table T130 is kept as the registered sample list.
3. **Production notes in the printed text:**
   - P2595–P2597 ("هذه مسودة ثالثة… قبل النسخة النهائية") rewritten as "ما يلزم بعد هذا الكتاب". T143 rows 1 and 8 were production tasks and are replaced.
   - The "أحاديث تحتاج إلى تحقيق" appendix (P2603–P2605, T144) deleted. Its hadiths were verified first; they are all covered by the hadith index.
   - P2630, P2571, P3030, P3162, P3173 and P2914 cleaned of production wording.
4. **Quran attribution errors:**
   - P2602 attributed ﴿هَٰذَا مِن فَضْلِ رَبِّي﴾ to Yusuf; it is Sulayman (al-Naml 40).
   - P2526 said "هارون الذي سكت عن العجل", which contradicts Taha 90 and 94. Now: he forbade it and stayed with the people, quoting Taha 94.
   - P2526 "يونس الذي لا يغادر موقعه قبل الإذن" reversed the story; rephrased.
   - T133.21 listed Adam among the counter-models for "وهم الدوام"; now Iblis in his whispering to Adam.
5. **Tally text contradicted the register (appendix D):**
   - P2376 said all 37 "unexplained" principles were partially specific. The register has 34 partial and 3 specific (3.8 is among them).
   - P2447 said 18 hidden principles are in the directional-constraint layer; it is 14, and the other 4 are specific.
   - Both fixed. T131 (53 / 34) matches the register.
6. **T189 was missing 3 counterparts.** 3.9, 10.2 and 14.2 have counterpart 3.19 (ethical constraint) in the chapter tables. Restored, so T189 now matches T128 (166 pairs, 103 at three levels, 86 at four).
7. **Wrong cross-references, all fixed:**
   - Appendix A's source table numbers were all off by one: P2668 should say 20.7, and P2687, P2692, P2721, P2771 and P2799 should say خ4.6, خ2.7, خ3.6, خ1.6 and خ5.7.
   - Appendix D captions had no numbers; now د.1–د.5, in the captions and in index rows T203.128–132.
   - P2491 cited "الفصل الثاني" and claimed it "agrees"; in fact chapter 19's result is qualified by it, and the sentence is rewritten.
   - P2541 claimed "5 to-God accountability principles in part 4"; the register has 3 to-God and 4 between people. Corrected.
   - P2540 said "14 functions"; Book Two has 14 chapters.
8. **Hadith index (T202):**
   - "ذروني ما تركتكم…بكثرة سؤالهم" is Muslim 1337; al-Bukhari 7288 has "دعوني".
   - "ما ينبغي…إني خير" is al-Bukhari 3413; 3395 has "لا ينبغي… أنا".
   - "قل: لا حول… فإنها كنز" is al-Bukhari 6384, not 4205.
   - "قام موسى النبي خطيبًا" is al-Bukhari 122.
   - **Footnotes in other parts that quote these hadiths (ch11, ch14, ch16, ch12) probably need the same fixes.**
9. **T@P3171 (Taha 25–27):** the quotation ran three verses together and failed the check. Now ﴿قَالَ رَبِّ اشْرَحْ لِي صَدْرِي ۝ وَيَسِّرْ لِي أَمْرِي﴾.

### Documentation added (15 footnotes)
- **Hadith:**
  - Abu Dawud 1960, «الخلاف شر»
  - al-Bukhari 3667 and 3668 (Umar and the verse)
  - al-Bukhari 3349 and 4625 (the words of Isa)
  - al-Bukhari 3150 and Muslim 1062 («رحم الله موسى»)
- **Quran:** Taha 122, al-Saffat 147, Sad 26, and Sad 17, 30, 44.
- **Series cross-references:**
  - Book One, chapters 3, 8 and 12
  - Book Two, chapters 5 and 13 and the book itself
  - Book Four, chapters 8 and 14 (note 225)
- **Cohen 1960 and Krippendorff 2018.**

### References list
- Every work cited in the existing 234 footnotes is in the list; none are missing.
- Completed the entries for Book One and Book Two (subtitles; "القاهرة، 2026م" assumed for Book One).

### Cannot fix here; must be done centrally
- **Table index T203:** rows 118 (خ6.2) and 124–127 (ج.1–ج.4) describe deleted tables and must be removed. I set T198.5 to "135 جدولًا" on that assumption.
- **Part A:** "حزمة المراجعة المستقلة" still appears in P49 (TOC) and T1.8.2, and must become "بروتوكول المراجعة المستقلة".
- **Chapter 19 tallies (196, 27/87/82 and the rest):** all checked against appendix D and consistent. They will need recomputing only if other parts remove principles.

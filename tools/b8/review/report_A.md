Part A (P0–P566) is done and the dry run applied everything with nothing skipped: fix_notes_id fixed 27 and skipped 0; footnotes.py applied 86 and skipped 0, giving 338 footnotes in the output.

**Files**
- /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b8/ops_A_notes.json: 27 fixes to existing notes.
- /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b8/ops_A_text.json: 83 text edits and 3 new footnotes.
  - New notes: Cohen 1968 on weighted kappa (P508), Fleiss 1971 (P519), and the IIA Three Lines of Defense paper, 2013, updated 2020 (P268).
- Dry-run output: /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b8A/work/out2.docx. No em dashes remain in P0–P566.

**Cover and production wording**
- P7 is now «الطبعة الأولى، 1448هـ / 2026م».
- P2 is now «تأليف: م. وليد عبدالله حواله».
- P4: I removed « — من موسوعة الإدارة القرآنية», matching the Book 5–7 covers. P0 already names the encyclopedia.
- «مسودة» is gone:
  - P72 now reads «حين صدرت هذه الطبعة».
  - The P83 heading is now «عن هذه الطبعة».
  - P84 is rewritten.
- The reference to the planning «الخريطة» is gone from P467 and note 7. That planning document is not in the book.
- Empty table cells now read «لا شيء» (T14.1, T30, T46).

**Most serious problems found and fixed**
1. **Book 2 title is wrong in every citation.** The draft cites «…: المؤسسة القرآنية من الإطار إلى الممارسة الحية». The real subtitle, per the Book 2 cover and Book 7's own citations, is «من الحوكمة القرآنية إلى قياس الأثر المؤسسي». I fixed the 8 notes in part A. There are 3 more outside my range: 1 in partC and 2 in partD, including the bibliography at P1597.
2. **The action cycle is misattributed to Book 1.** P288 gives a 10-step chain (معرفة، تثبت، تفكر، تشاور…). Book 1, chapter 12, has a seven-stage cycle: الاستشعار، التأطير الغائي، الشورى، التثبت، العزم، التوكل والتنفيذ، المتابعة والمحاسبة. The 10 labels come from Book 6's reading-protocol table (جدول 2.2).
   - I fixed P288, P290 and the T23 row labels, and put "الدورة السباعية" in P65, P117, P127, P271, T9.1 and T15.1.
   - B8 keeps «سلسلة الفعل» as its own name for the cycle (P74, P287, P1437, T128).
   - Book 1 chapter citations were off by one and are corrected: components are in ch11, the cycle in ch12, the null hypothesis in ch3.
3. **Revised Book 7 verdicts were misquoted.** Book 7 now reports 4 of 5 predictions held (2 with reservations) and 1 fell. P190 said 3 held, 1 fell, 1 pending. ت2 is +7.4, not +7.7 (T11.7). ت4 is «صمد بفارق هش», not «معلّق» (T11.9). P145 said Book 7 "erred then corrected" on ت2; the revised Book 7 only warns of that risk, so I softened it.
4. **Revised Book 5 numbers were out of date.** ت1 is now ~46%, not 47% (T11.1). For ت9, revised Book 5 gives 26% (Abu Bakr) → 44% (Ali), not monotonic. The draft said 21 → 36. I fixed P204, P206 ("دون 44") and T14.1 (44%).
5. **Several quotations of Books 3, 5 and 7 are not in those books.** I replaced them with the exact text:
   - Book 3: P118 (two quotes), P185 «فرضيات معلّلة ينتظرها المستوى السابع», P408.
   - Book 5: P207 «ترتفع في الفتنة خاصة، لا في الأزمات عمومًا».
   - The definition of القيد بالوجهة in P349 and P487. That definition was not in Book 5; Book 5's protocol appendix (ج) says «أن تُذكر العلة المتعالية في صياغة المبدأ…».
   - Book 7's «لمن تعمل الأداة؟» was not in Book 7; its glossary has «لمن تُستعمل، ولمصلحة من، ومن تحمي ممن».
   - Book 5's appendix is «الملحق (ج): بروتوكول المراجعة المستقلة»; there is no «جدول ج.1».
   - P498: Book 5 gives no time estimate for its package, so I removed «كما قدّرها الكتاب الخامس».
6. **Book 6 now publishes its constraint split principle by principle.** Its revised appendix (د) gives each principle its layer among the four. The draft said it did not: I fixed P337, P377 and T29.3.2, and P345 now quotes «غاية وقيمة ومرجع».
7. **Smaller fixes.**
   - P66: Book 4 has no layered register, and Book 7's «دائمًا» became «في الغالب».
   - P96 and P117: Book 4 did not classify into layers.
   - P157 and P297: Book 7's ch22 claims were softened to what it actually says.
   - P190: added Book 6's «ف ع 6.3».
   - T10.4: «سجلا فساد» became «سجلان للخلل».
   - T43: the nine criteria now carry Book 2's full names.
   - P485 and P487: the layer definitions are presented as built on Book 5's protocol.
   - P360: 63% and 75% (counted pairs) per revised Books 6 and 7.

All Quran quotations in part A were OK in verses.tsv. The modern references (Jensen & Meckling, Freeman, Meyer & Rowan, Yin, Ostrom, Cohen, Landis & Koch) check out.

**Principles removed or downgraded:** none.

**Numbers left for the central agent (depend on revised registers)**
- **Principle counts per book:**
  - T10.2 and T29.2 say Book 5 has 229; revised it is 205 counted plus 24 «خارج الحساب».
  - T10.4 says Book 7 has 191 (Book 7's own appendix figure, chapter 2 included), but T29.4 says 182. Revised Book 7 has 180 counted, with 5.5 and 5.8 out.
  - T31, T32, T34, P325, P355, P357, P369 and T54 (620, 302, 37 and the layer shares) all follow from these counts.
- **Layer shares in T12 and P195:**
  - Revised Book 5: 54 / 31 / 10 / 5% (110 / 64 / 20 / 11 of 205).
  - Book 6: 42 / 17 / 27 / 14%.
  - Book 7: 52 / 26 / 16 / 7% (93 / 47 / 28 / 12).
- **P351:** Book 5's ethical constraints are 64 counted, not 62.
- **Pairing counts:**
  - T29.3 says «181 زوجًا»; revised Book 6 has 166 pairs, 147 counted, 92 agreeing.
  - T29.4 says «146 نظيرًا»; revised Book 7 has 142 counted, 107 agreeing.
- **T14 rows 2–4** (Book 7 ethical-constraint share by part) need recomputing on the revised 180-principle register. P206 "نقصت في كل باب" depends on them.
- **T30.7 (شورى أُحد):** the component is given as الفعل الإداري. By the stated rule ("أول ما ذُكر في البطاقة") it should be القيم الحاكمة. This affects the component tallies.

**Could not fix inside part A**
- The TOC entry at P52 «الملحق (د): وثائق للمراجعة قبل الطبع» must match whatever part D names that appendix.
- Book 8's Appendix (أ) may still promise to split Book 6's constraints itself. With Book 6's own split now published, part D should align with the new P337 and P377.
- P82 and P469 depend on chapters 8–19 and were left as they are.
## Part B (P425 to P814): review and fixes done, dry run clean

**Files**
- `/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b9/ops_B_notes.json`: 15 fixes to existing footnotes.
- `/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b9/ops_B_text.json`: 36 ops. That is 29 plain edits (7 of them replace em-dash cells with «لا شيء») and 7 new footnotes.

**Dry run:** new.docx, then fix_notes_id ("fixed 15 skipped 0"), then footnotes.py ("applied 36 skipped 0", 272 footnotes). Nothing was skipped. Output is at `/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b9B/out2.docx`.

**What I checked**
- **Principle codes:** every Book 5, 6 and 7 code cited in tables T47, T49, T53, T61, T70, T77, T85 and T93, plus notes 80 and 120, against the revised registers (about 45 codes). All exist and their wording matches, with acceptable abbreviation. Two quotations were fixed:
  - T70.5: Book 7 8.4 reads «لا تُعلّق الشهادة والولاية…»; the draft had dropped «الشهادة».
  - T49: bare codes now name their book. 17.5 is Book 6, the rest are Book 5.
- **Verses:** all are OK in verses.tsv. P445 quoted a verse without marks; it now has ﴿﴾ and a reference, and passes check_verses.
- **Modern references:** Vroom/Yetton, Dalkey/Helmer, Janis, Porter ×2, Kaplan/Norton ×2, ISO 31000, COSO 2017, IIA 2020, Schmidt/Hunter, Spencer, Vroom 1964, Kerr, Lombardo/Eichinger, Kirkpatrick, Rothwell, ISO 9001, Deming, Womack/Jones and Schein are all correct as cited. The em dashes in the ISO and COSO titles became colons.
- **Laws:** Egypt Law 181/2018, Saudi M/19 of 1429, Saudi M/59 of 1426 and Egypt Law 13/2025 were checked against Book 8's own footnotes.
- **Hadith:** «من غش فليس مني» is Muslim 102 (verified with hsearch); a note was added to T93.2. Note 132 (the itqan hadith, Silsila 1113) was not verifiable with the tools here and was left as is.
- **Book 3 claim** (three constants: استخلاف، أمانة، مساءلة): confirmed in its chapter 13; note 104 completed.

**Most serious problems found and fixed**
1. **A principle that is out of count was presented as established.** P712 said the closed emergency-successor letter «تطبيق لمبدأ» Book 5 6.7. In the revised Book 5 register, 6.7 is «دون الثانية (الواقدي)؛ خارج الحساب». The text now says it is out of count and cited only as supporting evidence; note 120 says the same.
2. **Book 8 was misquoted several times:**
   - P522/P539 spoke of «آليات الانفصال الأربع». Book 8, table 20.3, has two established mechanisms and two proposed ones, the fourth resting on a single case.
   - P537 said the institutions Book 8 studied «سقطت في الغالب» because a constraint came apart from its tool. Book 8 has only six failure cases, fell short of its minimum, and left that prediction suspended. The sentence is softened and note 95 states the caveat.
   - P492 said Book 8 found that tools are added before their constraints and guards are removed. It actually records one reform (Kuwait Zakat House, 2025) and one proposed mechanism.
   - P722 attributed «شرط الواقف لا يُغيّر، لكن تفسيره يُكتب» to Book 8 chapter 7. That sentence is not there; the paragraph is rewritten to what chapter 7 actually says.
   - P793 said market oversight is «قوية» when the inspector does not profit. Book 8 chapter 8 says only that the constraint is protected, and states «النجاعة والقيد سؤالان».
   - P664 presented the «من يربح من الغرامة؟» tool as Book 8's invention. It is Book 7's tool, restated by Book 8.
   - Note 87 pointed to table 20.4 for the «لمن» question. That question is the definition of the direction constraint in Book 8 chapter 4.
3. **The tool's rule that strength and trustworthiness cannot offset each other** (T72.2) has no basis in Ibn Taymiyya, whom it echoes. His السياسة الشرعية (checked in OpenITI) says the two qualities rarely come together and that one should pick «أنفعهما لتلك الولاية». A note now says the rule is the book's own management design (a minimum for each, then weighing above it), not his position. A second note documents the definition of القوة and الأمانة in P617 from the same work.
4. **Other undocumented or overstated claims:**
   - P780: the plan-do-check-act cycle's origin is now attributed to Shewhart (1939), with Deming's PDSA (1993).
   - P718: Phillips's fifth level (return on investment) is distinguished from the framework's own "fifth level".
   - P805: Schein's levels are corrected (a slogan is an artifact; the reporting line reveals the actual assumption).
   - P705: Ibn Kathir and al-Saadi are cited on 2:124.
   - P501: Book 6 principle 17.1 is cited.
   - P701: «أكثر المؤسسات» softened to «مؤسسات كثيرة».
   - P453: Book 6 8.14 is about testing the other party's intent, not testing a market; the sentence is reworded.
   - P746 now matches P652 («نحو ربع حافزه السنوي»).
   - The 70-20-10 note now adds McCall et al. (1988) and says the percentages are not measured.

**Principles removed or downgraded:** none removed from this book's tables. Book 5 6.7 is no longer presented as an established basis (P712); this does not change any count here.

**Numbers that depend on registers:** none in Part B. P660 («أربع من ست») depends on Book 8's failure register, which I checked and found correct.

**No ten-book wording and no draft/production wording** found in this part.

**Not fixed, and why**
- P548's claims about penalties in the Egyptian consumer law and the Saudi anti-fraud law are left general. I could not confirm the exact article numbers, so note 98, which duplicates note 92, is unchanged.
- Note 97 (Three Lines Model) sits at the end of P543, after the book's own proposal rather than after «كما في نموذج الخطوط الثلاثة». The tools cannot move an existing footnote mark.
- For Book 3, I followed the series' «القاهرة، 2026م» pattern. Book 3's own title page gives no place of publication.
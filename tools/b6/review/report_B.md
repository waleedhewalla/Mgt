Part B is done: P632–P1087, chapters 6–9 and the closing of part 2. Both output files are written and the dry run applied everything with nothing skipped.

**Files**
- /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b6/ops_B_text.json has 119 ops: 48 new footnotes and 71 plain edits.
- /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b6/ops_B_notes.json fixes 9 existing footnotes (87–131 range).
- Dry run on a copy of new.docx: `fix_notes_id` gave "fixed 9 skipped 0", then `footnotes.py` gave "applied 119 skipped 0", and the footnote count went from 234 to 282. Running `check_verses` on the result shows no NOT_FOUND or REF_WRONG left in my range. The remaining SHORT entries are correct single words.
- No em dashes remain in my paragraphs or tables (T37–T60).

**Counts**
- **Quran wording:** P675 (Yusuf 50) was flagged because the mushaf writes «ٱلَّـٰتِي» with one lam. I changed «اللَّاتِي» to «الَّٰتِي» and it now passes.
- **Empty table cells:** 58 cells with «—» changed to «لا شيء».
- **Hadith numbers in tables:** four cells (T37.11.2, T37.12.2, T45.2.2, T45.4.2) now read «صحيح البخاري», with the numbers moved into footnotes and Muslim numbers added where they exist.
- **Inline verse refs:** «(ص: 35)», «(ص: 30)» and «(ص: 21–26)» changed to brackets so the later script converts them.
- **New footnotes (48):**
  - About 24 tafsir notes, each checked with tafsir.py or openiti.py (Ibn Kathir, al-Qurtubi, al-Tabari, Ibn Ashur, al-Razi, and al-Bidaya wa-l-Nihaya).
  - 13 modern works I could confirm (moral licensing, psychological safety, hubris syndrome, face-work, the Stockdale paradox, meaning of work, organizational integrity, dynamic capabilities, MBWA, procedural justice, voice, costly signaling).
  - 11 cross-references: book 1 chapters 5, 9, 10 and 12; book 2 chapters 4–6 and 8–12, including section 10.3 «خطة يوسف». I took the titles from book/*.docx and left out city and year because I don't know them.
- **Existing notes improved:** Muslim numbers added (151, 1652, 1733, 1720). The repeated «وأرقام الصحيحين…» sentence is removed from notes 89 and 113 only; part A keeps its own copies. Notes 98, 101, 108, 117 and 123 are corrected (see below).

**Most serious problems found (with evidence)**
1. **P836, al-Hasan al-Basri's saying:** it was quoted in a garbled form with no source. Replaced with al-Qurtubi's wording (al-Anbiya 78–79, «لولا هذه الآية لرأيت أن القضاة هلكوا، ولكنه تعالى أثنى على سليمان بصوابه، وعذر داود باجتهاده»), and the footnote notes al-Bukhari's mu'allaq in the chapter heading, كتاب الأحكام، باب متى يستوجب الرجل القضاء.
2. **P746, two misattributions:**
   - Al-Qurtubi does not say that «الادخار لا ينافي التوكل». What he says is that the verse is a basis for المصالح الشرعية, and that ﴿تُحْصِنُونَ﴾ allows holding food until it is needed.
   - The idea that the fifteenth year is not in the dream comes from al-Razi (with Qatada's «زاده الله علم سنة»), not Ibn Ashur, who calls it a بشارة. Text and note 101 are fixed.
3. **P709:** «أكثر المفسرين، ومنهم القرطبي» overstated the source. Al-Qurtubi reports this from «بعض أهل العلم», with a condition, and adds al-Mawardi's two views. Reworded.
4. **P831:** the "unbecoming" Israʼiliyyat are the stories of Sulayman's ring and the demon (Sad 34), not «فتنة الخيل». Ibn Kathir 38:34 says «وهذه كلها من الإسرائيليات». Fixed in the text and in note 108.
5. **P843:** the explanation of «قدّر في السرد» did not match the sources. Replaced with Mujahid's gloss as reported by Ibn Kathir (about the nail and the ring).
6. **P924 and note 117:** the ground for rejecting Alexander ("not a monotheist") is in Ibn Kathir's al-Bidaya («كان مشركًا») and in Ibn Ashur («كان وثنيًّا»), not in Ibn Kathir's tafsir. The Himyar and Persian views are now cited to Ibn Ashur (Tubba' Abu Karib, Afridun). «أكثرهم على أنه ملك صالح» is softened to «المشهور».
7. **P671:** «أظهر عند كثير من المحققين» is now concrete: Ibn Kathir explicitly prefers the cupbearer reading («هذا هو الصواب»), and Ibn Ashur allows both.
8. **P951:** al-Qurtubi's inference from Kahf 95 is restated accurately: the ruler protects people from the public funds he holds, and they make up any shortfall once he takes nothing for himself.
9. **P661:** the claim that the management literature has «no reference beyond conscience» is softened and cited (Paine 1994). «الذي بُني عليه الكتاب الأول» is changed to «الذي فصّله».

**Principles removed or downgraded:** none, so the tallies are unchanged. One note: Ibn Ashur says Dawud's reversal of his ruling "is not in the verse… so it should not be made a basis". I added this to P837 and stated that principle 8.1 rests on the verse together with hadith 3427 (Sulayman's ruling prevailing after Dawud's). Its judgment and level stay as they are.

**Not fixed, and why**
- **Book 5 «القوة والأمانة» (P700):** I could not find the chapter, because the book 5 file in the repository is an older edition. I left this to the existing register note 97.
- **Literature concepts in the principle tables:** most of the «في الأدبيات» column (scenario planning, institutional scapegoating, self-nomination and so on) is still uncited. I documented only the four T45 concepts and the concepts named in the body text.
- **Al-Bidaya:** cited by story name only, because the OpenITI copy's edition is not identified.
- **Book 1 and book 2 references:** these give no place or year, since I don't know them.
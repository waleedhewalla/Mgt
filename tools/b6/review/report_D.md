## Part D report (P1714–P2337, chapters 15–18 and the closings of parts 4–5)

The two ops files are written:
- `/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b6/ops_D_text.json` (144 ops)
- `/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b6/ops_D_notes.json` (8 fixes)

The dry run on a copy of new.docx ran clean: `fix_notes_id.py` fixed 8 and skipped 0, then `footnotes.py` applied 144 and skipped 0, and the footnote total went from 234 to 303. Paragraph IDs did not change. The generator and test outputs are in `scratchpad/b6D/` (`gen.py`, `out2.docx`).

### Counts
- **69 new footnotes**, all checked against the tools or against a reference I could confirm:
  - **Management works (about 40):** Janis, Padilla et al., Sonnenfeld, Weber, Nickerson, Staw, Arendt, Owen & Davidson, Arpan & Roskos-Ewoldsen, Collins, Carroll, Freeman, Festinger, Rosenzweig, Taleb, Grove, Morrison & Milliken, Schoemaker, Drucker, Adizes, Foster, Handy, Kahneman & Tversky, Rousseau, Kübler-Ross, Nemeth, Edmondson, Tedeschi & Calhoun, Heinrich, Schmidt & Hunter, Meyerson & Scully, Klein, Near & Miceli, Hirschman, Bezos, FM 6-0, Parkinson, Sinek, Porath & Pearson. The Nuremberg Charter, Article 8, and the 1950 Nuremberg Principles, Principle IV, are also cited.
  - **Tafsir claims (about 20):** Ibn Kathir, al-Qurtubi, al-Tabari, al-Baghawi, al-Alusi, and al-Raghib for «عبر».
  - **Hadith (6):** Bukhari 4625/Muslim 2860, Bukhari 3150/Muslim 1062, Bukhari 3667–3668, Bukhari 4986, and the three takhrij notes moved out of table cells (next item).
  - **Count of Fir'awn's name:** a note giving the 74 occurrences, which I counted in the Quran text.
- **Hadith numbers moved out of table cells (3):** T88.10.2, T99.5.2 and T107.16.2. Each cell now names the hadith, and the number is in a footnote.
- **8 existing footnotes corrected** (listed under the most serious problems below).
- **Em dashes:** all 67 cells in T88–T118 that held «—» now say «لا شيء». There are none left in the body text.
- **Quran wording:** nothing in this range is flagged NOT_FOUND. The only SHORT flags are single words (آلآن، فتية، يا بني…), and all are correct. The one verse I added (طه 36) checks OK.

### Most serious problems found
1. **Wrong hadith, wrong wording (P1968, note 200, T99.5).** The quoted text «قل: لا حول ولا قوة إلا بالله، فإنها كنز من كنوز الجنة» is the wording of Bukhari 6384, not 4205. Bukhari 4205 reads «ألا أدلك على كلمة…». The note now gives Bukhari 6384, with the wording his, and Muslim 2704.
2. **Prophet's dignity (P1739).** The text said Fir'awn mocked Musa for a speech weakness, as if this were a fact. Ibn Kathir (on al-Zukhruf 52) calls Fir'awn's claim «افتراء», because Allah answered Musa's prayer to loosen his tongue (Taha 36). I added that sentence and the note. Separately, P1726 and P1842 put prophets and tyrants side by side as «أخطأوا… أخطأوا». I reworded them to «عوتبوا فرجعوا / طغوا فلم يرجعوا».
3. **Wrong attribution (P2069, note 206).** The note credited al-Qurtubi with the view that the أوسط went along with the others after objecting. Al-Qurtubi does not say this; Ibn Ashur does (al-Qalam 17), so the note now cites him. In the same way, **note 207** credited Ibn Kathir with saying they were given a better garden. Ibn Kathir only gives two opinions; the report itself comes from al-Qurtubi, citing Ibn Masud. And **note 197** sent the reader to al-Tabari and Ibn Kathir for the names of the two men in the parable and the claim that they were brothers. That material is in al-Qurtubi and al-Baghawi.
4. **Claims stated as fact that rest on weak or Israiliyyat reports:**
   - **Cause of revelation of al-Kahf 28 (P1939, P2007, note 198):** Ibn Kathir gives it only as «يقال». The text and the note now say so.
   - **Dawud as «شاب من الصفوف» (P2155):** this comes from the Israiliyyat, as Ibn Kathir says on al-Baqara 251. It now reads «رجل من جنده», with a note.
   - **«ثم قُتل الرجل» (P2223):** the Quran does not say he was killed. The text now attributes it to the mufassirun, citing Mujahid through Ibn Kathir.
   - **The prophecy that drove Fir'awn (note 189):** I added that Ibn Kathir traces it to reports taken from Bani Israil, so nothing is built on it.
5. **Factual corrections:**
   - **Janis (P1735):** a leader announcing his view first is one of Janis's preconditions for groupthink, not one of its symptoms. Reworded.
   - **Owen & Davidson (P1773):** I could not confirm that they propose the institutional remedies listed, so the remedy is now attributed to the wider literature.
   - **حسبانًا (P1973):** «آفة أو صاعقة» became «عذابًا من السماء», following Ibn Abbas through Ibn Kathir.
   - **Surat al-Qalam (P2037):** «من أوائل ما نزل» now has a note citing al-Alusi. The note also records the minority view, through al-Qurtubi, that verses 17–33 are Medinan.
   - **Two softenings:** a vague «studies show» in P1950 and a «speak in the plural» claim in P2075 were reworded.
6. **Other note fixes:** note 190 now adds al-Tirmidhi's grading («حسن غريب») and Ibn Majah 4253. Note 214 now adds Muslim 1840.

### Principles removed or downgraded
None. I did not touch any register tally.

### What I could not fix, and why
- **Placeholder titles:** P1846/P1847 and P2258/P2259 each repeat the same title twice. This looks like a layout matter, so I left it.
- **No page numbers in footnotes:** none of the new tafsir notes gives a volume or page, because I could not check those. They cite by sura and ayah only.
- **Phrases left without a source:** «اختبار الصحيفة», «تحيز الحالة الطبيعية», «قول الحق للسلطة» and «الفجوة بين القول والفعل». They are general terms and none of them carries a principle on its own.
- **Nu'aym ibn Mas'ud (P2239):** the comparison rests only on Ibn Hisham (note 220). The text already flags that it needs checking.
- **Ibn Kathir's entry on al-Kahf 14 (note 213):** I left it as it is. I did not fully confirm that his entry states the «قومهم أو ملكهم» disagreement.
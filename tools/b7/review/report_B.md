## Part B report (P548–P893, chapters 6–9, closing of part 2, opening of part 3)

The two ops files are written. The dry run applied everything with nothing skipped: `fix_notes_id.py` fixed 23 notes, then `footnotes.py` applied 57 ops and the book now has 376 footnotes.

- `/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b7/ops_B_notes.json`: 23 fixes to existing footnotes.
- `/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b7/ops_B_text.json`: 57 ops, made up of:
  - 11 new footnotes;
  - 13 plain text and table-cell edits;
  - 33 table cells where the em dash became «لا شيء». No em dash is left in P548–P893 or T39–T73.
- The generator script is `/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/bBtools/mk.py`.

I checked the classical quotations against the texts in OpenITI (al-Tabari, al-Mawardi, Ibn Khaldun, Abu Yusuf, Abu Ubayd, al-Jahshiyari, Miskawayh, Hilal al-Sabi, Ibn al-Nadim, Ibn Qutayba, Qadi Iyad, Salih ibn Ahmad, al-Dhahabi, Ibn al-Athir, Ibn al-Jawzi, Ibn Khallikan, al-Maqrizi). The hadith were checked with `hsearch.py`. All six Quran quotations in my range are OK in `verses.tsv`.

### Most serious problems found and fixed
1. **P697, claim that no caliph imposed a creed again.** The text said no Abbasid caliph ever again tried to impose a creed on the scholars. But Ibn al-Jawzi's المنتظم (events of 433H) records the Qadiri creed being read in the diwan, with the jurists writing their signatures under it. I rewrote the sentence (no return to a mihna by prison and flogging; the Qadiri creed followed the scholars rather than overriding them) and added a footnote. P842 is softened to match.
2. **P697, what al-Mutawakkil banned.** It said he "forbade saying the Quran was created". Al-Tabari (events of 237H, not 234H) says he «نهى عن الجدال في القرآن». The text and note 135 are corrected.
3. **P753, Abd al-Hamid's letter.** The chapter said the letter "says nothing about what lies between the master and the people". Ibn Khaldun's full text says otherwise: «وليكن على الضعيف رفيقًا، وللمظلوم منصفًا», and the secretary is to steer his master away from wrongdoing «بألطف حيلة وأجمل وسيلة». Its other quotation («بهم ينتظم للملوك أمرهم») was also wrong; the letter says «بكم ينتظم للخلافة محاسنها». I rewrote it: the letter does restrain the master, but only through advice and gentle handling, with nothing to appeal to if he refuses. P769 is adjusted to match. Principle 9.7 still holds.
4. **P690, Ibn al-Muqaffa'.** He was not «كاتب في ديوان المنصور». Al-Jahshiyari calls him «كاتب عيسى بن علي», the caliph's uncle. Fixed, with a note.
5. **P586, Ibn Khaldun.** It said the sultan takes his power back from the vizier "by force". Ibn Khaldun says he may do so by killing or demoting the usurper, but «في النادر الأقل». Text and note 111 corrected (ch. 3, section 21).
6. **P763, Ibn al-Nadim.** He does not name Hunayn among the staff of Bayt al-Hikma; he names Sahl ibn Harun and «سلم صاحب بيت الحكمة». He also presents the dream as one cause among others. Fixed.
7. **Smaller wording fixes:**
   - P624: Umar's "guardian of the orphan" saying is not in Abu Yusuf's introduction, and the wording is now the source's.
   - P751: «أمر الخراج والأرض» is not in the letter; replaced with «قوام كتّاب الخراج».
   - P871: «وفي سبيل الله» was missing from Bukhari 2737.
   - P565: «قاضي المظالم» is now «ناظر المظالم».
   - P750: «أقدم ما بقي» softened to «ولعلها».
8. **P691, the Malik and Muwatta story.** Ibn Sa'd's version comes through al-Waqidi. The note now says so and states his reliability, as the house rules require; Qadi Iyad's several versions support the story's core.
9. **Notes corrected or completed:**
   - Exact section titles: Abu Yusuf (notes 114, 115, 117), Ibn Khaldun (111, 126, 139, 144) and the year in al-Tabari (135).
   - Ibn al-Athir added for Ali ibn Isa abolishing taxes in Mecca and Fars (note 107).
   - Ibn Khallikan's «أول من دُعي بقاضي القضاة» added (note 128); Salih ibn Ahmad and al-Dhahabi added for «أعطوني شيئًا من كتاب الله» (note 134).
   - The modern references had a stray ".," which is fixed. I dropped chapter numbers I could not confirm (Crone & Hinds, Zaman).
10. **New footnotes** at P560 (al-Jahshiyari), P565 (al-Mawardi's list of grievance cases), P626 (Abu Yusuf's ban on beating), P633 (Bukhari 3151 and Abu Ubayd on land grants), P751, P752 and P753 (the letter's text), P873 (the Nizamiyya in Ibn al-Jawzi; the Mansuri hospital in al-Maqrizi), plus the notes attached to the P690 and P697 edits.

### Errors in quoting Book Five (cells fixed; the tallies are for you to recompute)
Checked against the revised Book Five register:
- **T58.6:** Book Five's 9.14 is «قيد أخلاقي», not «قيد بالوجهة». Its relation now reads «مختلف الطبقة».
- **T63.4:** Book Five's 9.6 is «أداة», not «قيد بالوجهة». Its relation now reads «مختلف الطبقة».

The layer-agreement tallies were not recomputed, so the counts that depend on these two cells are now out of date:
- P721: should be 5 of 7, not "6 (86%)".
- P785: should be 6 of 7, not «كلها».
- T68.3, T68.4, T68.5 and T68.7, plus P823 and P824 (the 71% and 93% figures).

T66.7 also still uses the old Book Five figures (229 principles, 53/27/14/5%), before the revision to 205.

All other Book Five principle quotations and layers in T44, T51, T58 and T63, and the cross-reference notes 108, 109, 116, 131 and 146, are correct.

### Principles removed or downgraded
None.

### Not fixed
- The empty cells T68.5.1, T68.6.1 and T68.7.1 cannot be filled by the script, because there is no text to replace.
- I could not confirm that Hilal mentions the abolished market taxes (Ibn al-Athir was added instead), nor the chapter numbers in Kennedy, Bloom and Gutas (kept as they were).
- The editions cited for Ibn al-Athir, al-Maqrizi and al-Dhahabi are standard ones I chose, not ones taken from the author's own bibliography.
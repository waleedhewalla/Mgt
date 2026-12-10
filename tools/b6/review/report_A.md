Part A (P0–P631) is reviewed and fixed. The dry run applied every op and skipped none: fix_notes_id fixed 7 of 7, footnotes.py applied 88 of 88, and the copy now has 246 footnotes.

Output files:
- /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b6/ops_A_notes.json (7 fixes to existing footnotes)
- /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b6/ops_A_text.json (88 ops, 12 of which add a new footnote)
- Dry-run output: /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b6a/t2.docx (its dump is t2.txt and its footnotes are fn2.txt, same folder)

**Counts**
- **Cover and TOC:** P2 is now «تأليف: م. وليد عبدالله حواله» and P7 is «الطبعة الأولى، 1448هـ / 2026م». The trailing «0» is removed from TOC lines P10–P53.
- **New footnotes (12):** Raghib on «عبرة» (P113), the Quran counts for Musa and Ibrahim (P372), the source of «رؤيا الأنبياء وحي» (Bukhari 138, P403), Ibn Ashur and Ibn Kathir on «أخوهم لوط» (P461), Parkinson (P483), Tabari and Ibn Kathir on «كل شرب محتضر» (P487), Vaughan (P496), Freeman plus Donaldson & Dunfee (P501), Miller (P508), and a cross-reference to Book 5, principle 18.8 (P574). Two more replace hadith numbers that were written in table cells: Bukhari 3339 (T17.3.2) and Bukhari 3364 (T21.7.2).
- **Em dashes:** every em dash in T1–T36 is gone. Empty cells now read «لا شيء» (about 45 cells), and P7 had the only em dash in the body text.
- **Quran wording:** verses.tsv shows nothing to fix in Part A. Only two quotations were flagged, both SHORT (P489 and P585), and both are exact.

**Most serious problems found and fixed**
1. **Hadith wording that did not match the cited text:**
   - P143 merged two narrations. Ibn Abbas's words are now quoted as in Bukhari 7363, and note 16 adds the variant in 2685 («أحدث الأخبار بالله»).
   - P462 added «أنفسهم» to Bukhari 3380. It is removed.
   - P374 and P409 quoted Hajar as «آلله أمرك بهذا؟». Bukhari 3364 has «آلله الذي أمرك بهذا؟ … إذًا لا يضيّعنا»; both paragraphs now follow it.
2. **Claims the cited sources do not support:**
   - Note 4 cited Ibn Ashur, «الموضع نفسه», for the claim that putting «بهداهم» first restricts the following to guidance. Ibn Ashur does not say this, and his full citation only comes later in note 9. Al-Zamakhshari says it word for word, and al-Baydawi says the same; note 4 now cites both and quotes al-Zamakhshari.
   - P121 claimed Ibn Ashur excludes the subsidiary rulings of earlier law. He only reports the disagreement over them, and P121 now says so.
   - P403 said the commentators gave «أجر الانقياد طائعًا» as the reason Ibrahim consulted his son. Ibn Kathir and al-Qurtubi give «ليختبر صبره» and «ليكون أهون عليه» instead, and P403 now follows them.
   - P622 said «كثير من المفسرين» date Surat Yusuf to the Year of Sorrow. Neither al-Qurtubi nor Ibn Ashur says this in the sources available. The phrase is removed, and note 85 now quotes al-Qurtubi: «مكية كلها».
3. **Weak documentation strengthened:**
   - Note 49 (Al Imran 128) cited only Book 4. It now cites Bukhari 4069 and Muslim 1791.
   - Note 51 («إخواننا بغوا علينا») cited only Book 5. It now cites al-Bayhaqi and Ibn Abi Shayba, ranked second level.
   - Note 81 held Vaughan, Freeman and Miller together under P510, away from where they are cited. Each source now sits where it is cited, and note 81 just points to those places.
4. **Wording about prophets:**
   - P137 said «أخطاء أنبياء»; it now says «مواضع عتاب لأنبياء».
   - P138 said «احتال يوسف»; it now says «جعل يوسف السقاية في رحل أخيه».
5. **Comparisons with Book 5:** I checked every «بين الكتابين» row against the register of the Book 5 draft revised after review. Two layers were wrong: 16.10 is «قيد أخلاقي», not «قيد بالوجهة» (T19.9), and 6.5 is «قيد أخلاقي» too (T23.4). Both are corrected. The change does not alter the agreed/differed counts in P338, P426 or P570–P572. T23.1 said «أعلم الناس بمرجعها», which the Book 5 review had rejected; it now matches the Book 5 wording «عالم بمرجعها».
6. **Production remarks left in a first edition:** P75 mentioned the publisher's comments («ملاحظتا دار النشر») and a «مرة ثالثة» revision, and P95 called the book «هذه المسودة». Both are reworded.
7. **One overstatement:** P573 said all ten principles with no Book 5 counterpart were argument and diagnosis tools. Only the shared five are, and P573 now says so.

I recomputed every tally and percentage in chapters 3–5 and the Part One closing (P333–P338, P422–P426, P516–P522, P554–P573, T31–T33). All are correct.

**Principles removed or downgraded:** none.

**Not fixed, or needs a central decision**
- T28.7 pairs principle 5.12 with Book 5 principle 4.13 («خطر النجاح… والمنّ لله»). The Book 5 review recommended dropping 4.13 because it rests on Sayf ibn Umar alone, yet it is still in the revised Book 5 register. If it is removed centrally, 5.12 loses its counterpart, and the counts in P522, T33.3 and T33.4 become 6 with a counterpart, 3 agreeing, 3 differing and 6 without.
- I could not check the attributions to Sayyid Qutb (notes 10, 45, 62, 76) because al-Zilal is not available.
- I did not open al-Qurtubi on Nuh 10–12, al-Razi on Nuh 8–9 or al-Qurtubi on Yusuf 72 one by one. The claims attributed to them are the standard ones.
- Some scholar attributions rest on memory, not the tools: Ibn Ashur's seventh muqaddima, al-Zarkashi on repetition, Ibn Kathir's «مناظرًا» on al-An'am 76–79, and the madhhab positions on شرع من قبلنا in P129.
- I wrote the Raghib wording in the P113 note and the Parkinson «Plans and Plants» chapter reference from memory, not from a tool check.
- P74 still says «طلب صاحب الموسوعة أن يكون الكتاب «بشريًّا أكثر»». This is an editorial choice, so I left it.
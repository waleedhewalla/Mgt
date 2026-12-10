Part D (P1238–P1644, chapters 14–18 and the closing of part 4) is done. The dry run applied everything with nothing skipped: fix_notes_id gave "fixed 14 skipped 0", and footnotes.py gave "applied 96 skipped 0, footnotes now 384".

**Files**
- /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b7/ops_D_notes.json: 14 fixes to existing footnotes.
- /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b7/ops_D_text.json: 96 ops:
  - 19 new footnotes;
  - 30 text edits;
  - 47 empty table cells changed from "—" to «لا شيء» in T111–T153.
- Generator script: /tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b7D/mk.py

All Quran quotations in the range are OK in verses.tsv. After the dry run, no em dash is left in the part.

**Most serious problems found (checked against OpenITI texts)**
1. **P1396–1397, al-Izz and Qutuz.** The draft cites al-Subki for Qutuz gathering the scholars in 658 and acting on al-Izz's fatwa. That account is not in Subki's Tabaqat at all.
   - The verifiable source is al-Maqrizi, Suluk, events of 657. There the council sat before the boy sultan al-Mansur Ali, and al-Izz gave his conditions (an empty treasury, the emirs' gold belts spent, everyone dressed alike, each soldier left only his horse).
   - Qutuz then used that council to depose al-Mansur. Nothing in Maqrizi says the fatwa was carried out.
   - I rewrote the passage and note 249 to follow Maqrizi. I also made the carried-out claim conditional in P1429, P1466, P1602 and T153.1 (columns 4–5).
2. **P1262, Nizam al-Mulk.** The governor of Merv was his grandson Uthman ibn Jamal al-Mulk, not his son. The "inkwell and crown" reply, which the draft dismissed as rank-4 hearsay, is in Ibn al-Athir himself (events of 485, "ذكر مقتل نظام الملك"). P1267: the sultan died 35 days after him, not "in one month".
3. **P1329 and T119.2, al-Adid's family.** Maqrizi's Itti'az dates their arrest to 6 Sha'ban 569, not 567.
4. **P1316.** Maqrizi's Khitat gives no year for the Egyptian mukus. It says Saladin abolished them "when he took sole control", worth 100,000 dinars a year. The pilgrims' tax is in Suluk under 572.
   - Ibn Jubayr reports it in his account of Egypt, not Mecca.
   - Notes 228 and 229 are fixed.
5. **P1319, Jerusalem.** Ibn Shaddad has the terms of surrender but not the release of the poor. Ibn al-Athir has the 40 days and Balian paying 30,000 dinars for 18,000 people. Note 230 is rebuilt accordingly.
6. **P1326.** Ibn Shaddad's wording is "47 Nasiri dirhams and one piece of gold". It sits in his chapter on religious duties (zakat), not in the account of his death (note 236).
7. **P1459, Ibn Hazm (Talkhis).** He does not say the taifa kings gave the jizya "to Jews and Christians". He says they levied a head-tax on Muslims like the dhimmis' jizya and gave it to their troops, and that they sought Christian help. Rewritten; note 262 now has vol. 3, pp. 173–176.
8. **P1389, Qalqashandi.** The edition has 14 volumes, not "more than 14". The offices fall into two classes, swords and pens, and the pen class covers chancery and religious posts. P1390: Baybars built the Dar al-Adl below the citadel in 661 (Khitat); the hall Qalqashandi describes is the later great iwan.
9. **Dates.**
   - The Mamluks ended in 923, not 922 (P1382).
   - The Ottomans took Syria in 922 and Egypt in 923 (P1510). "The longest-lived" dynasty is softened to "one of the longest".
   - "A thousand years" between Abu Yusuf and the malikane becomes "more than nine centuries" (P1534, P1597).
10. **P1317.** Umar ibn Abd al-Aziz's "داعيًا لا جابيًا" was written to one governor, of Egypt. It now cites Ibn Sa'd.
11. **P1541.** "الأسلمة الشكلية" is a term from Book Two (chapter 13). Book Six (chapter 21) gives it a criterion. The text and note 287 are corrected.

New notes for undocumented claims include Bosworth (CHI 5), Rabie 1972, Holt 1986, Petry 1994, Ashtor 1973, Goitein, Jensen & Meckling 1976, Mawardi's chapter 17 on iqta, Ibn Taymiyya's Siyasa, the Khitat (Dar al-Adl, the Salahiyya khanqah, the Nasiri rawk), Ibn Shaddad on the Acre winter departures, and Ibn Idhari for the year 316.

**Book Five cross-references (checked against the revised register)**
- T145.3: Book Five principle 5.12 is «أداة», not «قيد بالوجهة». I fixed the cell and its relation, and P1554 now names only 18.4 as differing. **Still to recompute centrally:** P1554 «خمسة (56%)» becomes six of nine (67%), and P1612 «29 (69%)» changes too.
- T116.2: Book Five principle 7.1 is «خارج الحساب» (from Sayf). I marked this in the cell. P1286 «تسعة… ستة (67%)» needs to be recomputed centrally.
- T123.8: the wording of 13.12 is corrected.
- All the other cited Book Five principles match the register in both wording and layer.

**Principles removed or downgraded:** none. Principles 16.6 and 16.7 still stand on Maqrizi's record of the fatwa. Only the claim that it was enforced is dropped, which affects T153.1 and P1602; P1602's statement that the test held is not changed.

**Not fixed, and why**
- Existing English notes book-wide read "Press., pp." / "Nicolson., ch." (a stray full stop). This is best fixed with one regex centrally.
- The Lambton page ranges (notes 214, 216, 217) and the Siyasatnama chapter numbers (notes 215, 219–221, 223) cannot be checked here, since the Bakkar translation is not in OpenITI. I left them as they were.
- Al-Adil's release of captives is attributed to al-Imad via Abu Shama, but the Rawdatayn file I had available did not contain it. The release now rests on Imad via Abu Shama, as the draft had it.
- Sa'id al-Andalusi is not in OpenITI. The new P1454 wording («علوم الأوائل»، «تحببًا إلى عوام الأندلس», medicine and arithmetic kept) is from memory, so check it against the printed text.
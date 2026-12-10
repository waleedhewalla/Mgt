## Part E report (P1645 to end)

**Output files** (in `/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/b7/`):
- `ops_E_notes.json`: 24 fixes to existing footnotes.
- `ops_E_text.json`: 288 ops. These are 10 new footnotes, text edits, deletions, the reference-list reshuffle, index fixes and 138 em-dash cells changed to «لا شيء».
- `ops_E_notes_crosspart.json`: 31 note fixes that sit in parts A to D. I did not apply them; the coordinator should.

**Dry run:** I ran new.docx through `fix_notes_id` (24 fixed, 0 skipped) and then `footnotes.py` (288 applied, 0 skipped, footnotes now 375). The cross-part file also dry-runs clean (31 fixed, 0 skipped).

### Most serious problems found and fixed
1. **Wrong attribution to Book Six.** The text said this book "found" that the neutral wording of principles hides their direction, and offered that back to Book Six as a finding. Book Six already reached that conclusion in its chapter 9 and added a rule that the neutral wording must keep the text's reference to God. Book Seven did not follow that rule. P1891 and P1924 are rewritten to say so, with a footnote to Book Six. P2003 is also corrected: formal Islamization (الأسلمة الشكلية) was first set out in Book Two, chapter 13; Book Six gave the criterion.
2. **Ibn Khaldun as a judge (P1746 to P1748, P1765).**
   - The claims that witnesses were "selling testimony" and muftis "ruled for whoever paid" are not in the Ta'rif. The text now gives what it actually says (forgery and fraud, witnesses sheltering behind emirs, muftis giving each litigant what he wants).
   - The claim that al-Maqrizi said the same was unsourced; I replaced it with إنباء الغمر, vol. 1 p. 291, where Ibn Khaldun punishes two contract notaries for a forged waqf sale.
   - رفع الإصر, p. 234, gives a different cause for his first dismissal (a quarrel with al-Rakraki), so the verdict on that case now carries «بتحفظ». The case is renamed «تزوير الشهود والموقعين…» in all four places it appears.
   - Biographical dates (six terms as judge, death in office in 808) are now sourced to إنباء الغمر vol. 2 p. 323 and رفع الإصر pp. 233–235. "Four and a half centuries" after Ali b. Isa is corrected to about five.
3. **Ibn Jama'a (P1665).** He gives three ways an imamate is contracted, not two. I added his line "ولا يقدح… جاهلًا أو فاسقًا"; the paragraph numbers in his edition are verified.
4. **Ibn Taymiyya.**
   - The quoted list in P1669 is corrected (مرافقة، غير ذلك، عداوة بينهما).
   - The "fees are injustice" claim in P1671 is replaced by what the text says (three kinds of public funds; non-Shari'a levies are agreed to be unlawful).
   - The "just state" saying is one he quotes as a common saying («يُروى/قيل»), not his own: Majmu' vol. 28 pp. 63 and 146.
   - Citations moved to the Ministry edition of 1418هـ, which has verifiable page numbers.
5. **Other source checks.**
   - Ibn Khaldun (P1736): the "tools remained" reading is now marked as the book's own reading, and his actual words are quoted.
   - al-Mawardi: "موضوع" corrected to «موضع», and "seven conditions, among them" added.
   - Muqaddima: notes cited «المقدمة الأولى» for the passage on why historians err. That passage is in the opening of Book One (p. 46). The note on the vizier's takeover is now chapter 21, and the jibaya note now cites chapter 38.
   - Abu Yusuf: there is no «فصل في القبالات»; the right section is «في تقبيل السواد», pp. 119–120. In P624 (part B), Umar's "guardian of the orphan" saying is in a later section (p. 46), not in the introduction. P624's text needs «ويروي فيها» changed to «ويروي في الكتاب».
6. **Al-Hasan (P2011).** "He gave up his right" judged intentions. It is now the Bukhari hadith of al-Hasan reconciling the two parties (no. 2704), with a footnote.

### Appendix (و) and production wording
- **Hadith (table و.3):** all eight numbers verified with hsearch, and the existing notes were already correct.
- **Ibn Khaldun and al-Mawardi:** chapter titles and pages verified from OpenITI. al-Mawardi is the same Dar al-Hadith edition the book cites. For the Muqaddima I switched to Shehada's edition (Dar al-Fikr 1408), which is already in the reference list.
- **Other sources, pages added in the cross-part file:** Abu Yusuf, Abu Ubayd (athar 712), Ibn Abd al-Hakam (p. 137), Miskawayh (vol. 6 pp. 129–132), al-Maqrizi (vol. 2 pp. 289–291), منهاج السنة (vol. 6 p. 232), مجموع الفتاوى (vol. 35 p. 18). All are from editions matching the cited ones.
- **Appendix (و) deleted:** paragraphs P2238–P2263, tables T242–T245, and the TOC line P54. Note 365 is rewritten, and «ملحق و» is removed from the indexes. Table-index rows 221–224 are reused for tables ف.1–ف.4.
- **Production wording removed:** P1849, P1850, P1936, P1938, P1952, P1983, T175.3, T191.2, T215.14, P2272, P2386 and P2387; P1949 is deleted.

### Indexes and references
- **Persons index:** Ibn Taymiyya +ch10; Ahmad b. Hanbal +ch20, +ch22; Malik +ch16; al-Qalqashandi +conclusion of Part 5. Abu Bakr loses ch5 (that is Abu Bakr b. Hazm). al-Maqrizi loses ch20. al-Wansharisi is located in ch17.
- **Verse index:** المائدة 32 +ch21.
- **References added or changed:** both Ibn Hajar works (إنباء الغمر، رفع الإصر); Ta'rif (Dar al-Kutub al-Ilmiyya ed.) and Siyasa editions updated; Abu Ya'la gets ط2. The two Ibn al-Muqaffa entries are merged to free a paragraph.

### What needs the coordinator
1. **Darwish entry removed.** My reshuffle overwrites the Darwish Muqaddima entry (old P2305). That is only safe if the cross-part Muqaddima notes are applied: 6, 10, 18, 21, 41, 105, 111, 126, 139, 144, 208, 240, 257.
2. **Two foreign references need new paragraphs.** I could not insert them.
   - `Becker, C. H. (1906). Arabische Papyri des Aphroditofundes. Zeitschrift für Assyriologie, 20, 68–104.` goes before Bell (P2350). It is cited in note 19 but missing from the list.
   - `Jensen, M. C., & Meckling, W. H. (1976). Theory of the firm: Managerial behavior, agency costs and ownership structure. Journal of Financial Economics, 3(4), 305–360.` goes after İnalcık 1980. Agency theory was undocumented; I added it to note 359 and a new note in P1730.
3. **Other parts.**
   - T121.8 (part D) still has «ويُراجع ما بعده في المصادر»; my mirror cell is fixed.
   - Part A's P7 and P87–P89 still have «مسودة».
   - Abu Ya'la al-Farra' appears in ch19 but has no row in the persons index; I could not add a row.
4. **Counts to recompute if other parts change totals:** T246.8 is now «225 جدولًا». The reference count is replaced by «ستة أقسام».

No principles were removed or downgraded. I did not recompute any Book Five or Book Six comparisons.
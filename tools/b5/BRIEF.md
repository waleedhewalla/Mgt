# Writing brief: Book Five «الإدارة الراشدة: هل بقي النموذج بعد صاحبه؟»

You are writing chapters of the fifth book of «موسوعة الإدارة القرآنية» by م. وليد عبدالله حواله. Four books are already published. This book follows Book Four («الإدارة النبوية في السيرة») and answers the question it closed with: did the model survive its founder? The book covers thirty years of the Rightly-Guided Caliphate, from Abu Bakr to the peace of al-Hasan (11–40 AH). The author chose this scope.

## Read first
1. **The plan:** `/home/user/Mgt/notes/خطة-الكتاب-الخامس.md`. It is binding. It covers each chapter's content, the source ranks, the method for the fitna, the QSA-R card and the QLT-R test.
2. **The style guide:** `/home/user/Mgt/notes/دليل-الأسلوب-المرجعي.md`. Also binding.
3. **Model chapters:** Book Four's sources in `/home/user/Mgt/tools/b4/src/`, for example `01_ch01.md`, `10_ch10.md` and `13_ch13.md`. Copy their structure and voice:
   - opening verse;
   - opening questions or a diagnosis;
   - numbered sections (X.1 …) with subheadings;
   - one or two tool tables;
   - one or two figures;
   - the window «من الواقعة إلى المؤسسة»;
   - the null-hypothesis paragraph;
   - the chapter's QSA-R card as a table;
   - a closing summary that hands over to the next chapter.

   Do NOT copy their citation style; see Footnotes below.
4. **The framework's terms:** QMF's eight components and the seven-stage cycle. Take them from the table «عُدّة الإطار في صفحة» in `tools/b4/src/01_ch01.md`. The author's methodology on the types of Prophetic action is in `tools/b4/METHOD_TASARRUF.md`.

## Output
- One markup file per chapter: `/home/user/Mgt/tools/b5/src/<NN>_ch<NN>.md`, where NN is the two-digit chapter number. Use the same markup as Book Four; the syntax is in the docstring of `tools/b4/build_b4.py`. Write `@part` only in the first chapter of each part.
- A sources log beside it: `<NN>_ch<NN>.sources.md`. It is a table of every verse, hadith, report and quotation, with columns:
  - the text;
  - the source and its exact place;
  - the rank (1–4);
  - how you verified it (tool and location).

## Footnotes: the publisher requires all documentation in footnotes
The running text carries **no** inline documentation. Every source goes in a footnote marker `⟦…⟧`, placed right after the words it documents. The build turns each marker into a real footnote.
- **Verse:** `﴿…﴾⟦سورة الحشر، الآية 7.⟧`. Inside a verse, use the Quran text exactly as given by `qfind.py`, in standard (not Uthmani) spelling, as in Book Four. For epigraphs, use `@verse ﴿…﴾ | الحشر: ٧`; the build moves that reference into a footnote.
- **Hadith or athar:** `«…»⟦رواه البخاري (7207).⟧`, with the standard number from hsearch.py (for Muslim, Abd al-Baqi numbering). Keep any grading you rely on: `⟦رواه أبو داود (4607)، والترمذي (2676) وقال: حديث حسن صحيح.⟧`.
- **Sira and history:** `⟦ابن سعد، الطبقات الكبرى، ترجمة عمر بن الخطاب.⟧`, `⟦الطبري، تاريخ الرسل والملوك، حوادث سنة 21هـ.⟧`, `⟦أبو عبيد، الأموال، باب …⟧`. Give the chapter or year heading you found the text under. Give volume and page only if you read them in the text.
- **Modern works:** `⟦Weber, M. (1922/1978). Economy and Society. University of California Press.⟧`.
- **Wording inside markers:** never use the characters ⟦ or ⟧ inside a note. No em dash anywhere.

## Verification FIRST (the books were sent back once for this)
Before you write a quotation, a report, a number or an attribution, find it in a source available here and record where. The tools are in `/home/user/Mgt/tools/print/`; their use is described in `BRIEF.md` there.

| Source | Where to find it |
|---|---|
| Quran | `qfind.py` |
| Hadith of the nine books | `hsearch.py` |
| Tafsir | `tafsir.py` |
| Classical books, including the sira, history and the books of amwal and kharaj | `openiti.py list <repo> <filter>`, then `get`, then grep |

The classical books you will need most, with their OpenITI repositories:
- al-Tabari, Tarikh: 0325AH, filter `Tabari.Tarikh`.
- Ibn Sa'd: 0250AH, `IbnSacd.TabaqatKubra`.
- Khalifa ibn Khayyat: 0250AH, `Khayyat`.
- Abu Yusuf, al-Kharaj: 0200AH, `Kharaj`.
- Abu Ubayd al-Qasim ibn Sallam, al-Amwal: 0225AH, filter `Amwal`.
- Ibn Zanjawayh, al-Amwal: 0275AH.
- al-Baladhuri, Futuh and Ansab: 0300AH.
- Ibn Abi Shayba, Musannaf: 0250AH, `IbnAbiShayba.Musannaf`.
- Abd al-Razzaq, Musannaf: 0225AH.
- Ahmad, Musnad: 0250AH, `IbnHanbal`.
- Ibn al-'Arabi, al-'Awasim min al-Qawasim: 0550AH, `CawasimMinQawasim`.
- Ibn Kathir, al-Bidaya: 0775AH.
- Ibn Hajar, Fath al-Bari: 0875AH.
- al-Nawawi, Sharh Muslim: 0700AH.
- al-Mawardi, al-Ahkam al-Sultaniyya: 0450AH.
- Ibn Khaldun, Muqaddima: already downloaded; the path is in tools/print/BRIEF.md.

What to do when you cannot verify:
- If you cannot find something, do not write it as fact.
- If a report is famous but not found, either drop it or state it carefully without quotation marks: «ويُروى في كتب التاريخ أن…». Give its rank, and add a footnote saying where it is reported, if you found that.
- Use WebSearch only for modern works' publication facts.

Source ranks and the fitna, as in the plan:
- Rank 1 (the Sahihs, the Sunan, and the Musannafs with sound chains) alone establishes a fact that a principle is built on.
- Tabari's reports through Abu Mikhnaf or Sayf ibn Umar are never a basis. If you mention one, name the transmitter in the footnote and say how the hadith critics grade him.
- In the chapters on Uthman and Ali, judge structures and decisions. Never judge the Companions' intentions: «الإمساك عما شجر بينهم».
- Honour the Companions on first mention in each chapter (رضي الله عنه).

## Length and style
- Each chapter runs **2800–3300 words**, counting tables and figures; the footnote markers do not count.
- Every rule in Book Four's brief applies:
  - average sentence length 18–28 words;
  - 6–12 questions per 1000 words;
  - no em dash;
  - none of the banned terms;
  - contemporary management terms are a lens, not an anachronism;
  - name modern theorists with their year in a footnote.
- The null hypothesis of this book is Weber's routinization of charisma (Weber, 1922). Add Selznick's institutionalization (1957) where relevant. Answer it honestly in each chapter.
- In the QSA-R card (ten fields, see the plan), field 5 «نوع الامتداد» classifies the case as one of:
  - **اتباع** (following an existing Prophetic practice);
  - **اجتهاد في التطبيق** (applying a principle by independent reasoning);
  - **إنشاء** (creating something new).

  State the indication that supports the classification, and any point of disagreement.

## Checking before you hand in
- Run `python3 /home/user/Mgt/tools/b5/check5.py <your file>` and fix what it reports. Its length limits were set for Book Four, so a chapter of up to 3300 words is fine here.
- Test-build your file: `python3 /home/user/Mgt/tools/b5/build_b5.py /tmp/test_<NN>.docx <file name>`. The second argument is the file name only, as in `src/`. The build must complete.
- Every verse you quote must pass: `python3 /home/user/Mgt/tools/print/check_verses.py /tmp/test_<NN>.docx /tmp/v.tsv`. NOT_FOUND or REF_WRONG means you must fix the verse.
- Do not edit files outside `tools/b5/src/<your files>`.

## Final message
A few lines:
- the word count of each chapter;
- the check results;
- anything you could not verify and how you handled it.

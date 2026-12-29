
Survival Math: A Canadian Open Text
Andrew Lee, BEd, BN, MN, RN, CCN(C) - Open Source Nursing - CC BY-NC-SA 4.0
First Edition, December 2026

THE BOOK (web)
  index.html                               contents page (start here). On the site
                                           the book's address is /Survival_Math/
  SM01 ... SM15 .html                      the 15 chapters
  SMA_Titrated_Infusions_by_Weight.html    Appendix A, for RN students
  SMB_Other_Ways_to_Do_the_Math.html       Appendix B: dimensional analysis, and
                                           ratio and proportion, beside this book's way
  Survival_Math_Formula_Sheet.html         formulas, conversions, rounding, red flags
  Survival_Math_Glossary.html              every key term, with the chapters that use it
  Survival_Math_Index.html                 topics and drugs, with links to the sections
  Survival_Math_For_Instructors.html       a 12-week plan, what wrong answers mean, and
                                           a count of every question (online only)
  SM01 ... SMB _Lecture_Presentation.pptx  lecture slides with speaker notes, one file for
                                           each chapter and appendix. They are built from
                                           the finished chapters: _tools/deck_kit/README.md
Keep all the .html files in one folder. They link to each other by file name.
The folder sits inside the website folder: links to the site's home page,
errata and accessibility pages go one level up (SITE in _source/lib.py).
Each file is self-contained (styles, fonts and scripts are inside it).

THE BOOK (print)
  Survival_Math.pdf                        the print version, with the appendices. The
                                           practice tools are online only.

THE SOURCE (_source folder)
The chapters are generated, so that every worked example and answer key is
computed and checked by the build, not typed by hand. The web pages and the
PDF are built from the same chapter files, so they always match.
  build.py          builds every chapter, the appendix, the contents page,
                    the formula sheet, the glossary and the index
  pdf.py            builds the PDF from the same chapter files
  capture.py        used by pdf.py to read the chapters
  lib.py            shared page shell, number formatting, question builders,
                    the book-wide notes on the examples, the references (REFS)
                    and the AI-use, review, acknowledgement and version notes
                    (MAKING). When someone reviews the book, add their name,
                    role and the date to "Review" in MAKING.
  ch01.py-ch15.py   one file per chapter: the text, examples and questions
  appA.py           Appendix A, for RN students
  appB.py           Appendix B, other methods. chain() in lib.py multiplies its
                    fractions and checks that the units cancel.
  sets.py           the second practice set for every chapter, the cases built
                    from a chart, an order and a label, the mixed reviews and
                    Form B of the Survival Test. build.py adds them to the
                    chapters, after each chapter's own questions.
  check_fresh.py    stops with an error if a practice question reuses the
                    numbers of a worked example or of another question
  drill.py          Endless Practice (Chapter 15, online only): the drugs, labels
                    and numbers it picks from, and the answer to every one
  decks.json        slides and size of each presentation, written by
                    _tools/deck_kit/math_finish.py. The pages take their links from it.
  slips.py          reads each solution, makes the common mistakes on purpose, and
                    gives the page one sentence for each wrong number
  teach.py          the page for instructors. It counts the questions itself.
  find.js           the "Find a topic" box on the index and glossary pages
  bookindex.py      the index: a list of topics and drugs. The build stops if a topic is
                    not in the section that the list gives. pdf.py finds the page
                    numbers itself. If a page moved, it builds the PDF twice.
  check_drill.py    asks the finished page every Endless Practice question and
                    compares its answers with drill.py
  engine.js         the in-page engine: navigation, questions, practice tools
  extra.css         Survival Math styles added on top of the site styles
  pdf/fonts         the fonts the PDF uses (Atkinson Hyperlegible, SIL OFL).
                    SMMicro holds one letter, the micro sign, which Atkinson lacks.
  figures.py        draws the teaching figures, at least one a chapter, and the
                    cover. They are vector drawings (SVG), so they stay sharp at
                    any size. The web pages and the PDF use the same drawings.
                    They are narrow so that text fits beside them: in a
                    chapter file, <div class="sm-wrap"> lets the text flow
                    around a figure, and beside(example, figure) stands a
                    worked example next to its figure.
                    Every number in a figure comes from a worked example in its
                    chapter. If you change the example, change the figure too.
                    To look at all of them on one page, from _source:
                      python figures.py preview.html
  art/              the earlier pixel-art figures and badges, with the Aseprite
                    scripts that drew them. Kept for reference. The build does
                    not use them.

To rebuild after an edit (Python 3.10 or newer):
  1. Save any current chapter page from opensourcenursing.ca as a single .html
     file, for example Ch19_Hypertension.html. The build copies the site's
     style blocks (colours, fonts, buttons) from it.
  2. In PowerShell, from the _source folder:
       python build.py Ch19_Hypertension.html out
  3. If you changed or added a question:
       python check_fresh.py Ch19_Hypertension.html
  4. Copy the new pages from out to the Survival_Math folder. The PDF takes
     its formula sheet from there.
     If you changed drill.py or engine.js (needs: pip install playwright):
       python check_drill.py ..\SM15_The_Survival_Test.html
  5. For the PDF (needs: pip install weasyprint), after step 4:
       python pdf.py Ch19_Hypertension.html Survival_Math.pdf
     For a quick look at a few chapters, set ONLY first (PowerShell):
       $env:ONLY = "4 5"     and afterwards     Remove-Item Env:ONLY
     Worked examples never split over two pages. Each one has its steps in two
     columns, so that it stays short.
     On Windows, WeasyPrint also needs the Pango libraries. Follow the Windows
     steps in WeasyPrint's install guide, or point WEASYPRINT_DLL_DIRECTORIES
     at a folder that holds them.
If a number in a chapter file is changed so that an answer no longer matches,
the build stops with an error instead of writing a wrong answer key.

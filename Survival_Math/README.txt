
Survival Math: A Canadian Open Text
Andrew Lee, BEd, BN, MN, RN, CCN(C) - Open Source Nursing - CC BY-NC-SA 4.0
First Edition, December 2026

THE BOOK (web)
  index.html                               contents page (start here). On the site
                                           the book's address is /Survival_Math/
  SM01 ... SM15 .html                      the 15 chapters
  SMA_Titrated_Infusions_by_Weight.html    Appendix A, for RN students
  Survival_Math_Formula_Sheet.html         formulas, conversions, rounding, red flags
  Survival_Math_Glossary.html              every key term, with the chapters that use it
Keep all the .html files in one folder. They link to each other by file name.
The folder sits inside the website folder: links to the site's home page,
errata and accessibility pages go one level up (SITE in _source/lib.py).
Each file is self-contained (styles, fonts and scripts are inside it).

THE BOOK (print)
  Survival_Math.pdf                        the print version, with Appendix A. The
                                           practice tools are online only.

THE SOURCE (_source folder)
The chapters are generated, so that every worked example and answer key is
computed and checked by the build, not typed by hand. The web pages and the
PDF are built from the same chapter files, so they always match.
  build.py          builds every chapter, the appendix, the contents page,
                    the formula sheet and the glossary
  pdf.py            builds the PDF from the same chapter files
  capture.py        used by pdf.py to read the chapters
  lib.py            shared page shell, number formatting, question builders,
                    the book-wide notes on the examples, the references (REFS)
                    and the AI-use, review, acknowledgement and version notes
                    (MAKING). When someone reviews the book, add their name,
                    role and the date to "Review" in MAKING.
  ch01.py-ch15.py   one file per chapter: the text, examples and questions
  appA.py           Appendix A, for RN students
  sets.py           the second practice set for every chapter, the cases built
                    from a chart, an order and a label, the mixed reviews and
                    Form B of the Survival Test. build.py adds them to the
                    chapters, after each chapter's own questions.
  check_fresh.py    stops with an error if a practice question reuses the
                    numbers of a worked example or of another question
  engine.js         the in-page engine: navigation, questions, practice tools
  extra.css         Survival Math styles added on top of the site styles
  pdf/fonts         the fonts the PDF uses (Atkinson Hyperlegible, SIL OFL).
                    SMMicro holds one letter, the micro sign, which Atkinson lacks.
  figures.py        draws the 15 teaching figures, one for each chapter, and the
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
  5. For the PDF (needs: pip install weasyprint), after step 4:
       python pdf.py Ch19_Hypertension.html Survival_Math.pdf
     For a quick look at a few chapters, set ONLY first (PowerShell):
       $env:ONLY = "4 5"     and afterwards     Remove-Item Env:ONLY
     Worked examples never split over two pages: two in a row stand side by
     side, and one alone has its steps in two columns.
     On Windows, WeasyPrint also needs the Pango libraries. Follow the Windows
     steps in WeasyPrint's install guide, or point WEASYPRINT_DLL_DIRECTORIES
     at a folder that holds them.
If a number in a chapter file is changed so that an answer no longer matches,
the build stops with an error instead of writing a wrong answer key.

# Improvement log, started December 23, 2026

Andrew asked for a repeating loop: suggest an improvement to opensourcenursing.ca, make it, begin again.
Everything below is in the working folder only until Andrew says to publish it.

1. **Offline use.** `sw.js` stored `/index.html` and `/ehrsim.html`, which Cloudflare redirects, and a browser refuses a
   stored redirect. Pages are now stored under their real address, so stored pages and the simulator open without internet.
   New `offline.html` lists the pages stored on the device.
2. **One footer.** Search, Errata, Accessibility, About and the game pages have the homepage's footer and underlined
   links (`site_footer()` in `optimize_site.py`).
3. **Search.** Short words match whole words only ("MI" gave 897 pages, now 53). Short forms, everyday words and brand
   names find each other (`SAME` in `search.html`). Misspelled words are corrected. Reference lists come last.
4. **Broken link.** Chapter 25's answer explanation linked to "Introduction" with the wrong address. All 1,972 section
   links on the site were opened in a browser; this was the only one that failed. (The med-surg PDF still has the old
   link until it is next rebuilt.)
5. **Continue reading.** Chapters remember the last page opened (`PLACE` in `optimize_site.py`, on the device only), and
   the homepage lists the last three with pages read and a "Clear the list" button. New visitors do not see it.
6. **Lab values.** Appendix A has a "Find a lab test" box, its chapter numbers are links, and it is in the site search.
7. **Search results open at the words.** A result opens the chapter at the first match and highlights them all, until the
   reader moves to another page (`FOUND` in `optimize_site.py`). "Tylenol" lands on "acetaminophen".
8. **Next chapter.** The last page of a chapter only had "Previous". It now links to the next chapter of the book
   (`next_chapter()` in `optimize_site.py`); Survival Math runs on into its two appendixes.
9. **Reference page in search.** Usual values, abbreviations, types of evidence and the glossary of Clinical Nursing
   Skills are now found by the site search.
10. **Safer clean-up.** `optimize_site.py --prune` did not know that the PNUR backup pages use the books' pictures. It does now.
11. **From one chapter to all.** Under "Search this chapter", a link takes the same words to the search of all three books.
12. **Corrections log.** The Errata page has 328 rows. It can now be narrowed by book and by words such as "chapter 6".
13. **Rosie's Rounds** now shows a preview picture and title when its link is shared, like every other page.
14. **Progress on the chapter lists.** "5 of 15 pages read" beside chapters the reader has started, in all three books.
15. **App menu.** `manifest.json` (for people who install the site on a phone or computer) now has shortcuts to search,
    all three books and the simulator.
16. **Printing.** The lab table prints on 2 pages (it was 4). Practice questions print two or three to a page without
    their buttons: the first set of seven sample chapters took 51 pages, and now takes 27. No question is cut in two.
    The chapter name is printed once, not twice.
17. **Question style in Clinical Nursing Skills.** Calculation, put-in-order and drop-down questions now have the same
    look on screen as the other questions.
18. **Finding the other books.** The "Page not found" page now links to all three books, and the homepage description
    that search engines show names all three. "Home" and "All Chapters" on the chapter list and lab table are underlined
    links at the top, as on the site's other pages.
19. **Questions to go over again.** In Medical-Surgical Nursing and Clinical Nursing Skills, the case and practice pages
    now end with a list of the questions the reader has missed in that chapter. Each one links to the question. It leaves
    the list when it is answered correctly. Nothing is sent anywhere: the answers stay in the reader's own browser.
20. **Reference links.** All 2,860 outside links were opened. Seven sources in Medical-Surgical Nursing had moved, and
    were changed to the same document at its new address (Chapters 1, 2, 5, 9 and 14). These did not open for the
    check. That does not prove that a page is gone, so open each one by hand before replacing a source:
    - Canadian Blood Services, Clinical Guide to Transfusion (Med-Surg Ch. 6, 20 and 30; Clinical Skills Ch. 14 and 20):
      KEEP these references. On December 23, 2026 `blood.ca` said that some online services were temporarily unavailable
      because of a cybersecurity incident. Test the links again when the site is back (updates: `at.blood.ca/updates/`)
    - Emergency Care BC summaries (Med-Surg Ch. 19, 22 and 32): the site refuses automated checks (403), so they may open
      for a person
    - Scottish naloxone page: a search result says that it was withdrawn and replaced (Med-Surg Ch. 10)
    - NCSBN newsletter, Winter 2019 (Ch. 19); CIHI news release (Ch. 10); hand hygiene posters and ISMP Canada
      definitions, now in French only at the new address (Ch. 1); `cnpea.ca` report (Ch. 8)
    - Photo page on Flickr for the insulin syringe (Clinical Skills Ch. 13)
    - No answer, tried twice: `mmiwg-ffada.ca` (Ch. 2), `old.epuap.org` (Ch. 10), `nacblood.ca` (Ch. 30),
      `guidelines.redcross.org` (Ch. 16)
21. **Medical-Surgical glossary online.** `medsurg-glossary` lists the book's 1,388 key terms with a box to find one and
    links to the chapters. It was only in the PDF. `_tools/medsurg_pdf/make_medsurg_glossary.py` makes it from the
    chapters, so run that after key terms change. The chapter list links to it.
22. **EHR simulators, screen readers.** Headings on the opening screen and unit pages now have the right level, and the
    footer is marked as page information. Nothing looks different. Same change in `ehrsim.html`, `ehrsim-fr.html` and
    `loyalist.html`. All 102 simulations were started, opened to every chart tab and ended with their debrief.
23. **Faster first search.** The search index (2 MB to download) now starts to load when the reader goes to a search box.
    On a simulated 4 Mbps phone, results came 0.4 s after Enter instead of 4.9 s when typing took 5 s. A reader's device
    also keeps only the newest index now; before, it kept every old one (7 MB each).
24. **Small phones.** Every page of every chapter (1,253 pages) was measured at 320 px and at iPad width. Three spilled
    sideways on a small phone, and no longer do.
25. **Heading levels for screen readers.** 52 of 404 sample pages skipped a heading level. The shared script now corrects
    the levels on every chapter page. An automated check (axe) of those 404 pages finds no faults in light mode; in dark
    mode, before this fix, it found nothing else.
26. **Survival Math PDF for screen readers.** The rebuild of December 22 had left out the PDF's tags, so a screen reader
    could not follow the headings, tables or lists. They are back, with the same pages, words and links (now 3 MB). The
    build stops if they are ever missing again. Run it with: `pdf.py <any chapter.html> <out.pdf>`.
27. **Accessibility statement.** Brought up to date. All 1,234 chapter pages were checked in both themes with no WCAG A
    or AA failure. Empty table corners and boxes with the same spoken name were fixed.
28. **Simulators for screen readers.** Inside a shift, headings no longer skip a level, the patient's name is announced as
    the heading of the chart, and the hand-off text box has a spoken name. The opening screens, the unit list and all 13
    chart tabs of one patient have no faults in light or dark, in `ehrsim`, `ehrsim-fr` and `loyalist`. Nothing looks
    different.
29. **Homepage titles on phones.** "Medical-Surgical Nursing:" fits on one line at 390 px, and on narrower phones it no
    longer breaks at the hyphen.
30. **Keyboard.** 22 pages were walked with the Tab key alone. In about 50 chapters the first Tab skipped the top of the
    page, and "Skip to content" threw the reader back to the front page of the chapter. All 73 chapters now start at the
    top and stay on the page. On the homepage it keeps your view and no longer hides the heading.
31. **Back returns to your place.** In 70 of 73 chapters, Back, Forward and reload went to the top of the section. They
    now return to the line you were reading (kept only in that browser tab). Tested in all 73 chapters, and with real
    clicks at iPad and phone size.
32. **Mixed Practice (new page, `mixed-practice`).** Random sets of 10, 25 or 50 questions across chapters, by book, unit
    or part, with or without RN-only questions. Each answer gives the chapter's own rationale and a link back, and the end
    lists the missed ones. 738 of the 1,658 nursing questions make sense away from their chapter, 67 of them calculations
    (added as improvement 39 and marked the way the chapters do it). Cases and bow-ties stay in the chapters. The set
    works offline after one visit. `optimize_site.py` rebuilds the bank from the chapters, so there is nothing to maintain.
    Linked from the med-surg "Back of the Book" list and the Clinical Skills contents page, not the homepage.
33. **Chapters open without jumping.** The footer used to show first and the text moved as it was arranged (0.13 to 0.29
    on Google's layout-shift scale, where under 0.1 is good). It is now 0.01 or less in all 73 chapters at phone and iPad
    size. On a slow phone the text shows about 0.3 s later, already in place. If a script fails, it still appears after 2 s.
34. **Search finds the site's own tools.** "Simulator" used to give eye disorders, and "quiz" and "lecture slides" gave
    nothing. When the search is the name of a tool (glossary, lab values, simulator, games, slides, checklists and so on),
    a line above the results links to it. Ordinary searches look the same as before.
35. **Start a practice page over.** Answers are kept between visits, but only 5 of 73 chapters could clear a whole page.
    Now, when two or more questions are answered, every chapter shows "Clear them and start over": above the questions when
    you come back to a page, below them while you work. The 5 chapters with their own reset button keep it. Tested by
    answering, leaving, clearing and reloading in all 73.
36. **Whole-page accessibility check.** The check in 27 looked at the main area only. Three pages of every chapter were now
    checked whole, with header, menu and footer, in light and dark at desktop and phone width. The hidden chapter heading
    moved into the header, and three chapters had small structure faults fixed. No faults remain.
37. **Simulators open without jumping.** The footer now waits for the opening screen, in all three files. All 102
    simulations were started, opened tab by tab and taken to the debrief again, with no errors.
38. **PDFs match the website again.** The med-surg book and units 1, 2, 3 and 6 were rebuilt with the corrected links.
    Compared with the old files page by page: the same page counts and words, apart from the link addresses.
39. **Calculations in Mixed Practice.** 67 typed-number questions joined the bank. All 67 were answered in the browser,
    right and wrong, and every verdict was correct.
40. **Windows high contrast.** Labels on line drawings in Clinical Skills (the catheter parts, for one) vanished
    because the white behind them turned black. Drawings keep their white backing now, enlarged or not, and the open page
    is ringed in the chapter menu.
41. **"Questions I missed" in Mixed Practice.** A missed question is kept on the reader's own device and offered as a topic
    until it is answered right. The topic shows only when there is something in it.
42. **One citation style.** Med-surg chapters cited themselves in several ways, and chapters 2 and 36 not at all. Every
    nursing chapter now gives the same APA form with its own address, not the homepage. All 73 chapters have a Copy button that
    keeps the italics. Made by `osn-cite` in `optimize_site.py`; the PDFs are unchanged.
43. **Search knows brand names.** Keflex used to show "reflex", Dilantin showed "dilation", and most brand names found
    nothing. 76 names in `SAME` in `search.html` now lead to the generic name used in the books, and the results line gives
    both ("7 pages match keflex or cephalexin"). Corrections prefer common words. The books' text was also checked for
    misspellings: none, apart from the original titles of credited pictures.
44. **Print one part of the Clinical Skills reference page.** The usual values printed as 69 sheets, because all six parts
    printed together. Each part has its own Print button now (the usual values are 6 sheets). Tables that scroll sideways on
    a phone can be reached by keyboard, there and on the med-surg competency map.
45. **Wide tables by keyboard, in every chapter.** On a 320-pixel phone 44 of the 1,031 tables scroll sideways, and 37 of
    those could not be reached with the keyboard. All 44 can now, and each is announced by its caption (`osn-reach`).
46. **"Report a mistake on this page".** A link in every chapter's footer opens the reader's own email program with the book,
    chapter, page and address filled in, and quotes any words they had selected (`osn-report`). Nothing is sent by the site.
47. **Chapter PDF button in Clinical Skills.** The 20 chapter PDFs were linked only from the book's contents page. Each
    chapter now offers its own beside "Start reading", where med-surg chapters have their slides (`osn-pdf`).
48. **Page turns no longer glide in six chapters.** Med-Surg 15, 23, 24, 28, 29 and 31 scrolled up to each new page, and
    Chapter 28 did so even for readers who ask their device for less motion. All chapters now open a page at its top.
49. **"In the other books" on each Summary page.** Only 2 of the 73 chapters linked to another book. Now 72 list one to four
    matching sections: the diabetes chapter leads to glucose testing, insulin pens, treating hypoglycemia and correction
    scales. The matches are in `_tools/other_books.json`, easy to change, and the build stops if a section title is gone.
50. **"Read more" at the end of a simulation.** No simulator linked to the books. Now the debrief lists one to three matching
    chapter sections, as buttons that open in a new tab: 28 of the 31 website simulations and all 33 Loyalist ones. Three
    have none because the books do not cover the topic: partner violence (`f4`), suicide risk (`mh2`) and professional
    boundaries (`mh3`). The matches are in `_tools/sim_reading.json`; after a change run `python _tools/sim_reading.py`.
    The French debrief was also wider than a phone screen, because of its "Toutes les actions" switch. That is fixed.
51. **Each chapter's corrections.** The "Errata & Corrections" link in a chapter's footer opened the top of a 330-row log.
    It now opens with that chapter's corrections already picked out, together with those for the whole book.
52. **A link to each simulation.** While a simulation's directions are open, the address bar shows its own link, such as
    `ehrsim#su1`, to copy into a course page. It opens the right unit with that simulation first and outlined. An open
    shift is never replaced: the link waits until the student chooses another scenario. All 102 links were opened.
53. **From a chapter to a matching simulation.** 38 chapters now list up to three simulations under "Practise in the EHR
    simulator", on the Summary page below the links to the other books. They come from the same list as number 50, so one
    file (`_tools/sim_reading.json`) keeps both directions right: after a change run `python _tools/sim_reading.py`, then
    `python optimize_site.py`.
54. **Search finds simulations.** A search for "compartment syndrome" or "DKA" now also shows up to three simulations that
    practise it, above the pages. Very general words, such as "assessment", show none. `python _tools/sim_reading.py`
    writes the list from `ehrsim.html`; extra search words are in `_tools/sim_reading.json`.
55. **A PDF button in every chapter.** Med-surg chapters now have "Unit PDF" and Survival Math chapters "Book PDF" beside
    "Start reading". They open the PDF at the page where the chapter starts (some phones open it at the cover instead).
    `optimize_site.py` reads those pages from the PDF's bookmarks into `_tools/pdf_pages.json`, and reads them again when a
    PDF is rebuilt, so run it after a PDF build.
56. **"Read again" after a Clinical Skills question.** Once a question is answered, its explanation ends with a link to the
    skill it tests (all 362 questions name one). Mixed Practice does the same for its 179 Clinical Skills questions.
    The med-surg explanations already link to their sections. Block `osn-reread` in `optimize_site.py`.
57. **Option letters stay whole on a phone.** In all of Clinical Skills and several med-surg chapters, "A." broke into "A"
    with the full stop on the next line. Fixed in `_tools/book_look.css`.
58. **Answer rows fit narrow phones.** In chapters 24 and 29 the "Correct" badge spilled out of its box and made the page
    scroll sideways, and chapter 24 showed empty badges as stray dashes. At 320 px, units beside number boxes and long
    words in ordering questions also ran over the edge in eight Clinical Skills chapters.
59. **"Table 5.4" is a link when the table is on another page.** The same for figures, in all three books, including the
    picture credits in med-surg. It opens the page at that table or figure, and Back returns to the line you were on.
    A table on the same page stays plain text. Block `osn-figref` in `optimize_site.py`, built from the captions.
    Also fixed: going Back twice within a second could land at the previous page's position (block `osn-back`).
60. **"Section 1.2" and "Chapter 12" are links too.** The first mention on each page links to that section or chapter of the
    same book (about 1,000 links; Clinical Skills had none). `book_refs()` in `optimize_site.py` finds the addresses from the
    chapter titles and captions, so they follow any renumbering at the next run. Sections of laws ("section 25 of the
    Health Care Consent Act") and figure numbers of the source books in the picture credits stay plain text.
61. **A content checker.** `python _tools/check_content.py` reads all three books in about two seconds and changes nothing.
    It finds: an explanation that names a different answer from the key, two identical options, a calculation whose answer
    is not in its solution, a written sum that is wrong, a link or picture that leads nowhere, a picture with no
    description, and a word typed twice. On December 23, 2026: 2,240 questions and 976 sums, 0 mistakes. It cannot judge clinical facts.
62. **From a flashcard to the page that explains it.** Under each Key Terms card, "Read about it" links to the page where
    the term is in bold, or else the page that uses it most. About 5 terms in 100 are not used in the chapter's own pages,
    so they get no link. Block `osn-term-read` in `optimize_site.py`.
63. **Every public page is in the sitemap.** Survival Math Appendix B, its index and its page for instructors were missing
    from the list that search engines read. `optimize_site.py` now adds any page that names its own address
    (`rel="canonical"`) and is not marked `noindex`.
64. **10⁹/L is never "109/L".** On the live site, search results (about 160 places) and the missed questions in Mixed Practice
    lost the raised 9 of values such as 3.5–12.0 × 10⁹/L, because it was made with formatting (`<sup>`). The chapters now use
    the real character (10⁹, m²; 32 chapters), so search, excerpts and copied text are right. `raised_digits()` in
    `optimize_site.py` does the same to anything new. The chapter pages always showed it correctly.
65. **Missed questions lead to the section that explains them.** At the end of a Mixed Practice set, each one links to its
    section, not to the page of questions. While testing it, two faults in numbers 49 and 60 were found and fixed before
    they were published: "Chapter 12" in the list "In the other books" linked to the wrong book, and in some chapters
    that list stayed on the pages after the Summary.
66. **The site follows the reader's text size.** Some people set larger text in the browser. The homepage, Search and the other
    site pages ignored that setting, and in the chapters the menu stayed beside the text and took half the screen. Sizes and
    width rules now follow the setting (`text_size()` in `optimize_site.py` turns 900px into 56.25em and 14px into .875rem).
    At the usual setting nothing moves: every box was compared before and after. At double size no chapter page tested
    scrolls sideways, on a computer or a phone. The simulators are not included: their screens are laid out in pixels.
67. **An Abbreviations page** (`abbreviations.html`): 295 short forms used in the three textbooks, what each one means, and a link to
    the section that explains it. Where a short form has two meanings (PN, RA, SCD, PCA), both are shown. The list is
    `_tools/abbreviations.txt`; the page is made by `_tools/make_abbreviations.py`. It is linked from the end of the chapter
    list, the glossary and Search. Its find box also showed a fault in the med-surg glossary: the first word of a definition
    was joined to the term, so a search missed it (51 of 97 tries). Fixed in both.
68. **Matching title pages for the three books.** Medical-Surgical Nursing now opens like the other two: cover, edition, title, red rule,
    author and buttons ("Start with Chapter 1", the PDF, the glossary). Each unit's PDF link sits at the right of its heading.
    In Clinical Nursing Skills the cover has its shadow and the four buttons take two rows.
69. **"Find a chapter" and "Find a lab test" know everyday words.** Heart attack, DVT, pneumonia and fluids found no chapter; Hgb, LFT,
    kidney and ABG found no lab test. The chapter finder now also looks at section titles and links straight to the section
    (`home_sections()` in `optimize_site.py`; synonyms come from the list in `search.html`). Lab words are in `LAB_WORDS`.
70. **The lab values table is grouped and prints on one page.** The 36 tests sit under nine headings (electrolytes, clotting, heart and so on).
    Normal ranges are black, not red, because red reads as abnormal. A "Print the table" button gives a one-page sheet.
    The groups are in `LAB_GROUPS` in `index.html`; no value was changed.
71. **The Games page looks like the rest of the site.** The boxed cards with coloured bars are gone, and "Key terms by chapter" is a
    ruled, numbered list like the chapter lists, in place of 36 underlined links.
72. **An address a chapter does not have opens its proper start page.** An old bookmark or a mistyped link used to open an older,
    unstyled start page in 56 chapters (`LOST` in `optimize_site.py`).
73. **The header is one line on a phone in every chapter.** Chapters 4, 5, 15 and 35 also showed the site's description there.
74. **Footers line up with the header, and two boxed cards are gone.** The footer of nine site pages sat 20 px to the left of everything
    else. "Report an error" and "Feedback and alternative formats" are ordinary sections, not cards with a coloured bar.
75. **The contents pages of Clinical Nursing Skills and Survival Math show the chapters first.** The introduction (same words) moved under
    the chapter list as "How to use this book", with a link at the top. Changed in the pages and in both makers.
76. **On the books' contents, glossary and sheet pages the header, text and footer start on one line.**
77. **The 20 chapter PDFs of Clinical Nursing Skills are a two-column numbered list** with the file sizes lined up, and the last headings on
    that page match the ones above.
78. **The Clinical Nursing Skills reference page has a Find box.** One box searches the 167 skills, 130 abbreviations and 499 terms as you
    type. The skill list is ruled, with section numbers lined up, in place of red underlined links; the buttons match the rest of the site.
79. **No link is left in the browser's own bright blue.** There were 45, 43 of them on "About the Medical-Surgical Textbook". The
    anatomy cards page lost its box and has a ruled list of body systems.
80. **The footer stays at the foot of the screen on short pages** (Search and Mixed Practice).
81. **Dark theme headings match.** On the seven contents, sheet, glossary, index and reference pages they were dull grey; they are now the
    same pale blue as everywhere else.
82. **The homepage links to the study tools.** Mixed Practice, the lab values, Skills A to Z, the formula sheet and the abbreviations had no link
    on the homepage. They fill the empty right side of the blue banner, and are one line of links on a phone (`STUDY` in `index.html`).
83. **"Page not found" looks like the site and helps.** It has the same header, typeface and ruled list as the other pages, and a search box that is
    already filled in from the address: `/Ch17_Coronary_Artery` offers a search for "Coronary Artery". The homepage footer has the same
    navy line as the other footers.
84. **Search shows how many pages match in each book.** "Clinical Nursing Skills (41)" tells a reader where to look. Medical-Surgical results
    are labelled "Med-Surg Ch. 22", as the other two books already were, and a button shows the results after the first 60.
85. **Every chapter has the same footer as the site pages.** The text started at more than 15 different places. It now sits under the logo with the
    links in one row, easier to press on a phone (`book_footer` in `optimize_site.py`). Chapter 36's footer spans the page like the others.
86. **The Survival Math glossary has ruled lines** like the other two glossaries, and the Clinical Skills reference prints on fewer sheets.
87. **Text starts under the logo on nine site pages** (Search, Errata, About, Mixed Practice and others). It used to start 160 pixels to the right of the logo and footer.
88. **Search previews no longer repeat the heading** above them, and the simulator suggestions are a ruled line, not a box.
89. **The Games introduction keeps to a comfortable reading width.**
90. **Search highlights the word in the heading too**, not only in the preview.
91. **The three columns on the homepage line up** between Textbooks and Simulator and games.
92. **The logo, chapter menu and footer start on one line in every chapter.** On a wide monitor 25 chapters had the menu far to the right of the logo.
93. **A checked answer says "Correct answer" or "Your answer"** beside the option. In most chapters only the colour showed it.
94. **The example in each chapter's search box finds something in that chapter.** All 20 Clinical Skills chapters suggested "anion gap" and the eye and ear chapter
    suggested "BNP, tamponade". 27 chapters changed; the build stops if a suggested word is not in the chapter (`SEARCH_HINT` in `optimize_site.py`).
95. **The "Which formula?" table on the formula sheet fits on a phone.** The formulas broke across lines and the last column was cut off.
96. **"Search this chapter" gives the same clear previews in all 73 chapters:** whole words, the search word highlighted, in a ruled list. Twelve chapters cut words
    in half and 27 never highlighted anything. A word found only in an answer's explanation says so without showing the answer (`SIDE_JS` in `optimize_site.py`).
97. **The Menu button can be read in dark mode while it is pressed or pointed at.** In 55 chapters the words almost vanished (contrast 1.6 to 1; now over 4.5 to 1).
98. **Tables with two or three columns fit a phone in every chapter.** The learning outcomes were cut off at the edge in seven chapters. Of 1,070 tables,
    2 now need sideways scrolling (five and six columns); it was 19.
99. **Stacked tables on a phone have room between the line and the caption** (757 tables).
100. **The competency map has a row of chapter numbers, and each chapter's link opens its own table.** All 36 links used to open the top of a very long page.
     The map and the errata page jump straight to the place instead of gliding past everything.
101. **The Survival Math index has the same underlined letters as the abbreviations page**, and the find boxes on the index and glossary show an example.
102. **The competency tables fit a phone.** The RN and RPN lists stand under each learning outcome; they used to be cut off at the edge.
103. **Step numbers print.** They were white on a dark circle that browsers leave out of print, so they vanished on 103 pages in 25 chapters.
     Labels and calculator keys keep their colour too, tables are no longer squeezed beside a figure, and the button row stays off the paper.
104. **Printing "Key terms" gives the whole list**, as a ruled list on 2 or 3 pages, in all 56 chapters that have one. It used to print one flashcard and its buttons.
105. **Pages print dark on white, whatever the screen shows.** A reader in dark mode used to get pale grey words on white paper, on every page.
     The page now prints in the light colours and goes back to the reader's own choice. The homepage's title and "Why everything here is free" were pale for everyone.
106. **One top bar.** Every page has the homepage's line, "Open educational resources for Canadian nursing", in one size. The books had a longer line in several styles.
     Pages inside the site have the books' logo size; only the homepage keeps the large logo.
107. **"Summary" ends the Chapter list and "Key Terms" begins the Study list in all 56 chapter menus.** They used to move between the two from chapter to chapter.
108. **"Find a chapter" looks inside the sections when no title fits.** Dialysis, chest tube, shingles, consent and concussion used to find nothing; now each opens its section.
     The lab finder says when a test is not in the table and offers a search of the chapters. It also knows pCO2 and pO2.
109. **Clinical Nursing Skills has "Find a skill" on its front page.** It knows all 167 skills by name, by the names in the book's index and by everyday words (Foley, PPE, blood draw).
110. **Text no longer jumps while pictures load.** Every picture in the med-surg and skills chapters holds its place before it arrives. On a slow connection the text used to move by up to 2,000 px on a phone,
     and a link to a figure could land in the wrong place.
111. **Chapter 8's top bar is as tall as the others** (75 px, and 65 px on a phone), so the page no longer shifts when moving between chapters.
112. **"On this page" on wide screens.** A long section with three headings or more lists them in the empty margin at the right, and marks the one being read.
     It shows on 515 of the 1,234 pages in the books at 1600 px wide, only where there is room, and never on a phone, a tablet or paper (`OUTLINE` in `optimize_site.py`).
113. **Going back to the search results keeps your place.** Back from a chapter used to cut the list to 60 again and start at the top. It now returns to the result that was opened, with the full list if it was open.
     The line above the list says "Showing all of them" once the rest are shown.
114. **The other find boxes keep your place too.** Abbreviations, both glossaries, Skills A to Z, the Survival Math index, "Find a skill", "Find a chapter" and the corrections log: Back from a link puts back the words
     that were typed and the same place in the list (`KEEP` in `optimize_site.py`).
115. **The anatomy cards page matches the other finders:** "Find a card" with example words, a plain count, a hint when nothing is found, and a short "Games" link at the top.
116. **The "No internet connection" page opens the reader's page by itself once the site answers.** It used to try once, when the device reconnected, and stayed stuck if that failed or if Wi-Fi was on without internet.
     It now looks every 5 seconds. After an edit to `offline.html`, raise the number beside `OFFLINE_PAGE` in `sw.js` so devices fetch the new copy.
117. **Survival Math has "Find a topic or a drug" on its front page.** It reads the entries from the book's index, so there is one list to keep. The index and the new box also know brand names and everyday words
     (Lasix, Tylenol, drip rate, sliding scale): `ALSO` in `Survival_Math/_source/bookindex.py`. The box itself is `_source/front_find.html`.
118. **Printed questions use the space on the page.** On paper a bow-tie prints in three columns and "one answer for each row" as a table, not in the tall phone layout that jumped to a new page. The cases and
     practice pages of the three books take 74 fewer sheets, and the emptiest page went from 89% empty to 60%. Ordering questions print a plain box to write in.
119. **Every printed section ends with one short line: the site, the author and the licence.** Survival Math, chapter 5 and chapter 36 printed none, and the other chapters printed five links that do nothing on paper,
     often on a sheet of their own. A test of 256 sections went from 1,319 sheets to 1,278. In vital signs tables inside questions, the row names line up at the left.
120. **The site's own pages print more cleanly.** The homepage, abbreviations, glossary, corrections log, competency map, search results and games pages end with the same short line as the chapters,
     without the "Home" link, the Theme button or footer links (`SITE_PAPER` in `optimize_site.py`).
121. **The chapter menu shows where you are.** It opens with the current page in view, on a computer and on a phone, and never moves while the reader scrolls it. In more than half of the tries before, the current line was out of sight.
     On phones, new versions of Chrome and Edge drew the menu taller than the screen in 21 chapters (16 of them in Survival Math), so References, About This Book and the Theme button were out of reach: fixed. Chapter 36 has its Menu button in the top bar like the others, and the bar stays in view.
122. **The same arrows on "Previous", "Next" and "Next chapter"** in all 73 chapters.
123. **On a phone the lab values are a ruled list**, like the other lists on the site, and no longer sit inside a box.
124. **"Previous" and "Next" above the links at the bottom of every page.** Six chapters (20, 21, 25, 28, 29, 31) showed only a title and an arrow, and chapter 28's start page had no link at the bottom at all. All 1,307 pages checked.
125. **Mixed Practice questions look like the chapter questions**: the question text is bold, "Question 1 of 10" is said once, and the introduction is hidden while you answer.
126. **The corrections log is a ruled list on a phone**: date and book, the place, then the correction. It was a table that had to be dragged sideways to read each correction.
127. **"Choose one for each row" questions fit a phone in Clinical Skills.** Each statement has its answers under it, by name, with room to tap. Before, the statements were squeezed into a narrow column and in several questions the last answers were off the screen. Same layout as in the med-surg book; no change on a computer or on paper.
128. **No table has to be dragged sideways on a phone any more.** The insulin table (22.6), three other tables with merged cells (sections 18.1, 24.6 and 32.7) and "Common wrong answers" on the Survival Math instructor page are now short labelled lists like the others. A merged cell shows the names of all its columns. All 1,210 tables checked at 390 px. Row questions in Clinical Skills print at their old height again (they had grown a little in 127).
129. **"Previous" and "Next" side by side on a phone in chapters 13, 17 and 30**, as in the other chapters. "Next" had been on a line of its own.
130. **Tables fit the narrowest phones too** (320 px wide, or a page made very large). There, 37 tables were a little too wide. Tables of three columns become the same labelled lists as the wider ones (`bk-stack-s`), and the others get closer columns (`NARROW_CSS` in `optimize_site.py`).
131. **A number stays on the same line as its unit** ("2 mmol/L", "65 mmHg", "125 mg"). On a phone, 1,092 of them were split over two lines in the chapters; now 7, all inside questions. Only what is shown changes (`together()` in `_tools/book_look.js`), not the chapter's text, so search works as before. In a heading, "12-Lead" also stays whole.
132. **A range stays whole on one line** ("135–145 mmol/L", "0.65–1.05"). On a phone, 445 ranges were split at the dash, most of them normal lab values; now none. In tables on a computer they may still wrap, so no table gets wider.
133. **Search previews read properly.** They start at the beginning of a sentence, a heading no longer runs into the text ("Treatment: Treatment replaces potassium"), table cells are kept apart, and picture credits and numbers from drawings are left out (`flat()` in `optimize_site.py`). In a test of 12 searches, previews that started in mid-sentence went from 607 to 35 of 667.
134. **Buttons are easy to see in the dark theme in every chapter.** In 29 or more chapters "Check answer", "Flip card" and the chosen deck ("All") were dark blue on a dark page. They are now light with dark text, as most chapters already had them, and plain deck buttons have an outline (end of `_tools/book_look.css`). The light theme and printing are unchanged.
135. **Practice Test (new page, `practice-test`).** A timed test of 25, 50 or 75 medical-surgical questions with no answers until the end. The questions are drawn in the proportions of the REx-PN 2027 or NCLEX-RN 2026 test plan (the middle of each range in `PLAN`, `_tools/medsurg_pdf/book_text.py`); the PN test leaves out RN-only questions. The results give the score, a table by client need, the three chapters to read first, and each missed question with its answer, reason and section. Missed questions also go to "Questions I missed" in Mixed Practice. Earlier results are listed on the reader's own device and can be cleared. The clock stops while the page is hidden, a test can be untimed, and a reload carries on at the same question. It uses the Mixed Practice bank, which now holds each med-surg question's client need (`n`) and the plan; one question that began "The same postoperative client" left the bank (737 now). Linked from the homepage study tools, "Back of the Book", Search and Mixed Practice.
136. **Medications A to Z (new page, `medications`).** The 432 medications that the two nursing textbooks name with a class in square brackets ("furosemide [loop diuretic]"), each with that class, up to three sections to read and, for 79 of them, the brand or other name that Search already knows (Lasix, Tylenol). The Find box takes a name, a brand name or a class. Nothing is typed in by hand: `_tools/make_medications.py` reads the chapters, and `_tools/medications.txt` holds its 30 corrections (two spellings of one name, a group that is not a medication). Run it after a chapter's medications change, then `optimize_site.py`. Every one of the 803 section links was checked. Linked from "Back of the Book", the Clinical Skills contents page and Search; not from the homepage banner, which is full.
137. **My Progress (new page, `my-progress`).** One page for what the reader's device remembers: for each book the chapters started, with pages read, questions answered and how many were right, then the Practice Test results and the number of missed questions. "Save my progress to a file" and "Load progress from a file" carry it to another phone or computer; loading adds to what the device has and never replaces it, and a file that is not a progress file is refused. "Clear my progress on this device" is for a shared computer and asks first. Nothing is sent to the website. The page reads each chapter's own storage, so `optimize_site.py` writes the 71 storage names into it (`build_progress`). Chapter 36 keeps its record under other names (`visited`, `q`) and a few chapters mark answers with `correct`, not `ok`; the page reads all of them. Tested by reading and answering in four chapters, saving a file, and loading it in a second browser, where the chapters and the homepage's "Continue reading" then showed it. Linked from "Continue reading" on the homepage, Search and the Practice Test. Not listed for search engines.
138. **Lab Values Drill (new page, `lab-drill`).** One made-up lab result at a time ("Potassium 6.4 mmol/L"); the reader chooses critically low, low, normal, high or critically high, then sees the normal range, the critical value and the chapters to read. Ten results in a set, and the end lists the ranges to go over. The drill uses 28 of the 36 tests in the homepage's lab table and nothing else: `optimize_site.py` reads `SI_LABS` from `index.html` into the page (`build_labs`) and stops if a row cannot be read, so a change to the table changes the drill. Eight tests are left out because one number cannot be sorted without knowing more about the client (`LAB_SKIP`: HbA1c, INR, D-dimer, troponin, BNP, ALT/AST, lipase, ferritin). Hemoglobin and hematocrit name a female or male client. All 8,692 results the drill can make were checked against the table's ranges. Linked from the lab values table ("Practise these values"), "Back of the Book" and Search.

## EHR simulators: improvement passes of December 23, 2026

These are in `ehrsim.html`, `ehrsim-fr.html` and `loyalist.html` alike unless one is named. The checks that found them are kept in `_tools/sim_checks/` (`python _tools/sim_checks/run_all.py`).

139. **The keyboard focus keeps its place.** Every screen is redrawn from the saved record, and that dropped the focus to the top of the page after each button. Someone using a keyboard, a switch or a screen reader lost their place every time. The focus now returns to the same control, to the next one of its kind if that one is gone (the next dose on the MAR), or to the heading of a new screen. A pop-up window gives the focus back to the button that opened it, and while it is open the page behind it cannot be reached with Tab (`inert`). A redraw by the clock while the cursor is in an empty box no longer closes the on-screen keyboard.
140. **Touch targets and names.** The goals-of-care pill in the patient header takes a tap over 44 px (it looks the same). The med rec tick boxes sit in a 44 px label. The Loyalist logo button in the top bar is 44 px tall (it was 20 px on a phone). Every field now has a name a screen reader can say: the assessment comment boxes, the result acknowledgement list, the med rec and discharge reconciliation tables. A table or a long window that scrolls can be scrolled with the keyboard. "None documented" on the shift report has enough contrast.
141. **Debrief results are yes, no or not applicable.** One rule in the colostomy discharge simulation (`su6`) returned nothing at all when the patient had not been discharged. It showed as missed, which was right, but only by luck. Every rule's answer is now made a plain yes or no.
142. **The student is told when the browser is not saving.** A browser can refuse to keep the shift (private browsing on some devices, storage full or turned off). That failed without a word. A red notice now says so and says to save the shift report as a PDF before closing the page. It goes away if saving starts to work again.
143. **One shift in two tabs.** Each tab kept its own copy and saved over the other, so a reload could bring back an older copy. A tab now takes up what another tab saves, a tab with newer charting saves it again so the other catches up, and erasing or starting a shift in one tab shows in the other.
144. **A saved shift that cannot be opened no longer leaves a blank page.** If a shift saved by an earlier version breaks the first screen, it is set aside (kept under `…-unopened`, not deleted), the floor directory opens, and a notice says what happened.
145. **Number keypad for number boxes** (oxygen flow, intake and output, CIWA, pain and respiratory rate before a PRN and at reassessment, blood glucose, infusion rate and volume).
146. **"Save as PDF" for wristbands and labels downloads the PDF on a computer.** It used to open the Windows or Mac share window, which has no Save or Print in it. An iPad or iPhone still gets the share sheet, as for the shift report.
147. **Shift report file names carry the local date.** After about 7 p.m. in Ontario the name had tomorrow's date (it was written in UTC).
148. **Loyalist: BNP is reported in ng/L**, as in the lab values table (the number is the same as pg/mL).
149. **Checks kept for next time** (`_tools/sim_checks/`): every simulation starts, scans, documents a dose and debriefs (`smoke.py`); the clock is run from start to end in both modes and roles (`clock.py`); every box is filled and every button pressed, then each debrief rule is run directly so an error inside a rule is seen (`busy.py`); every screen (`sweep.py`) and every pop-up window (`windows.py`) at four sizes; focus, storage and the two PDFs. On December 23, 2026 all passed in Edge, and the smoke, focus, storage and clock checks also passed in Playwright's WebKit.
150. **A message no longer covers the Save bar.** The short message at the bottom of the screen ("Enter temperature, HR, RR, BP and SpO₂.") sat on top of the Save bar of the assessment forms, and on a phone it covered the Save button for several seconds. It now sits above the bar and never takes a tap meant for the button under it.
151. **English and French simulators link to each other** from the top of the floor directory ("Français" in `ehrsim.html`, "English" in `ehrsim-fr.html`). Until now the other language could only be reached from the homepage. Each language keeps its own saved shift.
152. **A phone held sideways has more room to chart.** On a screen under 480 px tall the top bar now scrolls away with the page (the patient header already did), the Save bar is thinner, and a pop-up window uses almost the whole height. On a 667 by 375 px phone the room for charting went from 248 to 310 px and the room inside a window from 201 to 253 px. A new event still appears at the top of the screen. The alert for a new event also sits just under the top bar on every phone now; it used to sit a patient header's height lower, over the charting (`pinBars()` counted the header although it is not pinned on a phone).
153. **Windows contrast themes.** With a contrast theme on, the Learn / Test yourself and RN / RPN switches were invisible, and nothing showed which chart tab, choice or ticked finding was selected, because all of these were drawn with colour alone. They are now drawn with lines and the system's highlight colour (`@media (forced-colors:active)`). Nothing changes for anyone else.
154. **The debrief prints cleanly from the browser's own Print** (Ctrl+P): the buttons, the All / Missed only filter and the closed "Show…" boxes are left off the paper. "Shift report with debrief" is still the page meant for handing in.
155. **Camera scanning tested end to end.** Not a change: the test browser was given a video of the simulator's own wristband and medication QR codes in place of a camera, and "Scan QR code" read both in under a second. This is a desktop browser, not Safari: scanning on a real iPad still needs a look after any change to the scanner.
156. **A handheld scanner works wherever the cursor is, and its Enter no longer presses a button.** A handheld scanner types its code in a few hundredths of a second and ends with Enter. That only worked with the cursor in the scan box. Anywhere else the code was lost, and the Enter pressed whichever button had the focus: with the focus on **Document** in the dose window, scanning the medication filed the dose as not scanned. Keys that arrive at scanner speed (five or more, under 80 ms apart, then Enter) are now read as a scan: in the dose window, or on the MAR with nothing selected. On any other screen a short message says to open the MAR. Typing at a person's speed, typing in any box, and Enter or Space on a button work as before. This is not an on-screen scan shortcut: a code still has to come from a scanner or the camera. Test: `_tools/sim_checks/scanner.py`. Not tested with a real scanner: one set to type slowly (more than 80 ms a key) behaves as it did before.
157. **The wristbands and medication codes page redraws four times faster.** Each QR code is worked out once and kept (`QR_MADE`). The page holds 93 codes on the website and 142 at Loyalist and was working every one out again each time something happened on the unit or the "This simulation only" switch was used: 178 ms a redraw on a slowed test processor, now 41 ms. The codes are the same, character for character.
158. **A genuine report no longer comes back as "Code does not match".** Two ways it could: (a) a student typed their name with two spaces in a row. The code was worked out from the name as typed, but a web page and a copied line show one space, so the line on their own report failed when an instructor pasted it. The name is now counted with single spaces, in the code and on the report. (b) A line that was e-mailed or pasted into a comment box and arrived broken over two or three lines, or with a no-break space in it. "Verify a student's report" now tries each break as a space and as nothing. A changed name, time or entry count is still caught. Reports made before this change verify as they did, except one made with a doubled space in the name, which never verified from a copied line. Test: `_tools/sim_checks/verify.py`.
159. **The Loyalist and French simulators open without internet after one visit** (`sw.js`, not the simulator files). The page that is open when the service worker first takes over had been fetched before a copy could be kept, so it showed "No internet connection" until it had been opened a second time with internet. `/ehrsim` was never caught, because it is in the worker's starting list; `/loyalist` and `/ehrsim-fr` were. A student who opened Loyalist once and then lost Wi-Fi, or whose iPad reloaded the tab, could not get back to their shift. The worker now keeps a copy of every page that is open when it takes over (`keepOpenPages`). A shift in progress is still there after a reload without internet. Only the homepage and the three simulators register the worker, so nothing else changes. Test: `_tools/sim_checks/offline.py`.
160. **Checked and found sound, no change:** every medication order in every simulation has a label that scans (0 missing); every wristband and medication QR code reads back with the simulator's own decoder (130 website, 176 Loyalist); the browser's Back and Forward buttons in a random walk of 810 steps (`_tools/sim_checks/history.py`); the keyboard focus ring on every kind of control; the "Read more" lists (`_tools/sim_reading.py --check`).

**Found on December 24, 2026:** a decimal comma ("21,6") was read as 21 in the English and Loyalist versions. Fixed in item 161.

## EHR simulators: improvement passes of January 2, 2027

Started from the Loyalist version; every engine change is in all three files. Not checked on a real iPhone or iPad.

161. **Numbers that cannot be right are refused, and a decimal comma is a decimal.** Glucose, pain, respiratory rate, oxygen flow, infusion rate and volume. A warning that the student puts right is no longer recorded as an override. NEWS2 is not worked out for patients under 16. The oxygen list opens on the device in use.
162. **The chart is read only once the shift has ended**, with a banner and a button to the debrief. The debrief is worked out at the moment the shift ends, so nothing charted afterwards changes it.
163. **The Canadian Neurological Scale has its proximal and distal leg items**, so a well patient scores 11.5.
164. **The shift report is complete and in time order**: lines and wounds added, the text before an amendment, who received the handoff, the medication reconciliation, discharge details and the results of interventions.
165. **Telephone orders**: the window shows only the boxes for the chosen type, refuses impossible times, and the ordered drug can be scanned with any label of that drug.
166. **Entries are signed by the shift that was on** (day or night), and the top bar says "Ended", not "Paused", after the shift.
167. **The camera window keeps the keyboard focus** and gives it back when it closes.
168. **All 40 Loyalist simulations were read line by line** for times, names, numbers and clinical consistency. Notes that described the future, doses signed by the wrong shift, two results with one id, lines "inserted" tomorrow (q1, q5, q6: `D2(70)` was written as if it meant 70 hours ago), admission dates, weights that did not match the history, and sentences written to the instructor ("Your lesson plan…") were put right. The same time faults were put right in the website versions (i1, f2, f4, mh3, su5).
169. **"Fill background from chart" no longer earns credit.** The button copies the diagnosis and the history into the SBAR. One tap on it, with nothing else said, earned a debrief item or brought the prescriber's reply in 50 places at Loyalist and 29 on the website. Only the student's own words now count (`sbarSaid`). The message itself is kept and shown whole.
170. **Debrief patterns match whole words.** Short patterns matched inside other words: "hr" in "three", "ear" in "clear", "son" in "reason", "po" in "SpO₂" (which brought the reply about the pantoprazole tablet). About 290 alternatives in the three files now start at the beginning of a word.
171. **A typed dose is read as a number** (`amtIs`). "5mL" and "8u", without a space, were marked wrong; "0.5 mL" was accepted where 5 mL was ordered.
172. **New checks** in `_tools/sim_checks/`, both part of `run_all.py`: `charting.py` (items 161 to 167) and `content.py` (items 168 to 171).
173. **"Held" and "not given" are not earned by a student who charted nothing.** Thirteen Loyalist items were met by leaving the chart untouched. They now read "Not counted: you charted nothing for this patient."
174. **PRN limits**: "q5 min × 3" and "q20 min, up to 3 doses" now give the next eligible time and a warning at the limit; "q3–4h" is read as 3 hours.
175. **NEWS2**: 7 or more advises continuous monitoring, and a single measurement that scores 3 is pointed out. The note about CO₂ when oxygen goes above the order appears only for patients on the 88–92% scale.
176. **Website**: the safety report in m5 could not be filed, so its debrief item could not be earned; in su2 "kept on bed rest" could not be missed. Both interventions are now on the list.
177. **Volumes given IV** are read from the millilitres in the amount given, then in the order (`mlIn`). The 340 mL bolus in p2 and the 75 mL of mannitol in p4 were never added to the intake, and a part dose was counted whole.
178. **Nifedipine XL (n4)**: the teaching said the maximum is 120 mg a day. The Canadian monographs of the extended-release tablets say 90 mg; 120 mg is for the capsules. Corrected in the directions and the debrief.
179. **Small ones**: unused code removed (`briefStrip`, `copyText`, `loadSettings`); the six steps of the debrief are two, three or six to a row; the pantoprazole infusion in q2 warns when the pump rate does not match; wording in s5, s6 and s7.
180. **NEWS2 after a birth**: NEWS2 was shown for four women who had just given birth (e3, f1, f2, f4). It was not designed for them; Manitoba, for one, uses an obstetric tool (MEOWS, January 2025). Their charts now say so, and one maternal early warning criterion (National Partnership for Maternal Safety, 2014: BP below 90 or above 160 systolic or above 100 diastolic, HR below 50 or above 120, RR below 10 or above 30, SpO₂ below 95% on room air, not alert) brings up an alert. A new maternity patient needs `maternity: true, noNews: true`.
181. **Skip ahead** refused to move after the last event, so a recheck due then had to be waited for in real time; and before it, it could jump past one (the vital signs 15 minutes into a transfusion). It now stops at the next event, reply, result or recheck (`followUps`), and moves 15 minutes when nothing is scheduled. A PRN that can be repeated within the hour is reassessed at that interval (`recheckAt`), not after 60 minutes.
182. **Lines and wounds**: a line is counted in calendar days with the day it went in as day 1 (the CDC surveillance rule); a catheter put in yesterday evening stayed at "day 1" all the next afternoon. An incision, wound or stoma says "Since", not "Inserted", and counts from day 0, so it agrees with the post-op day in the diagnosis. The lines of a card no longer spread out beside a taller one. Falls precautions no longer offer every patient a urinal.
183. **Tables on a phone**: the columns to fill in on Med rec (source, verified) were off the right edge at phone width, with nothing to show that they were there; the patient list of the directions, the results and the discharge reconciliation were cut off too. Under 700 px each row is now a block with its column names as labels (`table.asrows`, filled in by `render`). The open section is scrolled into view again once the fonts are in, so the last tab is no longer half hidden.
184. **Forms on a phone and an iPad held upright**: the blood pressure on the bedside monitor no longer runs into the SpO₂; "L/min" stays beside its number; the teaching record shows its choices whole; amounts of intake and output stay on one line, and a negative balance has a real minus sign; the MRN stays with its number in the dose window; the head of the shift report fits. The learner's response in the teaching record starts at "Select": it was filled in as "Verbalized understanding" before anybody had assessed it.
185. **Orders dated before the patient arrived**: an order with no time of its own was dated yesterday 10:00, also for a patient who came in this morning (8 Loyalist simulations and their 4 shared copies, 9 on the website). It now has the time of the goals of care order, or `ordersAt`. On the MAR the times are in order, and a time from before the order was written is not "late". s2: the saline lock went in before the 09:00 IV dose, and the order no longer asks for a lock that is there. q3: the midnight Sinemet is charted (it opened nearly 8 hours overdue, which nothing in the story meant). `content.py` checks both kinds.
186. **Shift report**: the timeline names each kind of entry ("Teaching", "SBAR", "Line or wound") where the English versions showed the code word; a long handoff ends with "…" in the timeline (it is whole under Handoff report); the date at the foot is no longer in the month/day order of the computer.

Left as it is, for Andrew to decide: the ages are fixed numbers that were right in December 2026, so during 2027 they fall one year behind the dates of birth, one patient after another. Changing the dates of birth would make printed wristbands wrong.
187. **Worklist and orders agree on vital signs**: n1, n2 and p1 are ordered "every shift" but were asked for q4h (p1 opened with a false "overdue"): `vsFreq: 'shift'`. The comfort care patient of the website (m7, "only as needed") has none on the worklist: `'prn'`. n3's post-operative order steps down by the number of sets taken: `vsPlan: [[15, 4], [30, 2], [60, 4]]`. The head-to-toe and the delirium screen carry the time the shift started: they said "due" beside a time two hours away, under doses for an earlier time. The boxes of the head-to-toe no longer stretch. `content.py` compares every vital signs order with the worklist.
188. **Ordered checks that never reached the worklist**: the glucose before breakfast that the 08:00 correction insulin depends on (q1, all three patients; Zyra Anand had the insulin scale and no glucose order, so hers now says "capillary glucose ac meals" as her roommates' do), glucose twice a day (q4, s3, w2: `acs`), and in s1 the stroke scale q2h and glucose q4h, in q3 the stroke scale every shift (`every: [{ kind, mins, text }]` on the order: it comes due again after each one that is charted).
189. **A new order set is one row on the worklist**: et4 opened with 17 rows "Acknowledge new order: …" above the 08:00 medications (and the same 17 in the handoff). With more than two, one row says "Acknowledge 17 new orders" and leads to the Orders tab. The numbers of the bedside monitor line up when the rhythm takes several lines.
190. **Diet and activity on the Summary follow the orders**: blank in et1 to et4, and on the website still "Regular" after the NPO order of su1 and still NPO after the feeding order of m6, whose old NPO order also stayed active. `nowOrdered(p, kind)` reads them; `content.py` checks both. On the worklist a dose keeps its unit on the same line (`keepDose`).
191. **Small words on the chart**: a PRN whose reason repeats its indication ("Nausea · Nausea", about 40 orders) shows the fuller one once (`medWhy`); an empty Lines & wounds tab says that nothing is charted.
192. **Three blank handoff notes** (Loyalist et2, et3, et4): the SBAR note of the nurse before had never been shown, because the viewer knew only Narrative, DAR and SOAP. `NOTE_VIEW` adds SBAR for reading (not as a format for students, who have the Handoff tab), and the notes are split into their four parts. `content.py` checks that every word of every note is on the page. A patient with no medications says "None".
193. **Empty tables say so**: no laboratory results, no weights (they were a bare row of column headings).
194. **The vital signs form assumes nothing**: it opened on "Room air" and "Alert", so a box left alone filed that for a patient on oxygen or not responding, with a NEWS2 too low. Both open on "Select" and must be chosen, and a device needs its flow. The live NEWS2 appears once every part is in. `content.py` fills and files the form for every patient. An empty intake and output list says so; p2 was admitted 4 days ago, as the admission tests say.
195. **No form charts a normal finding by itself**: the neurovascular check opened on pink, warm, intact, strong; the line check on "Clean, dry, intact", "Flushes easily", phlebitis 0; the infusion on "Verified rate, line and site". Saved untouched, they recorded an assessment that nobody made. Each box now opens on "Select" and must be chosen (`unpicked()`). Three tests in `charting.py`.
196. **Nothing is overdue that is not this nurse's**: a set of vital signs missed by the shift before opens as "due" and turns "overdue" after 30 minutes on this shift (w1, both patients of w2, s1, q3; m6 on the website). q6's CIWA-Ar, last 7 at 04:00, is due at 08:00 (q4h under 10) as its own event says, not hourly since 05:00 (`ciwaLast`). The infusion message names the action; the French "NEWS2 :" has its space.
197. **Checks before medications on the worklist**: at the same time, glucose and vital signs come above the doses they decide (s4 listed the 11:30 insulin above the 11:30 glucose). mp5 was admitted 2 days ago, as all her orders say.
198. **Arrivals are measured on arrival**: a patient coming up from emergency (e2, s1, s2, s5; c4 on the website) had no vital signs on the worklist, or the next set by the emergency nurse's clock. "Vital signs on arrival" is due at once; `arrivalVs: true` where the unit has already done it (et1). q4: the medications copied to the MAR carried a date before the order sheet they were copied from (now 03:30), and the bladder scan, hours late, is due at the start. `content.py` checks the dates of both sheets.
199. **Phones: the chart starts higher**: the patient's name sits beside the Unit button instead of under it (26 to 37 px saved on most phones held upright, up to 20 held sideways); DOB stays with its date. Every screen of the Loyalist and English website files swept at 667x375 (`SIM_SIZES`): 0 faults. A correction scale no longer reads "correction scale Per scale".
200. **q3, penicillin V 300 mg, not 500 mg**: the order could not be made from the 300 mg tablets it is stocked as (1.67 tablets). The Canadian tablet is 300 mg, labelled 500,000 units by Apotex and 480,000 by AA Pharma; the usual adult dose is 400,000 to 500,000 units q6h. It is still the allergy trap. `content.py` now checks every tablet and capsule dose against its stock, and that one drug has one spelling in a file (amlodipine and cefazolin had two).
201. **Wristbands on the codes page**: age and sex stay together and "training use only" fits on one line on a phone; the right-hand corners are round again on wider screens.
202. **s7, acetaminophen**: the order for a 6-year-old says "maximum 5 doses in 24 h", like the children's orders on the website.
203. **One laboratory, one set of ranges**: 20 Loyalist results used another range for the same test (creatinine had seven). They now use the website version's ranges, and no flag changed. Three were left because their flag would change: s3 creatinine 115 and q1 (za) creatinine 95 would be high for a woman, and s5 hemoglobin 118 (range 117–161) would be low for a man. For Andrew to decide. `content.py` checks that every flag fits its range.
204. **The accessibility tests had been skipped without a word**: they need axe-core, which is not in the repository. `run_all.py` now says on its first line whether it is on (`SIM_AXE` = path of an axe.min.js). With it on: 0 faults in all three files, and a planted fault is caught.
205. **Fields line up; no double-tap zoom on tick boxes**: on a computer the boxes are as tall as the drop-downs beside them. The Loyalist file lacked the website's rule that stops a quick double tap on a tick box, field or drop-down from zooming the page on an iPad.

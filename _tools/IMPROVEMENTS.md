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

# Clinical Nursing Skills: A Canadian Open Text — handoff for Claude Code

Andrew Lee (BEd, BN, MN, RN, CCN(C)), Professor of Nursing at Loyalist College, is writing this open
textbook for opensourcenursing.ca. Chapter 13 (Injections) was written first, in the Claude app, on
December 19, 2026. This file tells you how to continue.

**For any chapter work, use the project skill `clinical-skills-chapter`** (`.claude/skills/clinical-skills-chapter/SKILL.md` at the site root): it has the full workflow, the figure rules and the checks.

## Where things are

| Path | What it is |
|---|---|
| `Clinical_Nursing_Skills/CNSNN_*.html` | The built chapters. Never edit them by hand: edit the source and rebuild. |
| `_source/BOOK_PLAN.md` | The approved plan: 20 chapters, 167 skills, competency codes, scope rules, chapter template, Andrew's decisions. Copied from the master doc at https://claude.ai/artifact/PsF6Z4gs2muRudrqxk89YM |
| `_source/AUTHORING.md` | **How to write a chapter**: files, order of work, evidence, figure, writing and question rules, and every command. Read it first. |
| `_source/chNN_*.py`, `chNN_meta.py`, `figures_chNN.py` + `.json` | One chapter's content, title and page order, and figures. Chapter 13 uses the older `figures.py`. |
| `_source/common.py`, `lib.py`, `figlib.py` | Shared text and references (`REFLIB`, `INITIATE`, `about()`), page helpers, figure credits. A change here changes every chapter: rebuild and check them all. |
| `_source/build.py` | Builds a chapter (`python build.py 5`), reusing `Medical-Surgical_Nursing/Ch22_Diabetes.html` as the page shell. |
| `_source/check_chapter.py`, `browser_check.py` | Content checks; every page in Edge, light and dark, desktop and phone. |
| `_source/find_figures.py`, `resolve_figures.py`, `download_figures.py` | Search Commons, check licence and size, download. |
| `_source/make_contents.py`, `index.html` | The book's contents page and the script that makes it. It reads the chapter titles and the size of the PDF. |
| `Clinical_Nursing_Skills.pdf`, `../_tools/skills_pdf/` | The whole book as a PDF, and the script that makes it from the built chapters (below). |
| `_source/tools/` | Read sources, look up APA references (Crossref, PubMed), and test every link and DOI (`linkcheck.py`; links a person or Claude checked by hand are in `links_checked_by_hand.json`). |
| `_source/qtypes.py` | The question formats: select-all, order, calculation, matrix, drop-down (cloze) and bow-tie. |
| `_source/competencies.json` | Skill to CNO competency codes. The outcomes tables and the crosswalk (Appendix F, online table) are made from it. The last outcome of each chapter is the RN one, and names its RN Focus boxes. `not_addressed` lists the competencies that the book does not meet. |
| `_source/backmatter.py`, `abbreviations.json`, `index_terms.json`, `index_skills.json`, `usual_values.json` | Skills A to Z, glossary, abbreviations, usual values, crosswalk and index. `index_skills.json` holds the index entries of every skill (bold page numbers) and the "see" lines. `usual_values.json` holds the Appendix E tables that gather values from several sections. |
| `_source/REVIEWER_SIGNOFF.md` | One sign-off sheet for each chapter. **Only Andrew or the reviewer fills this in, never an AI tool.** The book takes reviewer names from here and nowhere else, and only from complete sheets (`python signoff.py` says what is missing). After a build of the whole PDF, `python signoff.py refresh` updates the page numbers of the sheets that nobody has started. |
| `_source/reviews/LIBRARY_LIST.md` | Guidelines to get through the college library, and the steps that they would support. |
| `_source/reviews/LAB_PHOTOS.md` | Photographs that Andrew can take in the lab, with the rules and the steps for adding them. Each figure on it already has a safe picture. |
| `_source/changelog.json`, `book_log.py` | The dated change log, which `book_log.py stamp` copies to `errata.html`. `check_book.py` fails when the chapters change and the log does not, and when a question changes without a reason under `"questions"`. `question_options.json` holds the options at the last stamp. |
| `_source/evidence.py`, `evidence_types.json` | The type of evidence of every cited source, printed under the sources in each steps table. |
| `_source/step_rules.py` | What a script can check in a steps table: a starred step is one action, and the routine stands alone. |
| `_source/export_critical_steps.py`, `reviews/critical_steps.xlsx` | The review sheet: one row for each ★ step. It never overwrites a sheet that was saved in Excel. |
| `_source/reviews/STEP_CHANGES.html`, `EVIDENCE_LISTS.md`, `DECISIONS.md` | December 22, 2026, from the punch list: the steps that were split, before and after; the steps on weaker evidence; what Andrew has to decide. Andrew reads every chapter before any outside reviewer is asked. |
| `_source/calc_checks.json` | The sum behind every calculation question, for `check_book.py`. |
| `chapters/` | One PDF for each chapter, made by `build_skills_pdf.py chapters`. |
| `_source/make_reference.py`, `reference.html`, `Clinical_Nursing_Skills_Checklists.pdf` | The online reference page and the steps-only checklists, and the script that makes both. |
| `_source/reviews/chNN.md` | Clinical review notes: the source read for each ★ step, what changed, weak evidence, questions, and a sign-off line. These notes are an AI read. Andrew confirmed on December 22, 2026 having reviewed all of the clinical content; the sign-off lines are still empty. |
| `_source/cno_changes.py`, `CNO_2027.md` | Every sentence that cites a CNO standard that changes on March 1, 2027. The new *Scope of Practice* was read and the book changed on December 23, 2026: its file says that AI use needs CNO's written consent, and Andrew said that day that he has permission. The new *Medication* standard was read the same day, also on his word; only its year and link changed. |
| `_source/check_book.py` | Book-wide checks: question mix, guessable keys, calculations, cross-references, competencies, index, Appendix E, change log, ★ share, links, dated CNO wording, and `check_chapter.py` for all 20. `--table` shows each chapter. |
| `_source/drawings/` | Old scripts for drawings that the book no longer uses. **Do not run them, and do not draw anything new** (rule 5). |
| `_source/chart_tables.py` | The 114 tables that replaced charts and flow charts. `{{tab:slug}}` in a chapter puts one on the page. |
| `_source/photo_sets_*.py`, `photo_figures.py` | Crop open pictures, or put them side by side, from the downloads in `_source/photos/`. |
| `_source/research/` | Index of 836 usable open nursing images on Commons. |
| `_source/photo_sets_chNN.py`, `_source/photos/chNN_*` | Since December 21, 2026: the scripts that crop, combine and number each chapter's open photos and illustrations from the original downloads in `photos/`, and write `assets/img/cnsNN/*_photo.jpg`. The credit of each is under `source=` in `figures_chNN.py` (Chapter 13: `PHOTO` in `figures.py`). |
| `assets/img/cnsNN/` | Figures. |

## Build a chapter (PowerShell, from the site root)

```powershell
cd C:\Users\andre\OneDrive\Documents\GitHub\opensourcenursing
python Clinical_Nursing_Skills\_source\download_figures.py 1
cd Clinical_Nursing_Skills\_source
python build.py 1
python check_chapter.py ..\CNS01_Foundations.html
cd ..\..
```

After rebuilding any chapter, add a dated entry to `_source\changelog.json`. Then, from the site root:

```powershell
python Clinical_Nursing_Skills\_source\make_contents.py
python Clinical_Nursing_Skills\_source\make_reference.py
python Clinical_Nursing_Skills\_source\make_reference.py checklists
python Clinical_Nursing_Skills\_source\book_log.py stamp
python optimize_site.py
python _tools\make_editable.py
python Clinical_Nursing_Skills\_source\check_book.py --table
python Clinical_Nursing_Skills\_source\tools\linkcheck.py
```

`build.py` writes a plain page, so `optimize_site.py` has to run again: it adds the share image and the structured
data, and updates the search index and the sitemap dates. It leaves unchanged chapters alone.

## Make the PDF (PowerShell, from the site root)

```powershell
python _tools\skills_pdf\build_skills_pdf.py
python _tools\skills_pdf\build_skills_pdf.py chapters
python Clinical_Nursing_Skills\_source\make_contents.py
```

- It needs `pip install weasyprint beautifulsoup4 pikepdf pillow fonttools pymupdf` and Pango from MSYS2
  (`C:\msys64\mingw64\bin`). All of it is installed on Andrew's PC.
- It reuses the med-surg book's builder (`_tools/medsurg_pdf`). The last step, which shrinks the file, takes a few
  minutes; `$env:NO_SLIM = "1"` skips it for a quick look. The finished file must stay under 25 MiB (Cloudflare).
- The index uses the page numbers of the build before. After any edit, build the book twice, and the print copy twice. The log says "Listed twice: N" when another run is needed. Do not start two builds at the same moment (they write the same cached drawings): leave 40 seconds between them.
- `python _tools\skills_pdf\build_skills_pdf.py print` makes a copy for a print shop (300 dpi pictures, not shrunk) in
  `_tools/skills_pdf/print/`. That folder is not on the website or in git.
- If the build says that the index lists some pages twice, run it once more.
- `python _tools\skills_pdf\check_pdf.py` (and `check_pdf.py print`) checks every page pointer in the finished PDF: contents, answers, appendices and index. It takes a few seconds. The build runs it by itself at the end.
- `tune_figures.py 5` closes the blank gaps that figures leave in a chapter (here Chapter 5) and saves its choices in
  `figure_places.json`. Run it after adding or moving figures. `wide_figures.json` lists pictures with small
  labels, which always print at full width. `large_figures.json` lists tall or square ones that print at about half the width.
  `bigger_figures.json` gives a printed width in points to the few that need a width of their own. Tuning never changes it.
- `crop=(left, top, right, bottom)` in a `figures_chNN.py` entry keeps part of a Commons picture, as fractions of its size, and adds "Cropped." to the credit. Chapter 13 uses `CROP` in `figures.py`.
- The home page (`index.html` in the site root) gives the PDF's size in words: change it there if it changes.

Deploy as for the rest of the site (Cloudflare Worker): commit, then `npx wrangler deploy` from the site root.

## House rules

Andrew wants these, and they are not negotiable:

1. **Written fresh.** Do not copy text from other textbooks or the old PNUR course pages.
2. **Every skill** follows the template: Purpose; a Scope in Practice box (controlled act or not, order or
   initiation, RN/RPN, employer policy); Equipment; a steps table with Action, Reason, Evidence and
   ★ critical steps; open figures with alt text and attribution; Lifespan notes; what to report with an SBAR
   example where it applies; a documentation example.
3. **Critical steps follow the best current evidence**, Canadian first (PHAC, CNO, Diabetes Canada, FIT Canada,
   Canadian TB Standards, PHO, ISMP Canada, product monographs), then systematic reviews. Andrew adapts his
   PNUR lab checklists to the book, not the reverse.
4. **Verify every fact and reference online before writing it.** APA 7 references, every in-text citation
   matched to a reference and every reference cited. Do not invent DOIs; leave one out if you can't confirm it.
5. **Lots of open figures, real images first.** Since December 21, 2026 (Andrew: "I want open source images, disregard
   previous restrictions, in lieu of SVG illustrations"): any open source, not only Commons (open textbooks such as Open RN,
   BCcampus and OpenStax, Servier Medical Art, US federal works, IDDSI, Openverse/Flickr), checking each image's own credit
   line. Public domain, CC0, CC BY, CC BY-SA, CC BY-NC or CC BY-NC-SA (compatible with the book's CC BY-NC-SA). Never ND,
   never stock-site licences. At least 800 × 500 px (or SVG). Look at every image before using it: check that it shows what the caption
   says and does not teach an outdated practice (for example, a dorsogluteal injection).
   **Claude draws nothing.** Andrew, December 21, 2026: "I do not want ANY images to be made by you. Tables are ok, but any images drawn by you need to be replaced." No SVG, chart, flow chart, timeline, scale, icon or 3D render, and no arrow or line added to somebody else's picture. Cropping, putting open pictures side by side and numbering them are fine.
   Where no open image fits, write a table (`_source/chart_tables.py`) or leave the figure out. The build stops at a figure without a source.
6. **Chapter close:** 14 or more questions with rationales, so that every skill has at least one. About half are multiple
   choice; the rest are select-all, order, calculation, matrix, drop-down and bow-tie, with at least 2 for the RN. The key
   must not be guessable: not the longest, not the only one with a reason in it, letters spread. Then an unfolding case and
   key terms. Rules in `AUTHORING.md`.
7. **Plain language, Canadian spelling, SI units**, "client", WCAG 2.1 AA (alt text on every figure).
8. **Scope rules** (state them in every relevant skill): controlled acts need an order or authority to
   initiate; outside hospitals, competent RNs and RPNs may initiate the same list of procedures (O. Reg. 275/94,
   ss. 15 and 15.1; wording in `common.INITIATE`); in hospitals, RNs and RPNs always need an order or directive
   (Public Hospitals Act); employer policy can limit practice.

Check the chapter before handing it over: render it in a browser, open every page, confirm no console
errors, all figures load, every `#fig-…` link resolves, and the reference cross-check passes.

## Still to do

- The review of December 19, 2026 (`REVIEW_FIXES.md`, 24 items) was enacted on December 20, 2026. The second round (15 items), the third round and the fourth round were enacted the same day. The fourth undid the rewording of 44 options that the third had asked for, and asked for ten questions in which the careful answer is right (the last practice question in Ch 1, 5, 9, 10, 14, 15, 17, 18, 19 and 20). **When a check fails, fix the content. Never change words only to pass a check:** if the check is wrong for that case, say why and leave the text alone. Open points for Andrew are in `_source/reviews/QUESTIONS.md`.
- Chapters finished: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20.
- Chapter 13's figures were all viewed on December 19, 2026. Two photos were removed (`vg_photo`, `vl_photo`) because they did not show the technique in the text. Their files are still in `assets/img/cns13/` and are not used.
- The book is on the site: contents page, home page card, search (book code `c`), sitemap, share images, errata and
  accessibility pages, and the PDF. Done December 19, 2026.
- December 23, 2026: Andrew answered every open question (`_source/reviews/DECISIONS.md`, "Andrew's answers"). Do not ask them again.
- Link the matching skills from the PNUR 1019 and PNUR 2024 week guides in Canvas (Andrew does this, or
  asks for it in the Claude app, which has Canvas access through Chrome).
- December 21, 2026: every figure was reviewed and every drawing made for the book is gone. Open images replaced some, 114 became tables (`_source/chart_tables.py`), and the rest were removed. The cover is a public domain photo (`cover_art.py`). The before-and-after page is `C:\Users\andre\Downloads\Open_Images_Review\review.html`. Andrew has since reviewed them (December 22, 2026). Photographs that Andrew could take are in `reviews/LAB_PHOTOS.md`.
- December 21, 2026 (later): 97 more open images were added across the 20 chapters (543 figures now), only as `{{fig:slug}}` lines; no other text changed. Every later figure in a chapter was renumbered. Andrew's review page, with the points for him to decide and what was looked for and not found, is `C:\Users\andre\Downloads\More_Images_Review\review.html` (reports `chNN.json` beside it). `_tools/skills_pdf/figure_places.json` is keyed by figure number: after adding figures, re-key it by slug before `tune_figures.py`.
- The review punch list of December 22, 2026 (deleted the same day; its three open tables are at the end of `DECISIONS.md`) is enacted, apart from what `_source/reviews/DECISIONS.md` lists for Andrew.
- The revised RN and RPN entry-level competencies take effect in Ontario in September 2027 (CNO newsletter, October 2026). `competencies.json` then needs a new mapping: `check_book.py` fails from September 1, 2027 until it is done. Andrew chose summer 2027 for this; the documents, and permission for Claude to read them, come from Andrew.
- All 20 chapters are written. Andrew has reviewed all of the clinical content (December 22, 2026); `common.AUTHOR_REVIEW` says so in the book. Keep the AI statement to one short sentence at the end of `common.made()`: do not remove it, and do not make it more prominent.

## Andrew's preferences

- Give the exact PowerShell command for anything he needs to run (Windows 11).
- No office hours or office location in course materials.
- In slide decks: keep the text-based style, no Claude-made diagrams, default colour for speaker notes.

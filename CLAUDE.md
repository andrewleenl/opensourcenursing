# opensourcenursing.ca

Andrew Lee's open nursing education site (Cloudflare Worker, deployed with `npx wrangler deploy` from this folder).
Andrew uses Windows 11: always give the exact PowerShell command for anything he needs to run.

- `Medical-Surgical_Nursing/`: *Medical-Surgical Nursing: A Canadian Open Text*. `Ch01_…html` to `Ch36_…html` (one self-contained page per chapter), a PowerPoint deck for each, the whole-book PDF, and `units/` (one PDF per unit). Its contents page, `Medical-Surgical_Nursing/index.html`, is made by `_tools/make_medsurg_contents.py` from `CH_DATA` in `index.html` and the frame of the Clinical Nursing Skills contents page. `index.html#medsurg` is the old address and leads there.
  These files were in the site root until December 21, 2026: `_redirects` sends every old address to the new one. In `_redirects`, exact-address lines must stay above any line with a `*` (only 100 rules are read below one).
- `Survival_Math/`: *Survival Math*, a dosage-calculation open text (see its `README.txt`).
- `Clinical_Nursing_Skills/`: *Clinical Nursing Skills: A Canadian Open Text*, 20 chapters, and its PDF (made by `_tools/skills_pdf/`).
  **Read `Clinical_Nursing_Skills/CLAUDE.md` before working on it.**
- `ehrsim.html`, `ehrsim-fr.html`, `loyalist.html`: the EHR simulator (website version, its French version, and the unlisted Loyalist College version). Each is one self-contained file, and the three share one engine: make every engine change in all three (`_tools/sim_checks/apply_edits.py` applies one list of edits to all of them and stops if a text is not found exactly once). After a change run `python _tools/sim_checks/run_all.py` (about twenty minutes, and nothing prints until the end; `quick` takes about two).
- Do not use `git stash` (or check a file out again) to compare with the published version: `core.autocrlf` is on, so every file that Git writes back gets Windows line endings, while the scripts here write plain ones. Use `git show HEAD:<file>` into a scratch folder.
- `games/`: the study games.
- `assets/img/<chapter>/`: figures; `optimize_site.py`: the site-wide page tidy-up script.
- `faculty/`: the faculty section, for instructors only. Every address under `/faculty` opens only with an access code: `_faculty_gate/worker.js` (the `main` Worker in `wrangler.jsonc`, with `run_worker_first`) checks it before any file is served. Never put instructor-only files anywhere else in the site folder.
  **The instructor files are not on GitHub and are not files of the site.** The GitHub repository is public and the site is built from it on every push, so `faculty/.gitignore` keeps everything but the two pages and the README out of Git, and `.assetsignore` keeps the folders inside `faculty/` out of the site's own files. The files live in a private Cloudflare KV namespace (`FACULTY_FILES` in `wrangler.jsonc`), and the gate hands them out at the same addresses once the code is checked. To add or change one: save it in a folder inside `faculty/` (`EHR_Simulator/`, `Test_Banks/<book>/`), add it to the list in `faculty/index.html`, run `python _tools/faculty_upload.py` (add `--prune` to remove stored files that are gone from the folder), then commit and push the page. This computer and its OneDrive copy hold the only copy of those files: see `faculty/README.md`.
  The code is the Cloudflare secret `FACULTY_CODE`, never a file here: `npx wrangler secret put FACULTY_CODE` sets or changes it (several codes, separated by commas, can be active at once; changing a code signs out everyone who used it). `faculty/index.html` and `faculty/sign-in.html` use the font and logo file names that `404.html` uses, and `optimize_site.py` does not look after them: change them by hand if those names change.

## The look of the three books

- Web: `_tools/book_look.css` and `.js` (headings, boxes, questions, tables) and `_tools/book_flow.css` and `.js` (text beside
  figures, figures in rows, the Enlarge button; the two nursing books only). Edit those files, never the copies inside the chapters,
  then run `python optimize_site.py`, which puts them into every chapter. Run it again with `--dry-run`: it should say 0 pages.
- PDFs: `_tools/medsurg_pdf/page_layout.py` holds what both nursing PDFs share: the navy chapter openers, questions in pairs,
  references in two columns, captions and boxes beside figures. Survival Math has the same look in `Survival_Math/_source/pdf.py`.
- PDF fonts: every font file needs a family name of its own (`font_css()` in `build_medsurg_pdf.py`). Files that share one overwrite
  each other in WeasyPrint, and accented letters come out wrong.
- "About This Book" in the med-surg chapters is one text: `about()` in `_tools/medsurg_pdf/book_text.py`. `optimize_site.py` puts it in.
- Do not put cards that must stay whole in CSS columns in a PDF: WeasyPrint becomes many times slower. Set them in pairs.
- Every chapter carries its text twice: in the `data` block, which the page code draws one page at a time, and as plain HTML in `<main>` (`#osn-static`) for readers and search engines without JavaScript. The `data` block is the source: `_tools/static_chapter.py` writes the plain copy from it when `optimize_site.py` runs, and `_tools/static_chapter.css` holds its look. Never edit the plain copy. A new question type or page kind must be added there, or the build stops.
  Follow-up, not done: have the page code read the plain copy and drop the page text from the `data` block, so it is sent once. The 36 med-surg chapters each have their own page code, and the PDF, search, glossary and checking scripts all read the `data` block, so these must change together.
- `practice-test.html` and `mixed-practice.html` share one question bank, which `optimize_site.py` rebuilds from the chapters (client needs come from `_tools/medsurg_pdf/client_needs.json`).
- The site menu under the header (`SITE_MENU` in `optimize_site.py`) goes on the homepage and every page that is not a chapter. Chapters get two of its links at the top of their side menu.
- Citations are `meta.cite`, made by `_tools/chapter_record.py` from `_tools/books.json` (year, edition, ISBN, DOI). Do not type one in a chapter.
- "Last updated" and the review note on each chapter's first page are `meta.latest` and `meta.review`, which `optimize_site.py` fills in (`_tools/chapter_record.py`). The date changes by itself when the chapter's words change; the dates are kept in `_tools/chapter_dates.json`. An outside reviewer is added in `_tools/reviewers.json` (med-surg and math) or `REVIEWER_SIGNOFF.md` (skills), never in a chapter.
- Links between pages leave out `.html` and `index.html` (`../errata#clinical`, `../`), because Cloudflare redirects the longer forms. Sources and scripts may still write `.html`: `clean_links()` in `optimize_site.py` changes every link to a page of this site, in the text and in the data.
- `medications.html` is written by `python _tools/make_medications.py` from the bracketed drug classes in the chapters. Run it after a chapter's medications change, then `optimize_site.py`. Corrections go in `_tools/medications.txt`.
- `my-progress.html` reads each chapter's saved record on the reader's device (`meta.store`: `read` and `ans`, or `visited` and `q` in Chapter 36). A new store name or shape must be handled there; `optimize_site.py` writes the list of chapters into the page.
- `lab-drill.html` takes its tests and ranges from `SI_LABS` in `index.html` (`build_labs` in `optimize_site.py`). Edit the lab table there, never the drill's copy; a new row must read as "a–b unit" with "< x or > y", or be added to `LAB_SKIP`.

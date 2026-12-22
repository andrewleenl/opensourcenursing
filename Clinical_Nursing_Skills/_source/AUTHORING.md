# How to write a chapter (working notes)

`BOOK_PLAN.md` says what goes in each chapter. This file says how a chapter is made. The models are Chapter 1
(`ch01_*.py`, `figures_ch01.py`) and Chapter 13 (`ch13_*.py`). Read both before you write.

## Files for chapter NN

| File | Holds |
|---|---|
| `chNN_a.py` | `OUTCOMES = outcomes(N)` and `INTRO` |
| `competencies.json` | every chapter's outcomes and the CNO competency numbers they meet (shared) |
| `chNN_b.py`, `chNN_c.py` (add `_c2` and so on if long) | one constant per skill |
| `chNN_d.py` | `SUMMARY`, `CASE`, `Q`, `PRACTICE_QIDS`, `TERMS`, `REFS`, `ABOUT` |
| `chNN_meta.py` | title, file name, opening line, description, the list of skills (copy `ch01_meta.py`) |
| `figures_chNN.py` | `FIGS` (copy `figures_ch01.py`) |
| `chart_tables.py` | tables that replaced charts: put `{{tab:slug}}` in the chapter |

Shared files: `lib.py`, `common.py`, `build.py`, the checkers. Do not change them for one chapter. References that are not in
`common.REFLIB` go in your own `REFS` list.

Placeholders: `{ID}` is the page id; `{{fig:slug}}` places a figure; `{{ref:slug}}` writes "Figure N.x". Every figure in `FIGS` is
placed exactly once. Every question is placed exactly once: in the case (`data-qids`) or in `PRACTICE_QIDS`.

## Order of work

1. Read the plan for the chapter, then **research first**: list every critical step and find the source that supports it.
2. Choose figures and look at each one.
3. Write. 4. Build. 5. Check. 6. Look at the pages. 7. Reread against the sources.

## Evidence rules

**Order of sources** (the book prints this on "How to Use This Book", from `common.HIERARCHY`): Ontario law, CNO and Ontario guidelines; then Canadian guidelines and
product monographs; then international guidelines; then primary studies and reviews; then another agency's published policy. A textbook or "standard nursing practice" supports a
step only when none of these covers it. Where a starred step rests on a source from outside Canada, the note under the table says that no Ontario or Canadian source was found.


- Open and read a source before you cite it. Cite it only for what it says. If no source says it, write "Agency policy" or
  "Standard nursing practice" in the Evidence column. That is honest and is used in Chapter 1.
- Canadian guidance first: CNO, PHAC, Public Health Ontario/PIDAC, RNAO, ISMP Canada, Diabetes Canada, Hypertension Canada, Heart & Stroke,
  Wounds Canada, Canadian Standards Association, Ontario law, Health Canada monographs. Then systematic reviews and international guidelines
  (Cochrane, NICE, WHO, AHA/ILCOR, INS, EPUAP/NPIAP). Then open texts (Doyle & McCutcheon, 2015; Open RN).
- Check that it is the **current** edition. Guidance changes: search for updates up to the date of writing.
- Where evidence differs from traditional teaching, teach the evidence and say so in the text ("You may still see ... The evidence does not support it").
- Where sources disagree, say so and tell the student to follow agency policy.
- **Critical steps need a strong source.** Every ★ step cites a guideline, standard, law, product monograph or primary study. A general
  textbook (Doyle & McCutcheon, Open RN, Lapum), a patient handout, or "Agency policy" may stand beside one of these, never alone.
  `check_chapter.py` reports any that does. Look first at the RNAO best practice guidelines (rnao.ca/bpg, current edition), then other Ontario and Canadian guidance.
- **Type of evidence:** `steps()` prints it under the sources, from `evidence_types.json` (one type for each source and year, by chapter). A new source needs a type there, or the build stops.
  Choose it from what the document is, not from how well it fits the step. `python evidence.py` counts them; `python evidence.py lists` rewrites `reviews/EVIDENCE_LISTS.md`.
- Legal and scope facts: `common.INITIATE` is the standard wording for initiation. RNs and RPNs have the **same** initiation list (O. Reg. 275/94, ss. 15 and 15.1).
- **College documents:** never type their years. Write `CNO, {y:scope}` or `CNO ({y:scope})`, and `ref("scope")` in REFS. `common.CNO` holds the year of each
  (`rn`, `rpn`, `scope`, `conduct`, `council`, `consent`, `directives`, `documentation`, `medication`, `deathcert`), and the builder adds letters. In an f-string write `{{y:scope}}`.
- No reference to a staff-only site (`extranet.`, `intranet.`, `staffnet.`) when a public version or another source exists. No work dated after the edition.
- References: APA 7, checked with `tools/cite.py`. Never guess a DOI, page range or date.

## Writing rules

- Plain language: short sentences, common words, active voice. Canadian spelling. SI units. "Client", not "patient" (except in quotations, titles and image names).
- Written fresh: never copy sentences from a source.
- Explain an abbreviation the first time on each skill page: "nasogastric (NG) tube".
- Steps: one action each. **★ marks a critical step: skip it or do it wrongly, and this step on its own could injure the client or you, and no later
  step would catch the mistake.** Good practice, comfort, efficiency and documentation are not starred. Expect about a third of the steps; be ready to defend each one
  to a student who failed on it. Decided by Andrew, December 22, 2026: **a starred step is one action that a teacher can watch and score**, never four or more sentences,
  even when the table grows past 14 steps. Supporting detail goes in the Reason column or in the next step, without a star.
- The routine from Section 1.1 is a step of its own, without a star and with nothing beside it ("Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1").
  It is step 1, unless something urgent or a check before the visit comes first. The closing routine is the last step. `step_rules.py` holds these rules and `check_chapter.py` runs them.
- When you split a step, do not copy its sources to every part: each new step cites only the sources that support it.
- When you add or split a step, correct every mention of a step number in that table: source notes, questions, other sections.
- Every figure is mentioned where the reader needs it: `(<a href="#fig-slug">{{ref:slug}}</a>)`. `check_chapter.py` reports a figure that is not.
- Fictional people only, with varied backgrounds. Use "they" when a person's pronouns are not given. Students sign as "PN student" or "BScN student", never "RPN student" or "SN" ("RPN" is a protected title).
- Vary the dates in documentation examples. Write "subcut" in orders and charting and "subcutaneous" in text, never "SC"; write "mmHg".
- No em dashes in prose (the signature rule in `doc()` is the exception). No brand names unless students need them.
- Every skill page has: purpose, scope box, equipment, steps, figures, lifespan box, what to report (with `sbar()` where a report is likely), and a documentation example.
- `box("deeper", ...)` is for everyone: the research behind a step. `box("rn", ...)` is the **RN Focus** box: what an RN student needs beyond the core, for clients who are
  complex, less predictable or at higher risk. Every chapter has at least one.
- Put equity, cultural safety and Indigenous health where they change how the skill is done, with a Canadian source, not in a paragraph of their own at the end.
- Tables are numbered N.1 (outcomes), N.2 and so on, in page order. Captions say what the table shows.

## Figures

- `find_figures.py` searches Commons and makes contact sheets. `research/commons_nursing_collections.txt` lists 836 usable open nursing images: search it first.
- Licences: public domain, CC0, CC BY, CC BY-SA, CC BY-NC or CC BY-NC-SA. Never ND. At least 800 × 500 px, or SVG.
- **Look at every image** at a size where you can judge it. Reject: identifiable faces (drawn faces are fine), real personal information, graphic or undignified images,
  outdated or wrong technique (no gloves where needed, jewellery, recapping, rolled sleeves missing), prominent brands, anything that does not match the caption.
- Aim for 3 to 6 per skill where good ones exist. Fewer good figures are better than weak ones.
- **Claude draws nothing.** Andrew, December 21, 2026: "I do not want ANY images to be made by you. Tables are ok, but any images drawn by you need to be replaced." No SVG, chart, flow chart, timeline, scale, icon or 3D render, and no arrow or line added to somebody else's picture. Where no open image fits, write a table or leave the figure out.
- Alt text says what is in the picture. The caption says what to notice.

## Questions

5 in the case and the rest in the practice set. **Every skill has at least one question**, named in `"skill": ["5.3"]`. At least two questions per chapter are tagged "RN" (complex,
less predictable situations, delegation, assignment); the rest are "Core". `qtypes.py` describes the formats: multiple choice, select-all, calculation, put in order, matrix, drop-down and bow-tie.
Use at least four formats in a chapter, and vary the mix from chapter to chapter. The builder numbers the questions (Q5-01, Q5-02 ...) in reading order.

No answer-key cues:
- All options in an item have the same shape and about the same length. If one gives a reason ("because", "so that"), all do, or a true reason is on the key.
- Over a chapter, the key is the shortest option about a quarter of the time and the longest about a quarter of the time. Spread the keys over A to D.
- "Call" or "phone" is sometimes the wrong first move: no more than half of the options that say it are right.
- In "put in order" questions, option A is the right first step in 15 to 30% of them across the book.
- Every calculation question has its sum in `calc_checks.json`, so that a script can work out the answer from the stem.
- Select-all items have from two right answers to all but one; vary the number, and spread them over the positions (A is not always right).
- Wrong options are real mistakes that students make. No option is silly, and no "all of the above".

The rationale explains every option and cites its source. Calculations show the working. Use realistic numbers, with the unit in the question and no trailing zeros.

## Commands (from `_source`)

```
python resolve_figures.py NN                                   look up size, author and licence on Commons
cd ..\.. ; python Clinical_Nursing_Skills\_source\download_figures.py NN ; cd Clinical_Nursing_Skills\_source
python build.py NN
python check_chapter.py ..\CNSNN_Title.html                    must end with "0 problems"
python book_log.py stamp                                       after adding a dated entry to changelog.json: ties it to this build, and updates errata.html
python check_book.py --table                                   whole-book checks; writes reports\coverage.md and critical_steps.md
python tools\linkcheck.py NN                                   tests every DOI and link; writes reports\links.md
python browser_check.py ..\CNSNN_Title.html SHOTS_FOLDER       must end with "0 browser problems"; look at the screenshots
python tools\cite.py "doi or title" ...                        APA reference from Crossref
python tools\pm.py PMID "search words" ...                     PubMed abstracts
python tools\fetch.py FOLDER name=url ...                     save web pages and PDFs as text (keep FOLDER outside the website)
python tools\fetchjs.py FOLDER name=url ...                   the same for pages that need a browser (e-Laws)
python tools\montage.py out.jpg 620 shot.png:0-2400 ...       put screenshots side by side
```

`find_figures.py`, `browser_check.py` and the resizing in `download_figures.py` need `pip install pillow playwright`.

## Check references to other chapters

`python tools/xref.py 8` lists every "Section N.N" in Chapter 8 that points to another chapter, beside that section's real title. Read the list, and fix any that do not match.

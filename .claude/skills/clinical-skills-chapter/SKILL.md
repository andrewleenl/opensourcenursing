---
name: clinical-skills-chapter
description: Write, build, check or fix a chapter of Andrew's open textbook Clinical Nursing Skills: A Canadian Open Text (Clinical_Nursing_Skills/ on opensourcenursing.ca). Use for any work on the clinical skills book, its figures, or its chapter pages.
---

# Clinical Nursing Skills chapter

Andrew Lee (Professor of Nursing, Loyalist College) is writing *Clinical Nursing Skills: A Canadian Open Text*
(CC BY-NC-SA 4.0): every psychomotor skill an Ontario RPN or RN student needs to meet the CNO entry-to-practice
competencies. Chapter 13 (Injections) is finished and is the model for every other chapter.

Read these first, every time:
- `Clinical_Nursing_Skills/CLAUDE.md`: file map, house rules, what is still to do.
- `Clinical_Nursing_Skills/_source/BOOK_PLAN.md`: the 20 chapters, each skill with its RN/RPN competency codes,
  controlled-act code and where it is taught, the chapter template, and Andrew's decisions.
- `Clinical_Nursing_Skills/_source/ch13_a.py` … `ch13_d.py` and `lib.py`: the finished model. Match its depth,
  tone and structure.

Andrew works on Windows 11. Whenever he has to run something, give the exact PowerShell command.

## The non-negotiables

1. **Write fresh.** No text copied from other books, the old PNUR pages or the web. Plain language, Canadian
   spelling, SI units, "client".
2. **Best current evidence for every critical step.** Canadian sources first (CNO standards, PHAC and the
   Canadian Immunization Guide, Canadian TB Standards, Public Health Ontario, IPAC Canada, ISMP Canada, Diabetes
   Canada, FIT Canada, Hypertension Canada, Heart and Stroke, RNAO best practice guidelines, Health Canada
   product monographs, Ontario regulations), then systematic reviews and meta-analyses, then open nursing
   texts (BCcampus *Clinical Procedures for Safer Patient Care*, Open RN *Nursing Skills*). Where the evidence
   has moved on from traditional teaching (as with aspiration or the dorsogluteal site), teach the evidence
   and say so plainly. Andrew adapts his lab checklists to the book.
3. **Verify everything online before you write it**: every number, every recommendation, every reference.
   APA 7. Never invent a DOI, page range or date; leave it out, or use (n.d.), if you can't confirm it.
   Every in-text citation must be in the reference list and every reference must be cited.
4. **Many open figures.** See "Figures" below.
5. **Scope rules in every relevant skill**: controlled acts need an order or the authority to initiate; since
   July 1, 2023, competent RPNs may initiate four procedures in some settings (wound irrigating, probing,
   debriding and packing; venipuncture to start and maintain a peripheral IV; instrument or finger beyond the
   labia majora; instrument or finger into an artificial opening); RPNs in hospitals always need an order
   (Public Hospitals Act); employer policy can limit practice; RPNs consult the RN when the client is complex,
   unpredictable or at high risk of a negative outcome.
6. **Accessibility**: WCAG 2.1 AA. Alt text on every figure that says what the image shows; tables with
   captions and header cells; nothing conveyed by colour alone.

## Chapter structure (copy Chapter 13)

- **Learning Outcomes**: a table mapping each outcome to RN codes (role and number, for example
  "Clinician 1.11") and RPN codes (numbers), from BOOK_PLAN.md.
- **Introduction**: what all the skills in the chapter share, with a Canadian Context box.
- **One page per skill** (`sNN-1`, `sNN-2` …), built with `skill_open()` then:
  Purpose → Scope in Practice box → Equipment → Steps table (`steps()`: Action, Reason, Evidence, ★ critical
  steps; critical = missing or botching it could harm the client or nurse) → figures → Lifespan box →
  What to report with an SBAR example (`sbar()`) where it applies → Documentation example (`doc()`).
  Callouts use `box()` kinds: scope, safety, life, teach, judge, canada, deeper.
- **Summary** (key takeaways), **Key Terms** (20 to 30), **an unfolding case** in stages with question slots,
  **Practice Questions**, **References** (with Figure Credits, generated), **About This Book**.
- **Questions**: 5 to 10 in REx-PN/NCLEX style, about 80% multiple choice and 20% select-all, each with a
  rationale that explains why each option is right or wrong and cites the source. Tag "Core" (all students)
  or "RN" (complex, less predictable situations). The key must never be the longest option; spread the keys
  across the letters.

## Figures

1. Search Wikimedia Commons through its API (you have internet on this PC): `generator=search` and
   `generator=categorymembers` with `prop=imageinfo&iiprop=size|mime|extmetadata`. Useful categories:
   "Clinical Procedures for Safer Patient Care" (BCIT, CC BY 4.0), "Home care clinical skills" (BruceBlaus,
   CC BY-SA 4.0), and the category of each skill's subject. Send a User-Agent header with Andrew's contact
   (opensourcenursing.ca; andrew@opensourcenursing.ca).
2. **Licence**: public domain, CC0, CC BY, CC BY-SA, CC BY-NC or CC BY-NC-SA. Never ND, never "fair use", never
   unknown.
3. **Size**: at least 800 × 500 px, or SVG.
4. **Look at every candidate** (download a thumbnail and view it) before using it. Reject images that teach
   outdated practice (for example "the correct place to give a shot in the rear end"), show identifiable
   faces, are graphic, show brand names prominently without need, or don't match the caption. Write the alt
   text from what you actually see.
5. Aim for 3 to 6 figures per skill. **Claude draws nothing.** Andrew, December 21, 2026: "I do not want ANY images to be made by you. Tables are ok, but any images drawn by you need to be replaced." No SVG, chart, flow chart, timeline, scale, icon or 3D render, and no arrow or line added to somebody else's picture. 
   Where nothing open fits, write a table or leave the figure out. For a technique, a lab photograph is better still: add it to
   `reviews/LAB_PHOTOS.md`.
6. Record each figure in a `figures_chNN.py` list like `figures.py` (slug, Commons title, file name
   `cnsNN_slug.ext`, author, licence, alt text, caption), write `figures_chNN.json` the way Chapter 13 did, and
   download with:
   ```powershell
   python Clinical_Nursing_Skills\_source\download_figures.py NN
   ```
   Commons serves resized images only at fixed widths (for example 1280 or 1920 px) or at the original size,
   so the downloader accepts any image with the right proportions and shrinks it with Pillow
   (`pip install pillow`). Never require an exact pixel width.

## Build, check, deliver

1. Generalize `build.py` the first time you build a chapter other than 13: chapter number, title, file name,
   intro line and content modules become parameters, and Chapter 13 must still build the same. The page shell
   is any Medical-Surgical chapter (`Medical-Surgical_Nursing/Ch22_Diabetes.html`); `build.py` swaps in the content, fixes the titles,
   metadata and relative paths (the chapter sits one folder below the site root), and adds the skills styles.
2. Build, then check:
   ```powershell
   cd C:\Users\andre\OneDrive\Documents\GitHub\opensourcenursing\Clinical_Nursing_Skills\_source
   python build.py ..\..\Medical-Surgical_Nursing\Ch22_Diabetes.html ..\CNSNN_Title.html
   cd ..\..
   python Clinical_Nursing_Skills\_source\check_chapter.py Clinical_Nursing_Skills\CNSNN_Title.html
   ```
   Fix every PROBLEM line. Then open the page in a browser (or Playwright) and click through every page:
   no console errors, every figure loads and is readable, the steps tables, case and questions work in light
   and dark themes, and on a phone-width window.
3. Reread the chapter once as a fresh reviewer against its sources, and fix anything that a source does not
   support.
4. Update `Clinical_Nursing_Skills/CLAUDE.md` ("Still to do") and, if the plan changed, `BOOK_PLAN.md`.
5. Tell Andrew in a few lines what was written, which critical steps differ from traditional teaching, and
   the PowerShell commands to download figures and deploy (`npx wrangler deploy` from the site root, after
   committing).

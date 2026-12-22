# opensourcenursing.ca

Andrew Lee's open nursing education site (Cloudflare Worker, deployed with `npx wrangler deploy` from this folder).
Andrew uses Windows 11: always give the exact PowerShell command for anything he needs to run.

- `Medical-Surgical_Nursing/`: *Medical-Surgical Nursing: A Canadian Open Text*. `Ch01_…html` to `Ch36_…html` (one self-contained page per chapter), a PowerPoint deck for each, the whole-book PDF, and `units/` (one PDF per unit). The chapter list is on the homepage (`index.html#medsurg`).
  These files were in the site root until December 21, 2026: `_redirects` sends every old address to the new one. In `_redirects`, exact-address lines must stay above any line with a `*` (only 100 rules are read below one).
- `Survival_Math/`: *Survival Math*, a dosage-calculation open text (see its `README.txt`).
- `Clinical_Nursing_Skills/`: *Clinical Nursing Skills: A Canadian Open Text*, 20 chapters, and its PDF (made by `_tools/skills_pdf/`).
  **Read `Clinical_Nursing_Skills/CLAUDE.md` before working on it.**
- `ehrsim.html`, `games/`: the EHR simulator and the study games.
- `assets/img/<chapter>/`: figures; `optimize_site.py`: the site-wide page tidy-up script.

# opensourcenursing.ca

Andrew Lee's open nursing education site (Cloudflare Worker, deployed with `npx wrangler deploy` from this folder).
Andrew uses Windows 11: always give the exact PowerShell command for anything he needs to run.

- `Ch01_…html` to `Ch36_…html`: *Medical-Surgical Nursing: A Canadian Open Text* (one self-contained page per chapter).
- `Survival_Math/`: *Survival Math*, a dosage-calculation open text (see its `README.txt`).
- `Clinical_Nursing_Skills/`: *Clinical Nursing Skills: A Canadian Open Text*, 20 chapters, and its PDF (made by `_tools/skills_pdf/`).
  **Read `Clinical_Nursing_Skills/CLAUDE.md` before working on it.**
- `ehrsim.html`, `games/`: the EHR simulator and the study games.
- `assets/img/<chapter>/`: figures; `optimize_site.py`: the site-wide page tidy-up script.

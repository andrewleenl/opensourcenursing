# The faculty folder

Everything here is for instructors only. Every address under `/faculty` on the website opens only with the access
code (`_faculty_gate/worker.js`).

**This folder is not on GitHub, except its two pages and this file.** The GitHub repository is public, so
`.gitignore` in this folder keeps the PDFs, Word files and .zip files out of it. They reach the website only with
`npx wrangler deploy`, which uploads this folder from this computer. Because of that, this computer (and its OneDrive
copy) holds the only copy of what is published here. Do not remove `.gitignore`, and before a commit check that Git
lists no PDF, Word or .zip file from this folder.

## What is where

| Folder or file | What it holds |
|---|---|
| `index.html` | The faculty page: one section for each group of resources |
| `sign-in.html` | The page that asks for the access code |
| `EHR_Simulator\` | The EHR simulator instructor guide, in English and in French (PDF) |
| `Test_Banks\Medical-Surgical_Nursing\Word\` | One Word file for each chapter: both question sets with answers, rationales and labels |
| `Test_Banks\Medical-Surgical_Nursing\Canvas_import\` | Two Canvas import files (QTI .zip) for each chapter: the REx-PN set and the NCLEX-RN set |
| `Test_Banks\Medical-Surgical_Nursing\All_*.zip` | The same files in three downloads: all Word files, all REx-PN files, all NCLEX-RN files |

## Where the files come from

- **Instructor guides.** Built from `ehrsim.html` and `ehrsim-fr.html` as they were on December 24, 2026. When a
  simulation changes, the guides need to be built again. The PDFs here are compressed copies (tagged, with bookmarks).
- **Test banks.** Copies of `Documents\Test Banks\Medical-Surgical Nursing\Word` and `Canvas import`. The originals,
  the review notes and the scripts stay there. File names here have underscores in place of spaces, no commas, and a
  hyphen in "Acid-Base", so that they work as web addresses. After a bank is rendered again, copy the new files here
  under the same names and make the three `All_*.zip` files again.

## Adding a resource

1. Save the file in the folder for its group. A new group (the next book's test bank, for example) gets a folder of
   its own: `Test_Banks\Clinical_Nursing_Skills\`, `Test_Banks\Survival_Math\`.
2. Use letters, numbers, underscores and hyphens in the file name: no spaces or commas.
3. In `index.html`, copy one list item in the right section and change its title, its one-line description and its
   address. A new group gets its own heading and list, and a button in the row at the top of the page.
4. Publish:

```powershell
cd "C:\Users\andre\OneDrive\Documents\GitHub\opensourcenursing"; npx wrangler deploy
```

Nothing in this folder is kept by browsers or listed by search engines, so every download comes fresh from the site.
`optimize_site.py` does not look after the two pages here: their fonts and logo names are the ones `404.html` uses.

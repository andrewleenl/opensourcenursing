# The faculty folder

Everything here is for instructors only. Every address under `/faculty` on the website opens only with the access
code (`_faculty_gate/worker.js`).

**The instructor files are not on GitHub, and they are not files of the website.** The GitHub repository is public
and the website is built from it on every push, so two things keep the PDFs, Word files and .zip files out:
`.gitignore` in this folder keeps them out of Git, and `.assetsignore` (in the site folder) keeps every folder inside
this one out of the site's own files. Only the two pages and this file are in Git.

The files are kept in **private Cloudflare storage** instead (a KV namespace named `opensourcenursing-faculty-files`,
bound as `FACULTY_FILES` in `wrangler.jsonc`). The gate hands a file out at its usual address, `/faculty/` and then
its path in this folder, once the access code has been checked. This command sends the files there:

```powershell
cd "C:\Users\andre\OneDrive\Documents\GitHub\opensourcenursing"; python _tools\faculty_upload.py
```

It sends only what is new or changed, and it says so if the page links to a file that is not in the folder. Add
`--prune` to remove stored files that are no longer in the folder, or `--check` to see what it would do.

This computer (and its OneDrive copy) holds the only copy of these files outside Cloudflare. Do not remove
`.gitignore`, and before a commit check that Git lists no PDF, Word or .zip file from this folder.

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
  under the same names, make the three `All_*.zip` files again, and run `python _tools\faculty_upload.py`.

## Adding a resource

1. Save the file in the folder for its group, not at the top of `faculty\`. A new group (the next book's test bank, for example) gets a folder of
   its own: `Test_Banks\Clinical_Nursing_Skills\`, `Test_Banks\Survival_Math\`.
2. Use letters, numbers, underscores and hyphens in the file name: no spaces or commas.
3. In `index.html`, copy one list item in the right section and change its title, its one-line description and its
   address. A new group gets its own heading and list, and a button in the row at the top of the page.
4. Send the file to private storage:

```powershell
cd "C:\Users\andre\OneDrive\Documents\GitHub\opensourcenursing"; python _tools\faculty_upload.py
```

5. Commit and push `index.html`, which publishes the page. A stored file can take about a minute to show.

Nothing in this folder is kept by browsers or listed by search engines, so every download comes fresh from the site.
One stored file can be at most 24 MB.
`optimize_site.py` does not look after the two pages here: their fonts and logo names are the ones `404.html` uses.

# Task: replace and fix figures in Clinical Nursing Skills

You are working in the repo for *Clinical Nursing Skills: A Canadian Open Text* (Andrew Lee, opensourcenursing.ca). A figure review on 21 December 2026 found figures to replace, edit and enlarge. This file tells you what to change. The file `download_cns_replacement_figures.py` in this folder fetches the new images.

## Ground rules

- Read `CLAUDE.md` first. Where it sets a convention (file layout, image processing, credit wording, build steps), follow it over anything in this file.
- Before editing, find out how figures are stored: open the source for Figure 5.9 and one multi-panel figure (for example Figure 15.8) and copy their patterns exactly.
- Work on a new git branch. Commit when done. Do not push, deploy or publish.
- Figure numbers must not change. Every replacement keeps its number.
- Change only the figures and captions listed here. Do not edit step tables, rationales, doses or any other clinical text. If a replacement makes nearby text wrong, stop and report it instead of fixing it.
- Use only the images the script downloads. If a download fails or is blocked, report it. Do not find a substitute.
- Each figure in this book has four parts that must stay in step: the image, the caption, the credit line under the figure, and the entry in the chapter-end "Figure credits" list. It also has alt text. Update all of them for every figure you touch.

## Step 1: fetch the images

```powershell
py -m pip install requests pillow
py .\download_cns_replacement_figures.py --out figures_incoming
```

This writes the images and `figures_incoming\figures_metadata.json`. The JSON holds, for each image, a suggested caption, alt text, and the title, author, source link and licence. Treat the JSON as the source of truth for attribution. Rename files to the repo's own naming convention when you move them in.

Entries marked `"role": "nearest"` are not to be used (see Step 4).

## Step 2: replace these seven figures

Write credit lines in the book's existing style: `Image: "Title" by Author, via Wikimedia Commons, Licence.`

| Fig. | New image file (in figures_incoming) | Caption | Credit |
|---|---|---|---|
| 5.9 | `ch05_fig09_blood_pressure_seated_arm_supported.png` | Keep as is. | "202306 Blood Pressure Measurement Female" by DataBase Center for Life Science (DBCLS), via Wikimedia Commons, CC BY 4.0. |
| 6.20 | `ch06_fig20_capillary_refill_toe.jpg` | Keep as is. | "Assess capillary refill" by Glynda Rees Doyle and Jodie Anita McCutcheon, in Clinical Procedures for Safer Patient Care (BCcampus), via Wikimedia Commons, CC BY 4.0. |
| 11.4 | `ch11_fig04_urine_strip_colour_chart.jpg` | The caption says the chart is "on the bottle". This photo shows the chart on a packet. Change that phrase to "on the bottle or packet"; keep the rest. | Full title is in the JSON. By Hxa098020, via Wikimedia Commons, CC BY-SA 4.0. |
| 6.16 | `ch06_fig16_stroke_fast_signs.png` | Keep the existing sentences. Add one sentence that names the four parts shown: face drooping, arm weakness, speech difficulty, time to call 911. | "Identify the symptoms of a stroke using the FAST method" by U.S. Food and Drug Administration (vector by Fvasconce), via Wikimedia Commons, Public domain. |
| 12.19 | `ch12_fig19_spacer_with_mask_child.jpg` | Keep as is. | "Asthma spacer" by Tradimus, via Wikimedia Commons, CC BY-SA 3.0. |
| 13.7 | `ch13_fig07_insulin_vial_fiasp.jpg` | See note A. | "Fiasp Vial" by MallardTV, via Wikimedia Commons, CC0. |
| 15.11 | `ch15_fig11a_…`, `ch15_fig11b_…`, `ch15_fig11c_…` | See note B. | See note B. |

Alternates are also downloaded (`_alt_` and `_pair_` in the name). Do not use them unless Andrew asks.

**Note A, Figure 13.7.** The old photo was a Czech vial of regular insulin and the caption explains its "IU" label. The new photo is a US vial of insulin aspart labelled "100 units/mL". In the caption: change "regular insulin" to "insulin aspart, a rapid-acting insulin"; replace the sentence about Czechia and IU with one saying the label is from the United States and writes "units", as you must in Canada. Leave every other sentence alone. Then search the chapter for text that refers to Figure 13.7 as regular insulin, and list what you find for Andrew. Do not change it.

**Note B, Figure 15.11.** Build one three-panel figure, numbered 1 to 3 in the same way the book's other multi-panel figures are numbered, in the order a, b, c. All three photos are from the same CC BY 4.0 book, so they may be combined. The photos show forceps and gauze on a manikin, so change only the opening of the caption from "with clean gloves and gauze" to "with forceps and gauze, shown on a manikin". Add panel references if they fit: 1, centre to one end; 2, centre to the other end; 3, beside the line. Keep the rest of the caption. Credit: `Photos: "Using a sterile swab or gauze, clean the suture line…" and two further photos by Glynda Rees Doyle and Jodie Anita McCutcheon, in Clinical Procedures for Safer Patient Care (BCcampus), CC BY 4.0. Numbered and placed side by side.` Take the three exact titles from the JSON for the chapter-end list.

## Step 3: edit two figures from their existing sources

- **Figure 2.19.** Use `ch02_fig19_room_pressure_monitor_fullsize.jpg` (the same photo as now, at full size). Crop to the lit monitor so the screen fills most of the frame and the reading "Negative Room −36.1 Pa" is legible. Keep the caption. Add "Cropped." to the credit.
- **Figure 16.3.** Use `ch16_fig03_oxygen_devices_image_pack.png` (same source as now). Crop to the middle row of six devices only. Add a text label under each, left to right: nasal prongs, simple mask, mask with reservoir bag, Venturi mask, high-flow nasal prongs, non-invasive ventilation mask. Rewrite the start of the caption so it no longer says "in the two lower rows". Add "Cropped to one row; labels added." to the credit. Show it at full text width.

## Step 4: leave these four alone

No suitable open image was found for Figures 3.33 (passive range of motion), 3.10 (logroll), 3.17 (ceiling lift) and 20.5 (infant length board). Do not change them and do not use the `nearest` downloads. List them in your report as "needs Andrew's own lab photo".

## Step 5: enlarge eleven figures (optional; skip if Andrew says replacements only)

These are good images shown too small for their labels to be read. Set each to the full text width, using whatever class or setting the book already uses for full-width figures. Do not upscale the image files; use the full-size originals if the repo has them.

13.13, 14.8, 14.20, 19.21, 11.11, 19.3, 8.10, 15.34, 16.5, 2.13, 13.5

Also show the new 11.4, 6.16 and 15.11 at full text width.

## Step 6: credit tidy-up (optional; report-only items are marked)

- Figures 2.3, 3.1, 5.6, 10.4, 12.12, 12.24, 17.10 and 18.10 have an entry in the chapter-end list but no credit line under the figure. Add the under-figure credit, copied from the chapter-end entry.
- **Report only.** About 18 OpenStax figures are credited as CC BY-NC-SA 4.0. The preface of OpenStax *Clinical Nursing Skills* states CC BY 4.0. Check the preface of each OpenStax title used (Clinical Nursing Skills, Medical-Surgical Nursing, Fundamentals of Nursing, Maternal-Newborn Nursing) and list which credits disagree. Do not change them until Andrew confirms.
- **Report only.** Figure 16.20 is credited to "Unknown author", CC0. Open its Commons page and report what the page says about source and author.

## Step 7: check and report

1. Rebuild the book the way `CLAUDE.md` describes, and run the repo's existing check scripts.
2. Open the rebuilt output at each changed figure and confirm: the image shows, the number is unchanged, the caption and credit match the image, alt text is present, and the chapter-end entry matches the credit line.
3. Confirm no other figure moved or lost its image.
4. If the repo keeps a change log or errata page, add a dated entry listing the figures changed.
5. Delete `figures_incoming` only after the images you used are in place; leave unused alternates out of the repo.

Finish with a short report: a table of figures changed (what was done), the four left for Andrew's photos, any download that failed, the text found under Note A, and the two report-only findings from Step 6.

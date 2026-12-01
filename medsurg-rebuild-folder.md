---
description: Run medsurg-essentials-rebuild on the chapters and decks in the current folder and save the rebuilt files, under their original names, in a separate folder
argument-hint: "[output-folder-name] [unattended]"
---

# Rebuild this folder with medsurg-essentials-rebuild

Run the `medsurg-essentials-rebuild` skill on the source chapters and PowerPoint decks in the current working directory. The originals stay exactly as they are. Each rebuilt chapter and deck is saved in a separate output folder under the same filename as the original it replaces.

Arguments given: `$ARGUMENTS`

- **Output folder name:** the first argument that is not the word `unattended`. If there is none, use `rebuilt`.
- **`unattended`:** if this word is present, Andrew is not watching. Do not wait at checkpoints; follow the skill's own rule for an unattended run (continue with the plan as sent and say so at the top of the review).

Load the skill with the Skill tool and read it in full before doing anything else. Everything in it applies here: the rules, the three questions, the open-licence requirements, every QA check, and the two phases on two models. The sections below only adapt it to this setting.

## What changes because this is Claude Code on Andrew's own computer

The skill was written for the Claude app, where files are uploaded and sent back through the chat. Here you are in a terminal, working directly in a folder on Andrew's computer. Apply these four adaptations. Where they disagree with the skill, they win; on everything else the skill wins.

1. **Delivery.** There is no SendUserFile or SendUserMessage tool here. Wherever the skill says to send a file, write it to the place given under "Folder layout" and print its path. Wherever it says to send a message, print the message in the terminal.
2. **Filenames.** The skill's delivery section names files `<Name>_Essentials.*`. Do not use those names. A rebuilt chapter or deck takes the exact filename of its original, so Andrew can swap one folder for the other without renaming anything. If the format has to change (the skill rebuilds a PDF chapter as `.docx`), keep the base name, change only the extension, and say so in the final summary.
3. **Originals are read-only.** Never edit, move, rename or delete anything outside the output folder. Copy each source into its working folder and work on the copy. Run Python that reads source files with `-I`, as the skill says.
4. **Figures.** This computer has normal internet access, so after writing a figure download script, run it yourself with its output going to that pair's working folder, then look at every downloaded file as the skill requires. If the script fails, print the Konsole command for Andrew and treat those figures as pending, exactly as the skill describes.

## Folder layout

`<out>` is the output folder name from the arguments, created inside the current folder.

```
./                               the originals (never changed)
./<out>/                         finished chapters and decks, same filenames as the originals
./<out>/_review/                 <original base name>_Review.md for each pair
./<out>/_work/progress.md        the state of the whole run (see below)
./<out>/_work/<pair name>/       working copies, plan.md, safety.md, deck_plan.md,
                                 handoff.md, figs.json, figures/, download script
```

If the sources sit in subfolders, mirror the same relative path inside `./<out>/`.

`progress.md` is what makes the run resumable. Keep one row per pair: source chapter, source deck, the SHA-256 of each original taken at preflight, and the stage reached (not started, Phase 1 done, Phase 2 done). Update it every time a pair finishes a stage. All state lives in files, so if the conversation gets long Andrew can clear it and run this command again, and you pick up from `progress.md` without redoing finished work.

## Step 1: Preflight

1. **Skills.** Confirm `medsurg-essentials-rebuild` is available. If it is not, stop and say so; do not attempt the work from memory. Then check the skills it calls on: `pptx`, `docx`, `pdf` or `pdf-reading`, `medsurg-figure-finder`, `patho-chapter-deck` and `medsurg-deck-refresh`. If one of those is missing, name it and say which steps depend on it (for example the data-block extraction code, `slide_text.py`, `inventory.py`, `validate.py` and the deck post-process). Then ask Andrew whether to stop or go on with equivalent helpers you write yourself. In an unattended run, go on, and record in each review which helpers were written fresh.
2. **Model.** Follow the skill's model rule: Phase 1 runs on Fable 5.2 at High effort. If you can tell the session is on another model and there is Phase 1 work to do, stop and ask Andrew to switch with `/model`.
3. **Find the sources.** List the `.html`, `.docx`, `.pdf` and `.pptx` files in the current folder. Ignore the output folder, hidden folders, and Office lock files (`~$...`). Leave every other file alone.
4. **Pair them.** Match each chapter with its deck, by chapter number first and by title second. A chapter with no deck or a deck with no chapter is handled as the skill describes for a single file. When only a chapter exists, the deck built from it takes the chapter's base name with `.pptx`.
5. **Show the plan.** Print a table: source chapter, source deck, and the output path of each rebuilt file. If any pairing is a guess, ask before starting. In an unattended run, skip the uncertain pairs and list them in the final summary.
6. **Resume.** If `progress.md` already exists, skip what it records as finished and say what you are skipping. Do not overwrite a finished file in `./<out>/` unless Andrew asks for that pair to be redone.

## Step 2: Phase 1 for every pair

Work through the pairs one at a time, in chapter order. Finish the skill's sections 2 to 10 for one pair before starting the next; do not interleave chapters, because each one needs a full read and its own safety list.

- The competency documents and test plans in the skill's section 2 are the same for every chapter, so read them once per run, save what you need in `./<out>/_work/yardsticks.md`, and reuse it. The clinical guidelines are specific to each chapter and are checked for each one.
- At the skill's checkpoint (section 7), print the checkpoint in the terminal and wait for Andrew's answer, unless the run is unattended.
- When a pair passes Phase 1 QA, write the finished chapter to `./<out>/<original chapter filename>`, the review so far to `./<out>/_review/`, and `deck_plan.md` and `handoff.md` to the pair's working folder. Update `progress.md`.

When every pair has finished Phase 1, stop, as the skill's section 11 requires. One stop covers the whole folder, so Andrew switches models once. Print the path of each finished chapter, deck plan and review, then this message:

> **Phase 1 is finished for this folder.** Please switch to **Opus 5.5** at **High** effort with `/model`, then reply **continue** (or run this command again) and I'll build the decks. If you want changes to a chapter or to the slide wording, tell me before you switch.

Never start Phase 2 in the same turn, including in an unattended run.

## Step 3: Phase 2 for every pair

When Andrew replies or runs the command again, read `progress.md`. For each pair at "Phase 1 done", read its `handoff.md`, `deck_plan.md` and `safety.md` in full, then build and check the deck as the skill's sections 12 and 13 describe. Write the deck to `./<out>/<original deck filename>` and update `progress.md`.

## Step 4: Finish

1. Complete each review as the skill's section 14 lists and save it in `./<out>/_review/`.
2. Check the output folder: every original has a rebuilt file with the same filename (or the same base name where the format changed), and nothing else sits at the top level of `./<out>/` besides `_review/` and `_work/`.
3. Recompute the SHA-256 of every original and compare it with the value in `progress.md`. If any original changed, say so prominently.
4. Print the final summary: a table of original → rebuilt file, then for each pair the skill's bottom line (length before and after, figures kept, cut and requested, the must-know count, the most important cuts and corrections). List anything that needs Andrew's decision, anything under "Needs Fable review", any pending figures with their Konsole command, and any pair that was skipped or could not be brought up to standard.

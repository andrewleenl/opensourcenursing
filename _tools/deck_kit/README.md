# The lecture presentations of *Medical-Surgical Nursing: A Canadian Open Text*

One small file per chapter holds the words (`chapters/chNN.js`); the kit sets them. Change words there and the look in `kit.js`,
then build again. A change made in a finished `.pptx` is lost the next time that chapter is built.

## Rules for the words
- The chapter is the authority: same order, nothing the chapter lacks, numbers and conditions exact. Never change the chapter to fit a slide.
- Keep every condition ("if needed", "or is fasting"), every escalation step and who does what (RPN, RN, prescriber).
- Words in quotation marks are the chapter's words. Show a cut with "…".
- A source line names only what that source supports ("On teach-back: …"). Tables say "From Table N.N of the chapter."
- Exam questions, takeaways, figures, credits and references are read from the chapter itself (`d.q(12, …)`, `d.takeaways(…)`, `f3`, `d.closing([…])`).
- About 40 slides for two hours (see Length below); RN content is marked "Going deeper · RN required, PN optional"; the case returns through the class; speaker notes on every slide.
- Pictures are never cropped or recoloured; each carries its caption, credit and alt text. Nothing is drawn.

## Build (PowerShell, from the site folder)
Once: `npm install --prefix $env:TEMP\deck pptxgenjs@4.0.1` and `python -m pip install python-pptx`

    $env:NODE_PATH = "$env:TEMP\deck\node_modules"
    node _tools\deck_kit\build.js 3 --out $env:TEMP\deck
    powershell -ExecutionPolicy Bypass -File _tools\deck_kit\check_deck.ps1 -In <the .pptx> -Out <a folder for pictures>
    python _tools\deck_kit\check_words.py <the .pptx> <the chapter .html>
    python _tools\deck_kit\finish.py $env:TEMP\deck 3

- `build.js` warns when text does not fit, a picture is small or a slide is half empty.
- `check_deck.ps1` opens the file in PowerPoint, measures the real text and saves a picture of every slide. Look at them all.
- `check_words.py` lists numbers and quotations that are not in the chapter, and takeaways that are not word for word.
- `finish.py` runs the accessibility pass, puts the deck in `Medical-Surgical_Nursing/` and updates the homepage's slide count and size.

## Length

Andrew does not want the presentations crowded or long (December 22, 2026). Word limit: about 40 words on a slide, more with a table; about 40 slides in a deck. `build.js` warns when a slide or a deck goes over. Put the detail in the speaker notes. `big: true` is for a reference table (at most seven in a deck), `long: true` for a question.

## Survival Math

The 17 presentations of *Survival Math* (Chapters 1 to 15, Appendices A and B) use the same kit with `math.js`. `math_chapters/sm01.js` to `smB.js`
say which examples, questions and figures go on slides, and hold the titles and the notes. The numbers, keys, answers, common mistakes, survival cards
and figures are read from the finished chapter pages by `math_prep.py`, so a corrected chapter only needs a new build. About 20 to 35 slides each.

    python _tools\deck_kit\math_prep.py $env:TEMP\deck\math 6
    $env:NODE_PATH = "$env:TEMP\deck\node_modules"
    node _tools\deck_kit\math_build.js $env:TEMP\deck\math 6 --out $env:TEMP\deck
    powershell -ExecutionPolicy Bypass -File _tools\deck_kit\check_deck.ps1 -In <the .pptx> -Out <a folder for pictures>
    python _tools\deck_kit\check_overlap.py <the .pptx>
    python _tools\deck_kit\check_words.py <the .pptx> <the chapter .html>
    python _tools\deck_kit\math_finish.py $env:TEMP\deck 6

- `math_finish.py` puts the deck in `Survival_Math/` and its slide count and size in `Survival_Math/_source/decks.json`, which the book's build reads. Then rebuild the book's pages (`Survival_Math/README.txt`).
- An example with `two: true` gets two slides: the order and the label, then the work.
- `say: { Check: ["…"] }` gives a step shorter words. Take them from the book, and check the numbers in the example first.
- `check_overlap.py` finds shapes that partly cover each other. PowerPoint's own check does not.

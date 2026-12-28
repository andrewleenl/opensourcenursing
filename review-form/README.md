The reviewer form at /review.

- `../review.html`: the page. `review.js`: the form, the PDF it makes and the sending.
- `../_faculty_gate/review.js`: receives the form at /api/review and emails it (the REVIEW_MAIL binding in wrangler.jsonc).
- `pdf-lib.min.js` 1.17.1 and `fontkit.min.js` (@pdf-lib/fontkit 1.1.1): MIT licence. They make the PDF in the reviewer's browser.
- `liberation-sans-*.ttf`: Liberation Sans, SIL Open Font License 1.1, cut down to Latin, Greek and math signs.

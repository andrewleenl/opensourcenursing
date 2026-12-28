// Reads a finished chapter, so that figures, credits, exam questions, takeaways and references come from the book word for word.
"use strict";
const fs = require("fs"), path = require("path");
const DEC = { amp: "&", lt: "<", gt: ">", quot: '"', nbsp: " ", "#39": "'", apos: "'", ndash: "–", mdash: "—", deg: "°", times: "×", micro: "µ", hellip: "…", rsquo: "’", lsquo: "‘", ldquo: "“", rdquo: "”", reg: "®", divide: "÷", szlig: "ß" };
// letters with accents: &eacute; -> é, &Egrave; -> È and so on
const ACC = { acute: "\u0301", grave: "\u0300", uml: "\u0308", circ: "\u0302", tilde: "\u0303", cedil: "\u0327" };
const SUB = { 0: "₀", 1: "₁", 2: "₂", 3: "₃", 4: "₄", 5: "₅", 6: "₆", 7: "₇", 8: "₈", 9: "₉", "+": "₊", "-": "₋" }, SUP = { 0: "⁰", 1: "¹", 2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸", 9: "⁹", "+": "⁺", "-": "⁻", "−": "⁻", "–": "⁻" };
const text = h => String(h).replace(/<sub>([^<]*)<\/sub>/g, (_, x) => [...x].every(c => SUB[c]) ? [...x].map(c => SUB[c]).join("") : x).replace(/<sup>([^<]*)<\/sup>/g, (_, x) => [...x].every(c => SUP[c]) ? [...x].map(c => SUP[c]).join("") : x)
  .replace(/<(strong|b)>/g, "**").replace(/<\/(strong|b)>/g, "**").replace(/<[^>]+>/g, "").replace(/&(#?\w+);/g, (m, k) => { const l = k.match(/^([A-Za-z])(acute|grave|uml|circ|tilde|cedil)$/); return k in DEC ? DEC[k] : l ? (l[1] + ACC[l[2]]).normalize("NFC") : k[0] === "#" ? String.fromCodePoint(k[1] === "x" ? parseInt(k.slice(2), 16) : +k.slice(1)) : m; }).replace(/\*\*\*\*/g, "").replace(/\s+/g, " ").trim();
const curly = s => s.replace(/(^|[\s([])"/g, "$1“").replace(/"/g, "”");
// PowerPoint files need a JPEG or PNG, so a WebP picture is turned into a JPEG in the temporary folder (Python with Pillow)
function usable(file) {
  if (!/\.webp$/i.test(file) || !fs.existsSync(file)) return file;
  const dir = path.join(require("os").tmpdir(), "deck_webp"), out = path.join(dir, path.basename(file, ".webp") + ".jpg");
  if (!fs.existsSync(out)) { fs.mkdirSync(dir, { recursive: true }); require("child_process").execFileSync("python", ["-c", "import sys; from PIL import Image; Image.open(sys.argv[1]).convert('RGB').save(sys.argv[2], quality=92)", file, out]); }
  return out;
}
function load(file, imgRoot) {
  const d = JSON.parse(fs.readFileSync(file, "utf8").match(/<script id="data" type="application\/json">([\s\S]*?)<\/script>/)[1]), page = Object.fromEntries(d.pages.map(p => [p.id, p])), figs = {};
  for (const m of JSON.stringify(d).replace(/\\"/g, '"').matchAll(/<figure[\s\S]*?<\/figure>/g)) {
    const src = m[0].match(/src="([^"]+)"/)[1], cap = m[0].match(/<figcaption>([\s\S]*?)<\/figcaption>/)[1], n = (cap.match(/Figure\s+(\d+\.\d+)/) || [])[1]; if (!n) continue;
    const cr = curly(text((cap.match(/<span class="credit">([\s\S]*?)<\/span>\s*$/) || cap.match(/<span class="credit">([\s\S]*)<\/span>/))[1])).replace(/ ([,.])/g, "$1"), words = text(cap.replace(/<span class="credit">[\s\S]*$/, "").replace(/<strong>Figure[\s\S]*?<\/strong>/, ""));
    figs["f" + n.split(".")[1]] = { n, file: usable(path.join(imgRoot, src.replace(/^.*assets\/img\//, ""))), cap: words.match(/^.*?[^A-Z .]\.(?= |$)/) ? words.match(/^.*?[^A-Z .]\.(?= |$)/)[0] : words, longcap: words, alt: text(m[0].match(/alt="([^"]*)"/)[1]).replace(/\*\*/g, ""), credit: cr, full: cr.replace(/^(Image|Photo|Figure|Video): ?/, "") };
  }
  const ol = (page.summary.html.match(/<ol class="takeaways">([\s\S]*?)<\/ol>/) || [])[1] || "", takeaways = [...ol.matchAll(/<li>([\s\S]*?)<\/li>/g)].map(m => curly(text(m[1])));
  const refs = [...page.references.html.matchAll(/<p[^>]*>([\s\S]*?)<\/p>/g)].map(m => text(m[1]).replace(/\*\*/g, "").replace(/\s*(\((Recommendation )?[Ss]ummary: ?(?=https?:))?(Retrieved [A-Z][a-z]+ \d+, \d{4}, from )?https?:\/\/\S+/g, "").trim().replace(/\s*Archived [A-Z][a-z]+ \d+, \d{4}, at$/, "").replace(/\(([^()]*),$/, "($1)."));
  const q = id => { const x = d.questions.find(q => q.id === id || q.n === id); if (!x) throw new Error("No question " + id); return { n: x.n, tag: x.tag, multi: x.multi, stem: curly(text(x.stem)), opts: x.opts.map(o => curly(text(o))), right: x.ans.map(a => a.toUpperCase()).join("") }; };
  return { d, page, figs, takeaways, refs, q };
}
module.exports = { load, text };

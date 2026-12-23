// node build.js 1 [2 3 ...] [--out folder]   Builds the presentation of each chapter. See README.md.
const fs = require("fs"), path = require("path"), { Deck, THEME, ROOT } = require("./kit.js");
const { load } = require("./chapter.js");
const SITE = path.join(ROOT, "Medical-Surgical_Nursing"), P = JSON.parse(fs.readFileSync(path.join(__dirname, "photos.json"), "utf8"));
const a = process.argv.slice(2), i = a.indexOf("--out"), out = i < 0 ? SITE : a[i + 1], nums = (i < 0 ? a : a.slice(0, i)).map(Number);
(async () => { for (const n of nums) {
  const nn = String(n).padStart(2, "0"), c = require("./chapters/ch" + nn + ".js"), figs = {};
  for (const k in P) figs[k] = Object.assign({ file: path.join(__dirname, "photos", k + ".jpg") }, P[k]);
  const book = load(path.join(SITE, fs.readdirSync(SITE).find(f => f.startsWith(`Ch${nn}_`) && f.endsWith(".html"))), path.join(ROOT, "assets", "img"));
  for (const k in book.figs) figs[k] = Object.assign({}, book.figs[k], (c.caps || {})[k] ? { cap: c.caps[k] } : {});
  const d = new Deck({ ch: n, title: c.title || book.d.meta.title, figs, book }); c.build(d);
  const file = path.join(out, c.file); await d.save(file);
} })().catch(e => { console.error(e); process.exit(1); });

// The shared look of the lecture presentations of Medical-Surgical Nursing: A Canadian Open Text, and of Survival Math (math.js adds to it).
// A chapter file (chapters/chNN.js) gives the words; this file sets them. Change the look here, never in a finished .pptx.
// Text sizes itself: each slide uses the largest size at which everything fits, measured with Calibri's own letter widths.
"use strict";
const fs = require("fs"), path = require("path"), pptxgen = require("pptxgenjs"), JSZip = require("jszip");
const W = JSON.parse(fs.readFileSync(path.join(__dirname, "calibri_widths.json"), "utf8"));
const ROOT = path.join(__dirname, "..", "..");
const PW = 13.333, PH = 7.5, MX = .6, TOP = 1.62, BOTTOM = 6.82, GAP = .24, LINE = 1.2207;
const THEME = { name: "Open Source Nursing", headFontFace: "Calibri", bodyFontFace: "Calibri", colors: {
  dk1: "1F2933", lt1: "FFFFFF", dk2: "1E3A5F", lt2: "EEF3F9", accent1: "1E3A5F", accent2: "B3261E", accent3: "2B547E",
  accent4: "A34A06", accent5: "2A663B", accent6: "5A4B81", hlink: "A1221B", folHlink: "5A4B81" } };
// The boxes carry the names they have in the book.
const BOX = { safety: ["Clinical safety", "accent4"], canada: ["Canadian context", "accent2"], scope: ["Scope in practice", "accent1"],
  judgment: ["Clinical judgment", "accent3"], teach: ["Patient education", "accent5"], deeper: ["Going deeper · RN", "accent6"],
  life: ["Lifespan considerations", "accent4"], meds: ["Medications", "accent3"], key: ["Remember", "accent1"], ask: ["Discuss", "accent5"], story: ["Practice story", "accent3"] };

/* ---------- measuring ---------- */
const plain = s => String(s).replace(/\*\*/g, "");
const UNITS = "°C|mmHg|cmH2O|cm H₂O|L/min|mL/min|mL/h|mL/kg|mL/L|mL|L|mmol/L|µmol/L|g/L|g/dL|mg/kg|mg|mcg|µg|g|kg|units|breaths/min|beats/min|mm|cm|kPa|mEq|IU/L|U/L|pmol/L|nmol/L|ng/L|%|h|hours|minutes|days|weeks|litres";
const glue = s => String(s).replace(new RegExp(`(\\d) (?=(?:${UNITS})(?![A-Za-z]))`, "g"), "$1\u00a0");   // a number stays on the same line as its unit
function runs(s) { return glue(s).split("**").map((t, i) => ({ t, b: i % 2 === 1 })).filter(r => r.t); }
function wide(ch, b) { if (ch === "\u00a0") ch = " "; const w = (b ? W.b : W.r)[ch]; return w === undefined ? .6 : w; }
function lines(s, size, width, bold) {              // how many lines this text takes in a width given in inches
  const max = width * 72 / size * .965; let n = 1, x = 0, word = 0;
  const put = () => { if (x > 0 && x + word > max) { n++; x = 0; } x += word; word = 0; };
  for (const r of runs(s)) for (const ch of r.t) {
    if (ch === "\n") { put(); n++; x = 0; continue; }
    word += wide(ch, bold || r.b); if (ch === " " || ch === "-" || ch === "–" || ch === "/") put();
  }
  put(); return n;
}
const high = (n, size) => n * size * LINE / 72;

/* ---------- pictures ---------- */
function dims(file) {
  const b = fs.readFileSync(file);
  if (b[0] === 0x89) return [b.readUInt32BE(16), b.readUInt32BE(20)];
  let i = 2; while (i < b.length) { const m = b[i + 1], l = b.readUInt16BE(i + 2); if (m >= 0xC0 && m <= 0xCF && ![0xC4, 0xC8, 0xCC].includes(m)) return [b.readUInt16BE(i + 7), b.readUInt16BE(i + 5)]; i += 2 + l; }
  throw new Error("No size: " + file);
}

/* ---------- blocks: each has a height for a text size and a width, and a way to be drawn ---------- */
const PAD = .16;                                    // text margins below are lists in the order pptxgenjs really uses: left, right, bottom, top
function textRuns(s, o, dark) {                     // "**Label:** words" -> runs
  const r = runs(s); return r.map((x, i) => ({ text: x.t, options: Object.assign({}, i === 0 ? o.first : {}, { bold: x.b || !!o.bold, color: x.b && !o.color ? (dark ? "FFFFFF" : "tx2") : o.color, fontSize: o.size, breakLine: i === r.length - 1 ? !!o.brk : false }, o.para) }));
}
function list(items, size, w, dot) { return items.map(t => { const d = dot && !/^\s*§/.test(t); return { t: t.replace(/^\s*§/, ""), n: lines(t.replace(/^\s*§/, ""), size, w - (d ? .22 : 0)), d }; }); }
const listHigh = (L, size, after) => L.reduce((a, l) => a + high(l.n, size) + after / 72, 0) - after / 72;

const blocks = {
  // {cards:[{h:"Heading", b:["line","line"], c:"accent2"}], cols:3, dot:true}
  cards: {
    geo(b, S, w) {
      const cols = b.cols || b.cards.length, cw = (w - GAP * (cols - 1)) / cols, rows = []; const aft = S * .38;
      for (let i = 0; i < b.cards.length; i += cols) rows.push(b.cards.slice(i, i + cols).map(c => {
        const L = list([].concat(c.b || []), S, cw - 2 * PAD, b.dot), hh = c.h ? high(lines(c.h, S + 2, cw - 2 * PAD, true), S + 2) + .13 : 0;
        return { c, L, hh, h: hh + (L.length ? listHigh(L, S, aft) + 2 * PAD : 0) }; }));
      const hs = rows.map(r => Math.max(...r.map(c => c.h))); return { cols, cw, rows, hs, aft };
    },
    h(b, S, w) { const g = this.geo(b, S, w); return g.hs.reduce((a, x) => a + x, 0) + GAP * (g.rows.length - 1); },
    draw(k, b, S, x, y, w, extra) {
      const g = this.geo(b, S, w), more = Math.min(extra || 0, .5 * g.rows.length) / g.rows.length; let yy = y;
      g.rows.forEach((r, ri) => { const H = g.hs[ri] + more; r.forEach((c, ci) => {
        const xx = x + ci * (g.cw + GAP), col = c.c.c || b.c || "accent1", head = Math.max(...r.map(z => z.hh));
        k.shape("rect", { x: xx, y: yy, w: g.cw, h: H, fill: { color: k.dark ? "accent3" : "bg2" } }, "Card");
        if (c.c.h) k.text(textRuns(c.c.h, { size: S + 2, bold: true, color: "FFFFFF" }), { x: xx, y: yy, w: g.cw, h: head, fill: { color: k.dark && col === "accent1" ? "accent2" : col }, valign: "middle", margin: [PAD * 72, PAD * 72, 0, 0] }, "Card heading");
        if (c.L.length) k.text(k.paras(c.L, S, g.aft), { x: xx, y: yy + head, w: g.cw, h: H - head, valign: c.c.h ? "top" : "middle", margin: PAD * 72 }, "Card text");
      }); yy += H + GAP; });
    } },
  // {table:[[head],[row]...], w:[1,2,3], c:"accent1", hot:[row numbers]}
  table: {
    geo(b, S, w) { const s = Math.max(12, S - (b.less === undefined ? 1 : b.less)), t = b.w.reduce((a, x) => a + x, 0), cw = b.w.map(x => x / t * w);
      const hs = b.table.map((r, ri) => Math.max(...r.map((c, i) => high(lines(c, s, cw[i] - .24, ri === 0 || i === 0 && !b.plain), s))) + .15); return { s, cw, hs }; },
    h(b, S, w) { return this.geo(b, S, w).hs.reduce((a, x) => a + x, 0); },
    draw(k, b, S, x, y, w, extra) {
      const g = this.geo(b, S, w), more = Math.min((extra || 0) / b.table.length, .16);
      const rows = b.table.map((r, ri) => r.map((c, i) => ({ text: textRuns(c, { size: g.s, bold: ri === 0 || i === 0 && !b.plain, color: ri === 0 ? "FFFFFF" : (b.hot || []).includes(ri) && i === 0 ? "accent2" : (i === 0 && !b.plain ? (k.dark ? "FFFFFF" : "tx2") : (k.dark ? "FFFFFF" : "tx1")) }),
        options: { fill: { color: ri === 0 ? (b.c || (k.dark ? "accent2" : "accent1")) : k.dark ? "accent3" : ri % 2 ? "bg2" : "bg1" }, valign: "middle", margin: [.05, .12, .05, .12] } })));
      k.s.addTable(rows, { x, y, w, colW: g.cw, rowH: g.hs.map(h => h + more), border: { type: "solid", pt: .75, color: k.dark ? "1E3A5F" : "D5DCE4" }, objectName: "Table" });
    } },
  // {box:"safety", b:"text" or [lines], h:"own label"}
  box: {
    geo(b, S, w) { const L = list([].concat(b.b), S, w - 2 * PAD, b.dot), lab = b.h === "" ? 0 : high(1, S - 3) + .05; return { L, lab, h: lab + listHigh(L, S, S * .35) + 2 * PAD }; },
    h(b, S, w) { return this.geo(b, S, w).h; },
    draw(k, b, S, x, y, w, extra) { const g = this.geo(b, S, w), B = BOX[b.box], fill = k.dark && B[1] === "accent1" ? "accent3" : B[1], H = g.h + Math.min(extra || 0, .12); const P = [];
      if (g.lab) P.push({ text: b.h || B[0], options: { bold: true, fontSize: S - 3, color: "FFFFFF", breakLine: true, paraSpaceAfter: 3 } });
      k.text(P.concat(k.paras(g.L, S, S * .35, "FFFFFF")), { x, y, w, h: H, fill: { color: fill }, valign: "middle", margin: PAD * 72, shape: "roundRect", rectRadius: .08 }, B[0]); } },
  // {p:"text"} or {p:[...]} , {ul:[...]}
  p: { h(b, S, w) { return listHigh(list([].concat(b.p), S, w), S, S * .5); }, draw(k, b, S, x, y, w) { k.text(k.paras(list([].concat(b.p), S, w), S, S * .5), { x, y, w, h: this.h(b, S, w) + .02, valign: "top", margin: 0 }, "Text"); } },
  ul: { h(b, S, w) { return listHigh(list(b.ul, S, w, true), S, S * .5); }, draw(k, b, S, x, y, w) { k.text(k.paras(list(b.ul, S, w, true), S, S * .5), { x, y, w, h: this.h(b, S, w) + .02, valign: "top", margin: 0 }, "Text"); } },
  // {steps:["**First:** ...", ...]}: numbered rows
  steps: {
    geo(b, S, w) { const cols = b.cols || 1, cw = (w - GAP * (cols - 1)) / cols, n = .5, hs = b.steps.map(t => Math.max(n + .06, high(lines(t, S, cw - n - .22 - PAD), S) + .16)); const per = Math.ceil(b.steps.length / cols); const H = []; for (let i = 0; i < per; i++) H.push(Math.max(...hs.filter((_, j) => j % per === i))); return { cw, n, per, H }; },
    h(b, S, w) { const g = this.geo(b, S, w); return g.H.reduce((a, x) => a + x, 0) + .12 * (g.per - 1); },
    draw(k, b, S, x, y, w, extra) { const g = this.geo(b, S, w), more = Math.min((extra || 0) / g.per, .18); b.steps.forEach((t, j) => { const c = Math.floor(j / g.per), r = j % g.per, xx = x + c * (g.cw + GAP), yy = y + g.H.slice(0, r).reduce((a, h) => a + h + more + .12, 0), H = g.H[r] + more;
      k.text(k.paras(list([t], S, 9), S, 0), { x: xx, y: yy, w: g.cw, h: H, fill: { color: k.dark ? "accent3" : "bg2" }, valign: "middle", margin: [(g.n + .22) * 72, PAD * 72, 0, 0] }, "Step " + (j + 1));
      k.text([{ text: String(b.from ? b.from[j] : j + 1), options: { bold: true, fontSize: 17, color: "FFFFFF" } }], { x: xx + .09, y: yy + (H - .42) / 2, w: .42, h: .42, fill: { color: b.c || "accent2" }, shape: "ellipse", align: "center", valign: "middle", margin: 0 }, "Step number"); }); } },
  // {stat:"1 in 17", b:"what it means"}
  stat: { h(b, S, w) { return high(1, 60) + high(lines(b.b, S + 1, w - 2 * PAD), S + 1) + 2 * PAD; },
    draw(k, b, S, x, y, w) { k.text([{ text: b.stat, options: { bold: true, fontSize: 60, color: "accent2", breakLine: true } }].concat(textRuns(b.b, { size: S + 1, color: "tx1" })), { x, y, w, h: this.h(b, S, w), fill: { color: "bg2" }, valign: "middle", margin: PAD * 72 }, "Key number"); } },
  // {vit:[["RR","28","was 20","bad"],...]}: vital-sign tiles
  vit: { size(b, w) { const n = b.vit.length, cw = (w - .14 * (n - 1)) / n; return { cw, big: Math.min(34, ...b.vit.map(v => (cw - .16) * 72 / [...v[1]].reduce((a, c) => a + wide(c, true), 0))) }; },
    h(b) { return b.vit.some(v => v[2]) ? 1.42 : 1.12; },
    draw(k, b, S, x, y, w) { const g = this.size(b, w), H = this.h(b); b.vit.forEach((v, i) => { const bad = v[3] === "bad";
      const P = [{ text: v[0], options: { fontSize: 14, bold: true, color: bad || k.dark ? "FFFFFF" : "tx2", breakLine: true } }, { text: v[1], options: { fontSize: Math.floor(g.big), bold: true, color: bad || k.dark ? "FFFFFF" : "tx2", breakLine: !!v[2] } }];
      if (v[2]) P.push({ text: v[2], options: { fontSize: 14, color: bad || k.dark ? "FFFFFF" : "tx1" } });
      k.text(P, { x: x + i * (g.cw + .14), y, w: g.cw, h: H, fill: { color: bad ? "accent2" : k.dark ? "accent3" : "bg2" }, align: "center", valign: "middle", margin: 3 }, "Vital sign " + v[0]); }); } },
  // {opts:["...",...]} answer choices; {opts, right:"B"} marks the right one
  opts: { geo(b, S, w) { return b.opts.map(t => Math.max(.62, high(lines(t, S, w - .95), S) + .2)); }, h(b, S, w) { return this.geo(b, S, w).reduce((a, x) => a + x, 0) + .13 * (b.opts.length - 1); },
    draw(k, b, S, x, y, w, extra) { const g = this.geo(b, S, w), more = Math.min((extra || 0) / g.length, .2); let yy = y; b.opts.forEach((t, i) => { const L = b.letters ? b.letters[i] : "ABCDEF"[i], ok = b.right && b.right.includes(L), H = g[i] + more;
      k.text(textRuns(t, { size: S, color: ok ? "FFFFFF" : "tx1", bold: ok }), { x, y: yy, w, h: H, fill: { color: ok ? "accent5" : "bg2" }, valign: "middle", margin: [.72 * 72, 10, 0, 0] }, "Choice " + L);
      k.text([{ text: L, options: { bold: true, fontSize: 18, color: "FFFFFF" } }], { x: x + .12, y: yy + (H - .44) / 2, w: .44, h: .44, fill: { color: ok ? "accent1" : "accent3" }, shape: "ellipse", align: "center", valign: "middle", margin: 0 }, "Letter " + L); yy += H + .13; }); } },
  // {quote:"...", by:"..."}
  quote: { h(b, S, w) { return listHigh(list([].concat(b.quote), S + 2, w - .9), S + 2, S * .5) + (b.by ? high(1, S - 2) + .1 : 0) + .62; },
    draw(k, b, S, x, y, w) { const L = list([].concat(b.quote), S + 2, w - .8), P = k.paras(L, S + 2, S * .5).map(r => (r.options.italic = true, r)); if (b.by) { P[P.length - 1].options.breakLine = true; P.push({ text: b.by, options: { fontSize: S - 2, bold: true, color: k.dark ? "FFFFFF" : "tx2" } }); } k.text(P, { x, y, w, h: this.h(b, S, w), fill: { color: k.dark ? "accent3" : "bg2" }, valign: "middle", margin: .3 * 72 }, "Quotation"); } },
  // {fig:"key"}: takes the space that is left; whole picture, caption and credit under it
  fig: { h() { return 0; }, cap(k, b, w) { const f = k.figs[b.fig]; if (!f) throw new Error("No picture: " + b.fig); const c = (f.n ? `**Figure ${f.n}** ` : "") + f.cap; return { f, c, hc: high(lines(c, 13, w * .97), 13) + high(lines(f.credit, 10, w), 10) + .04 }; },
    least(k, b, w) { const [pw, ph] = dims(k.figs[b.fig].file); return Math.min(2.6, w * ph / pw); },   // a wide strip needs less height than 2.6 in
    draw(k, b, S, x, y, w, extra, room) { let q = this.cap(k, b, w); const [pw, ph] = dims(q.f.file); let H = room - q.hc - .1, s = Math.min(w / pw, H / ph);
      if (pw * s < w * .98 && pw * s >= w * .7) { q = this.cap(k, b, pw * s); H = room - q.hc - .1; s = Math.min(w / pw, H / ph); q = this.cap(k, b, Math.max(pw * s, w * .7)); }
      const iw = pw * s, ih = ph * s, x0 = x + (b.left ? 0 : (w - iw) / 2), y0 = y + (b.mid === false ? 0 : Math.max(0, (H - ih) / 2) * (b.mid || .35));
      k.s.addImage({ path: q.f.file, x: x0, y: y0, w: iw, h: ih, altText: q.f.alt, objectName: "Picture" }); k.used.add(b.fig); if (Math.min(iw, ih) < 1.6) k.warn(`picture ${b.fig} is small: ${iw.toFixed(1)} x ${ih.toFixed(1)} in`);
      k.text(textRuns(q.c, { size: 13, color: k.dark ? "FFFFFF" : "tx1", brk: true }).concat([{ text: q.f.credit, options: { fontSize: 10, color: k.dark ? "FFFFFF" : "536070" } }]), { x: iw < w * .7 ? x : x0, y: y0 + ih + .08, w: iw < w * .7 ? w : Math.min(w, Math.max(iw, w * .7)), h: q.hc + .04, valign: "top", margin: 0 }, "Caption"); return y0 - y + ih + q.hc + .2; } },
};
const kind = b => { const k = Object.keys(blocks).find(n => b[n] !== undefined); if (!k) throw new Error("Unknown block " + JSON.stringify(b).slice(0, 80)); return k; };

/* ---------- how many words: about 40 on a slide, up to 80 with a table; a reference table (big: true) may be longer, at most seven in a deck ---------- */
const LIMIT = { text: 50, table: 80, big: 130, bigs: 7 };
const count = s => plain(s).split(/\s+/).filter(w => /[A-Za-z0-9]/.test(w)).length;
function words(B) { let text = 0, table = 0; const add = v => [].concat(v || []).forEach(t => { text += count(t); });
  for (const b of B) { if (b.cards) b.cards.forEach(c => { add(c.h); add(c.b); }); else if (b.table) b.table.forEach(r => r.forEach(c => { table += count(c); })); else if (b.vit) table += b.vit.length * 2; else for (const k of ["b", "p", "ul", "steps", "stat", "quote", "by", "h"]) add(b[k]); }
  return { text, table, all: text + table }; }

/* ---------- the deck ---------- */
class Deck {
  constructor(o) {
    Object.assign(this, { bookName: "Medical-Surgical Nursing: A Canadian Open Text", label: `Chapter ${o.ch}`, aim: 42 }, o); this.warnings = []; this.used = new Set(); this.n = 0;
    const p = this.p = new pptxgen(); p.layout = "LAYOUT_WIDE"; p.theme = { headFontFace: "Calibri", bodyFontFace: "Calibri" };
    p.title = `${this.label}: ${o.title}`; p.subject = this.bookName; p.author = "Andrew Lee, BEd, BN, MN, RN, CCN(C)"; p.company = "Open Source Nursing";
    const foot = c => [{ text: { text: this.bookName, options: { x: MX, y: 7.03, w: 6, h: .28, fontSize: 11, color: c, valign: "middle", margin: 0, isTextBox: true } } }, { text: { text: `${this.label} · ${o.title}`.replace(/&/g, "&amp;"), options: { x: 6.4, y: 7.03, w: 5.75, h: .28, fontSize: 11, color: c, align: "right", valign: "middle", margin: 0, isTextBox: true } } }];
    const T = (c, y, h, size) => ({ placeholder: { options: { name: "title", type: "title", x: MX, y, w: PW - 2 * MX, h, fontSize: size, bold: true, color: c, align: "left", valign: "middle", margin: 0 }, text: "" } });
    const K = c => ({ placeholder: { options: { name: "kicker", type: "body", x: MX, y: .36, w: PW - 2 * MX, h: .3, fontSize: 14, bold: true, color: c, align: "left", valign: "middle", margin: 0 }, text: "" } });
    p.defineSlideMaster({ title: "Content", background: { color: "FFFFFF" }, objects: [...foot("536070"), K("accent2"), T("tx2", .68, .72, 32)], slideNumber: { x: 12.23, y: 7.03, w: .5, h: .28, fontSize: 11, color: "536070", align: "right", valign: "middle", margin: 0 } });
    p.defineSlideMaster({ title: "Case", background: { color: "1E3A5F" }, objects: [...foot("FFFFFF"), K("F2B8B2"), T("FFFFFF", .68, .72, 32)], slideNumber: { x: 12.23, y: 7.03, w: .5, h: .28, fontSize: 11, color: "FFFFFF", align: "right", valign: "middle", margin: 0 } });
    p.defineSlideMaster({ title: "Opening", background: { color: "1E3A5F" }, objects: [{ placeholder: { options: { name: "title", type: "title", x: MX, y: 1.5, w: 4.5, h: 3.4, fontSize: 40, bold: true, color: "FFFFFF", align: "left", valign: "top", margin: 0 }, text: "" } }] });
  }
  warn(t) { this.warnings.push(`slide ${this.n}: ${t}`); }
  begin(master, title, notes) { this.n++; this.said = (this.said || "") + " " + (notes || ""); this.dark = master !== "Content"; this.s = this.p.addSlide({ masterName: master, sectionTitle: this.section }); this.s.addText(title, { placeholder: "title" }); if (!notes) this.warn("no speaker notes"); this.s.addNotes(notes || ""); return this.s; }
  part(t) { this.section = t; this.p.addSection({ title: t }); }
  shape(k, o, name) { this.s.addShape(k, Object.assign({ objectName: name }, o)); }
  text(r, o, name) { this.s.addText(r, Object.assign({ isTextBox: !o.shape && !o.fill, objectName: name, fit: "none" }, o)); }
  paras(L, S, after, color) { const out = []; L.forEach((l, i) => { const para = { paraSpaceAfter: i < L.length - 1 ? after : 0 }; textRuns(l.t, { size: S, color: color || (this.dark ? "FFFFFF" : undefined), brk: i < L.length - 1, para, first: l.d ? { bullet: { indent: S > 24 ? Math.round(S * .7) : 15 } } : {} }, this.dark).forEach(r => { if (!r.options.color) r.options.color = "tx1"; out.push(r); }); }); return out; }
  column(B, x, y, w, room, S) {
    const need = B.map(b => blocks[kind(b)].h(b, S, w)), fig = B.some(b => b.fig), tot = need.reduce((a, h) => a + h, 0) + GAP * (B.length - 1), left = room - tot;
    if (left < -.02) this.warn(`text does not fit by ${(-left).toFixed(2)} in at ${S} pt`);
    const grow = fig ? 0 : Math.max(0, left), share = B.filter(b => ["cards", "table", "steps", "opts", "box"].includes(kind(b)) || blocks[kind(b)].used).length || 1; let yy = y;
    B.forEach((b, i) => { const k = kind(b), y0 = yy, before = this.grown || 0; const e = grow / share, took = blocks[k].draw(this, k === "fig" && i < B.length - 1 ? Object.assign({ mid: false }, b) : b, S, x, yy, w, e, k === "fig" ? left : 0);
      const used = blocks[k].used ? blocks[k].used(b, e) : k === "fig" ? (i < B.length - 1 ? Math.min(left, took) : left) : k === "cards" ? Math.min(e, .5 * Math.ceil(b.cards.length / (b.cols || b.cards.length))) : k === "table" ? Math.min(e, .16 * b.table.length) : k === "steps" ? Math.min(e, .18 * Math.ceil(b.steps.length / (b.cols || 1))) : k === "opts" ? Math.min(e, .2 * b.opts.length) : k === "box" ? Math.min(e, .12) : 0;
      yy = y0 + need[i] + used + GAP; });
    const empty = y + room - (yy - GAP); if (empty > 1.5 && !fig) this.warn(`${empty.toFixed(1)} in empty at the foot (${S} pt)`);
  }
  // o: {k:kicker, t:title, n:notes, body:[blocks]} or {left:[], right:[], split:.55}; dark:true for the case; max/min: text size limits
  slide(o) {
    this.begin(o.dark ? "Case" : "Content", o.t, o.n); this.s.addText(o.k || "", { placeholder: "kicker" });
    if (!o.long) { const c = words(o.body || [...o.left, ...o.right]), max = o.big ? LIMIT.big : c.table ? LIMIT.table : LIMIT.text; if (o.big && (this.bigs = (this.bigs || 0) + 1) > LIMIT.bigs) this.warn("one big table too many: " + o.t); (this.counts = this.counts || []).push(c.all); if (c.all > max || c.text > LIMIT.text) this.warn(`${c.all} words (${c.text} outside a table): ${o.t}`); }
    this.said += " " + (o.src || "") + " " + JSON.stringify(o.body || [o.left, o.right]);
    if (lines(o.t, 32, PW - 2 * MX, true) > 1) this.warn("title takes two lines: " + o.t);
    const w = PW - 2 * MX, room = BOTTOM - TOP - (o.src ? .3 : 0), cols = o.body ? [[o.body, MX, w]] : [[o.left, MX, (w - .36) * (o.split || .5)], [o.right, MX + .36 + (w - .36) * (o.split || .5), (w - .36) * (1 - (o.split || .5))]];
    let S = o.max || 24; const min = o.min || 15;
    const fits = S => cols.every(([B, , cw]) => { const t = B.reduce((a, b) => a + (kind(b) === "fig" ? blocks.fig.least(this, b, cw) + blocks.fig.cap(this, b, cw).hc : blocks[kind(b)].h(b, S, cw)), 0) + GAP * (B.length - 1); return t <= room; });
    while (S > min && !fits(S)) S -= .5;
    cols.forEach(([B, x, cw]) => this.column(B, x, TOP, cw, room, S)); this.sizes = this.sizes || []; this.sizes.push(S);
    if (o.src) this.text([{ text: o.src, options: { fontSize: 11, color: this.dark ? "FFFFFF" : "536070" } }], { x: MX, y: BOTTOM - .22, w, h: .24, margin: 0, valign: "middle" }, "Source");
    return this;
  }
  opening(o) {                                      // title slide: words on navy, the whole photo, and the topics of the session
    this.begin("Opening", this.title, o.n); const f = this.figs[o.fig], [pw, ph] = dims(f.file), x = 5.55, w = PW - x, h = w * ph / pw; if (h > 5.35) throw new Error(`Opening picture ${o.fig} is too tall for the title slide: choose a wide one`);
    this.text([{ text: this.label, options: { fontSize: 20, bold: true, color: "F2B8B2" } }], { x: MX, y: .95, w: 4.5, h: .4, margin: 0, valign: "middle" }, "Chapter number");
    this.s.addImage({ path: f.file, x, y: 0, w, h, altText: f.alt, objectName: "Picture" }); this.used.add(o.fig);
    this.shape("rect", { x, y: h, w, h: PH - h, fill: { color: "bg2" } }, "Panel");
    this.text([{ text: o.head || "In this session", options: { fontSize: 18, bold: true, color: "tx2", breakLine: true, paraSpaceAfter: 5 } }].concat(o.topics.map((t, i) => ({ text: t, options: { fontSize: lines(f.credit, 10, w - .7) > 1 ? 16 : 18, color: "tx1", bullet: { indent: 15 }, breakLine: i < o.topics.length - 1, paraSpaceAfter: 3 } }))), { x: x + .35, y: h + .2, w: w - .7, h: PH - h - .62, margin: 0, valign: "top" }, "Topics");
    this.text([{ text: f.credit, options: { fontSize: 10, color: "536070" } }], { x: x + .35, y: PH - .36 - .16 * (lines(f.credit, 10, w - .7) - 1), w: w - .7, h: .22 + .16 * (lines(f.credit, 10, w - .7) - 1), margin: 0, valign: "middle" }, "Photo credit");
    this.text([{ text: "Andrew Lee, BEd, BN, MN, RN, CCN(C)", options: { fontSize: 16, bold: true, color: "FFFFFF", breakLine: true, paraSpaceAfter: 4 } }, { text: this.bookName, options: { fontSize: 14, color: "FFFFFF", breakLine: true, paraSpaceAfter: 4 } }, { text: "opensourcenursing.ca", options: { fontSize: 14, color: "FFFFFF", hyperlink: { url: "https://opensourcenursing.ca" }, breakLine: true, paraSpaceAfter: 10 } }, { text: "Licensed CC BY-NC-SA 4.0. Pictures carry their own open licences.", options: { fontSize: 12, color: "FFFFFF" } }], { x: MX, y: 5.05, w: 4.5, h: 1.95, margin: 0, valign: "bottom" }, "Author and licence");
  }
  // One exam-style question on two slides: q = {k, stem, opts, right:"B", why:["**B is right:** ...", ...], n, na}
  question(q) {
    this.slide({ k: q.k || "Check your understanding", t: q.t || "What would you choose?", n: q.n, body: [{ p: q.stem }, { opts: q.opts }], max: 22, long: true });
    this.slide({ k: q.k || "Check your understanding", t: "Answer: " + [...q.right].join(", ").replace(/, (?=.$)/, " and "), n: q.na, body: [{ opts: [...q.right].map(l => q.opts["ABCDEF".indexOf(l)]), right: q.right, letters: q.right }, { table: [["Choice", "Why"]].concat(q.why), w: [1.1, 10] , plain: false, less: 0 }], max: 20, long: true });
  }
  // The same, with the words of a question of the chapter: q("q10" or its number, {k, t, why, n, na, order:"CABD"})
  q(id, o) { const x = this.book.q(id); x.stem = x.stem.replace(/^\*\*Stage[^*]*\*\*\s*/, ""); if (o.order) { const L = [...o.order]; x.right = [...x.right].map(l => "ABCDEF"[L.indexOf(l)]).sort().join(""); x.opts = L.map(l => x.opts["ABCDEF".indexOf(l)]); }
    const note = `This is question ${x.n} of the chapter${x.tag === "RN" ? " (RN level)" : ""}.`;
    return this.question(Object.assign({}, x, o, { n: (o.n ? o.n + "\n\n" : "") + note, na: o.na || "" })); }
  takeaways(T, n) { if (typeof T === "string") { n = T; T = this.book.takeaways; } if (!T.length) throw new Error("The chapter has no takeaways list"); const put = (t, X, n, at = 1) => this.slide({ k: "Summary", t, n, dark: true, body: [{ steps: X, cols: 2, from: X.map((_, i) => i + at) }], max: 20, min: 14, long: true }), m = Math.ceil(T.length / 2);
    if (T.join(" ").split(/\s+/).length > 265) { put("Key takeaways", T.slice(0, m), n); put("Key takeaways, continued", T.slice(m), "The rest of the points from the chapter summary, word for word.", m + 1); }   // a long list takes two slides
    else put("Key takeaways", T, n); }
  // refs: full references, or the first words of references in the chapter's own list
  closing(refs, n1, n2) {
    n1 = n1 || "These are the sources named on the slides. The full reference list, with links, is on the References page of the chapter at opensourcenursing.ca.";
    n2 = n2 || "Every picture is shown whole, under the open licence listed here. Keep these credits if you copy a slide into another presentation.";
    refs = refs.map(r => { const m = this.book.refs.filter(x => x.startsWith(r)); if (m.length !== 1 && r.length > 60) return r; if (m.length !== 1) throw new Error(`Reference "${r}" matches ${m.length} entries`); return m[0]; });
    for (const r of refs) { const who = r.split(/[.,(]/)[0].trim().split(' ').slice(0, 4).join(' '), short = (r.slice(0, 80).match(/\(([A-Z]{3,})\)/) || [])[1]; if (![who, who.replace(/ & /g, ' and ')].some(w => this.said.replace(/’/g, "'").includes(w.replace(/’/g, "'"))) && !(short && this.said.includes(short))) this.warn(`reference not named on any slide: ${r.slice(0, 60)}`); }
    const half = r => { let a = 0, t = r.reduce((x, y) => x + y.length + 40, 0) / 2, i = 0; while (a < t) a += r[i++].length + 40; return [r.slice(0, i), r.slice(i)]; };
    const put = (R, t) => { const [a, b] = half(R); this.slide({ k: "Sources", t, n: n1, left: [{ p: a }], right: [{ p: b }], max: 14, min: 10.5, long: true }); };
    const size = refs.join("").length + refs.length * 45, all = (R, i = 0) => R.forEach((r, k) => put(r, i + k ? "References, continued" : "References"));
    if (size > 8600) { const each = (size - refs.length * 5) / 3, page = [[], [], []]; let sum = 0; for (const r of refs) { page[Math.min(2, Math.floor(sum / each))].push(r); sum += r.length + 40; } all(page); }
    else all(size > 4300 ? half(refs) : [refs]);
    const C = [...this.used].map(k => this.figs[k]).map(f => `**${f.n ? "Figure " + f.n : f.cap.split(/[.:]/)[0]}:** ${f.full}`), many = C.length > 14, last = many ? half(C)[1] : C, [c, d] = half(last);
    if (many) { const [x, y] = half(half(C)[0]); this.slide({ k: "Sources", t: "Picture credits", n: n2, left: [{ p: x }], right: [{ p: y }], max: 14, min: 10.5, long: true }); }
    this.slide({ k: "Sources", t: many ? "Picture credits, continued, and licence" : "Picture credits and licence", n: n2, left: [{ p: c }], right: [{ p: d }, { box: "key", h: "Licence", b: `This presentation: Andrew Lee, ${this.bookName}, opensourcenursing.ca, CC BY-NC-SA 4.0. The pictures carry their own open licences and are not covered by it.` }], max: 14, min: 10.5, long: true });
  }
  async save(file) {
    // pptxgenjs cannot write its own theme colours, so they go into the finished file here
    const zip = await JSZip.loadAsync(await this.p.write({ outputType: "nodebuffer" }));
    for (const f of Object.keys(zip.files).filter(f => /^ppt\/theme\/theme\d+\.xml$/.test(f))) { let x = await zip.file(f).async("string");
      for (const [k, v] of Object.entries(THEME.colors)) x = x.replace(new RegExp(`<a:${k}>[\\s\\S]*?</a:${k}>`), `<a:${k}><a:srgbClr val="${v}"/></a:${k}>`);
      zip.file(f, x.replace(/(<a:clrScheme name=")[^"]*/, "$1" + THEME.name).replace(/(<a:theme [^>]*name=")[^"]*/, "$1" + THEME.name)); }
    for (const f of Object.keys(zip.files).filter(f => /^ppt\/slides\/slide\d+\.xml$/.test(f))) { const x = await zip.file(f).async("string");   // name the first row of each table as its headings, for screen readers
      zip.file(f, x.replace(/<a:tblPr\s*\/>/g, '<a:tblPr firstRow="1"/>').replace(/<a:tblPr>/g, '<a:tblPr firstRow="1">')); }
    for (const f of Object.keys(zip.files)) if (zip.files[f].dir) delete zip.files[f];
    fs.writeFileSync(file, await zip.generateAsync({ type: "nodebuffer", compression: "DEFLATE", compressionOptions: { level: 9 } }));
    if (this.n > this.aim) this.warnings.push(`${this.n} slides: aim for about ${this.aim - 2}`);
    this.warnings.forEach(w => console.log("  ! " + w)); console.log(`${path.basename(file)}: ${this.n} slides, text ${Math.min(...this.sizes)}-${Math.max(...this.sizes)} pt, ${this.used.size} pictures, middle slide ${[...this.counts].sort((a, b) => a - b)[this.counts.length >> 1]} words`);
  }
}
module.exports = { Deck, THEME, ROOT, blocks, lines, high, wide, plain, dims, textRuns, LIMIT, MX, PW, PH, PAD };

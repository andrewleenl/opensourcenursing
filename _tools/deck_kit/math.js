// Survival Math on the shared kit: a formula band, calculator keys, Find-Plug-Check rows, and slides that fill themselves
// from the book (worked examples, questions, cases, survival cards). math_prep.py reads the chapters into .json files first.
"use strict";
const fs = require("fs"), path = require("path"), { Deck, blocks, lines, high, wide, dims, textRuns, LIMIT, MX, PW, PH, PAD } = require("./kit.js");
const count = s => String(s).split(/\s+/).filter(w => /[A-Za-z0-9]/.test(w)).length;
const TAG = { Find: "accent3", Fix: "accent4", Plug: "accent1", Round: "accent6", Check: "accent5", Give: "accent2", Answer: "accent2", Wrong: "accent4", Right: "accent5" };
const LW = 1.3, CH = S => S * 1.2207 / 72 + .12;                                                    // label column; height of a key
const textW = (s, S, b) => [...s].reduce((a, c) => a + wide(c, b), 0) * S / 72;
const isOp = k => /^[÷×+−=√]$/.test(k);
// one row of the work: [{chips:[..]} | {keys:[..], res} | {p:""} | {give:""} | {stop:""}]
function rowParts(it, S, w) {                                                                       // places keys or chips on lines
  const list = it.chips ? it.chips.map(t => ({ t, w: textW(t, S, true) + .3 })) : it.keys.map(t => ({ t, op: isOp(t), w: Math.max(.42, textW(t, S, true) + .22) })).concat(it.res ? [{ t: it.res, res: true, w: textW(it.res, S + 2, true) + .16 }] : []);
  if (it.tail) list.push({ t: it.tail, tail: true, w: textW(it.tail, S, false) + .3 }); let x = 0, row = 0; const gap = it.chips ? .14 : .07; for (const k of list) { if (x > 0 && x + k.w > w) { x = 0; row++; } k.x = x; k.row = row; x += k.w + gap; } return { list, rows: row + 1 };
}
const fr = z => Array.isArray(z) ? Math.max(...z.map(t => textW(t.replace(/~/g, ""), S0, true))) : textW(z, S0, true); let S0 = 18;
const itemH = (it, S, w) => it.chain ? 2 * high(1, S) + .14 : it.chips || it.keys ? rowParts(it, S, w).rows * (CH(S) + .07) - .07 : high(lines(it.p || it.give || it.stop, S + (it.give ? 2 : 0), w, !!(it.give || it.stop)), S + (it.give ? 2 : 0));
const tag = (l, S) => { const s = Math.min(S, 18, S * (LW - .16) / Math.max(.1, Math.max(...l.split(" ").map(z => textW(z, S, true))))); return Math.floor(lines(l, s, LW - .16, true) > 2 ? Math.min(s, 14) : s); };   // size of a step label
blocks.work = {
  geo(b, S, w) { const cw = w - LW - 2 * PAD; return b.work.map(r => Math.max(.5, high(lines(r.l, tag(r.l, S), LW - .16, true), tag(r.l, S)) + .14, r.items.reduce((a, it) => a + itemH(it, S, cw), 0) + .07 * (r.items.length - 1) + .18)); },
  h(b, S, w) { return this.geo(b, S, w).reduce((a, x) => a + x, 0) + .09 * (b.work.length - 1); },
  used(b, e) { return Math.min(e, .16 * b.work.length); },
  draw(k, b, S, x, y, w, extra) {
    const g = this.geo(b, S, w), more = this.used(b, extra || 0) / g.length, cw = w - LW - 2 * PAD; let yy = y;
    b.work.forEach((r, i) => { const H = g[i] + more, col = TAG[r.l] || "accent3";
      k.shape("rect", { x: x + LW, y: yy, w: w - LW, h: H, fill: { color: k.dark ? "accent3" : "bg2" } }, "Row");
      k.text([{ text: r.l, options: { bold: true, fontSize: tag(r.l, S), color: "FFFFFF" } }], { x, y: yy, w: LW, h: H, fill: { color: k.dark && col === "accent1" ? "accent6" : col }, valign: "middle", align: "center", margin: 4 }, "Step " + r.l);
      const tot = r.items.reduce((a, it) => a + itemH(it, S, cw), 0) + .07 * (r.items.length - 1); let iy = yy + (H - tot) / 2; const ix = x + LW + PAD;
      for (const it of r.items) { const ih = itemH(it, S, cw);
        if (it.chain) { let cx = ix; S0 = S; for (const z of it.chain) { const cw = fr(z) + (Array.isArray(z) ? .22 : .14), run = t => t.split("~").map((q, n) => ({ text: q, options: { bold: true, fontSize: S, color: n % 2 ? "accent4" : "tx2", ...(n % 2 ? { strike: "sngStrike" } : {}) } })).filter(q => q.text);
            if (Array.isArray(z)) { const hh = high(1, S) + .03; k.text(run(z[0]), { x: cx, y: iy, w: cw, h: hh, margin: 0, align: "center", valign: "middle" }, "Top of the fraction"); k.shape("line", { x: cx, y: iy + ih / 2, w: cw, h: 0, line: { color: "tx2", width: 1.5 } }, "Fraction line"); k.text(run(z[1]), { x: cx, y: iy + ih - hh, w: cw, h: hh, margin: 0, align: "center", valign: "middle" }, "Bottom of the fraction"); }
            else k.text([{ text: z.replace(/^=(?=\S)/, "= "), options: { bold: true, fontSize: /^[×=]$/.test(z) ? S : S + 2, color: "tx2" } }], { x: cx, y: iy, w: cw + (/^=/.test(z) && z.length > 1 ? .3 : 0), h: ih, margin: 0, align: "center", valign: "middle" }, "Sign");
            cx += cw + .1; } }
        else if (it.chips || it.keys) rowParts(it, S, cw).list.forEach(c => { const cy = iy + c.row * (CH(S) + .07);
          if (c.res || c.tail) k.text([{ text: c.t, options: { bold: !c.tail, fontSize: c.tail ? S : S + 2, color: k.dark ? "FFFFFF" : "tx2" } }], { x: ix + c.x, y: cy, w: c.w + .1, h: CH(S), margin: [5, 0, 0, 0], valign: "middle" }, "Screen");
          else k.text([{ text: c.t, options: { bold: true, fontSize: S, color: c.op ? "FFFFFF" : "tx2" } }], { x: ix + c.x, y: cy, w: c.w, h: CH(S), fill: { color: c.op ? "accent1" : "FFFFFF" }, line: { color: c.op ? "accent1" : "9AA9BC", width: 1 }, shape: "roundRect", rectRadius: .06, align: "center", valign: "middle", margin: 0 }, it.keys ? "Key " + c.t : "Number " + c.t); });
        else k.text(textRuns(it.p || it.give || it.stop, { size: S + (it.give ? 2 : 0), bold: !!(it.give || it.stop), color: it.stop ? (k.dark ? "FFFFFF" : "accent4") : it.give ? (k.dark ? "FFFFFF" : "tx2") : k.dark ? "FFFFFF" : undefined }).map(z => (z.options.color = z.options.color || "tx1", z)), { x: ix, y: iy, w: cw, h: ih, margin: 0, valign: "middle" }, "Text");
        iy += ih + .07; }
      yy += H + .09; }); } };
blocks.formula = {
  geo(b, S, w) { const F = [].concat(b.formula), big = Math.min(32, S + 10, (w - .4) / textW(F[0], 1, true) * .94), small = Math.min(S, 18); return { F, big, small, h: high(1, big) + (F[1] ? F.slice(1).reduce((a, t) => a + high(lines(t, small, w - .5), small), 0) + .06 : 0) + (b.h ? high(1, 13) : 0) + .32 }; },
  h(b, S, w) { return this.geo(b, S, w).h; },
  draw(k, b, S, x, y, w) { const g = this.geo(b, S, w), P = []; if (b.h) P.push({ text: b.h, options: { fontSize: 13, bold: true, color: "F2B8B2", breakLine: true } });
    P.push({ text: g.F[0], options: { fontSize: Math.floor(g.big), bold: true, color: "FFFFFF", breakLine: g.F.length > 1 } }); g.F.slice(1).forEach((t, i) => P.push({ text: t, options: { fontSize: g.small, color: "FFFFFF", breakLine: i < g.F.length - 2 } }));
    k.text(P, { x, y, w, h: g.h, fill: { color: k.dark ? "accent3" : "accent1" }, align: "center", valign: "middle", margin: 8, shape: "roundRect", rectRadius: .08 }, "Formula"); } };

const short = v => { const n = +v, d = Math.abs(n) >= .1 ? 2 : 4; return String(+n.toFixed(d)); };                              // a wrong answer as the calculator user would say it
const facts = t => t.replace(/\.$/, "").split(/(?:,|\.) (?=[A-Za-z][^,.]* = )/);                                     // "D = 4 mg, H = 2 mg. Time = 2 minutes." -> its parts
const chipsOf = L => L.length && L.every(t => /^[^=.]{1,34} = [^=]{1,40}$/.test(t.replace(/(\d)\.(\d)/g, "$1_$2"))) ? L : null;
const first = t => (t.match(/^.*?[.?!](?=\s|$)/) || [t])[0];
const said = r => `${r.l}: ` + r.items.map(i => i.chain ? i.say + "." : i.keys ? i.keys.join(" ") + (i.res ? " " + i.res : "") + (i.res && !/\D$/.test(i.res) ? "." : "") : i.p || i.stop || i.give).join(" ").replace(/\*\*/g, "");
const many = w => { const L = w.split(" · "); return L.length > 2 || (L.length === 2 && (L[1].split(" ")[0] === L[0].split(" ")[0] || L[1].length > 30)); };
const cap = s => /^\**(mg|mcg|mL|g|kg|mmol)\b/.test(s) ? s : s.replace(/^(\**)([a-z])/, (m, a, b) => a + b.toUpperCase());
const cardsOf = C => C.map(c => ({ h: c.who, c: /order|protocol/i.test(c.who) ? "accent1" : /label|bag|vial/i.test(c.who) ? "accent3" : "accent5", b: many(c.what) ? c.what.split(" · ").reduce((L, z, i) => { if (!i || z.split(" ")[0] === c.what.split(" ")[0] || /^insulin/.test(z)) L.push(`**${z}**`); else if (z.length > 30 || /\*\*$/.test(L[L.length - 1])) L.push(z); else L[L.length - 1] += " · " + z; return L; }, []) : [c.what.replace(/^(.*?)( · |$)/, "**$1**$2")] }));

const NB = "\u00a0", tidy = v => typeof v === "string" ? v.replace(/(\w)'(\w)/g, "$1’$2").replace(/s' /g, "s’ ").replace(/(^|[^\d.])(\d{1,3}) (\d{3})(?!\d)/g, `$1$2${NB}$3`).replace(/(\d) (?=(mL|mg|mcg|kg|g|lb|units?|drops?|mmol|hours?|minutes?|seconds?|h)(\b|\/))/g, `$1${NB}`) : Array.isArray(v) ? v.map(tidy) : v && typeof v === "object" ? Object.fromEntries(Object.entries(v).map(([a, b]) => [a, a === "f" ? b : tidy(b)])) : v;
class MathDeck extends Deck {
  constructor(B) { const figs = {}; for (const k in B.figs) figs[k] = Object.assign({ credit: "Drawing: Andrew Lee, Survival Math, CC BY-NC-SA 4.0" }, B.figs[k]);
    super({ ch: B.label, label: B.label, title: B.title, figs, B, bookName: "Survival Math: A Canadian Open Text", aim: 34 }); this.B = B; }
  slide(o) { return super.slide(tidy(o)); }
  begin(m, t, n) { return super.begin(m, t, n ? tidy(n).replace(/\*\*/g, "") : n); }
  // title slide: the chapter's own drawing on white
  opening(o) { o = tidy(o);
    super.begin("Opening", this.title, o.n); const x = 5.55, w = PW - x, H = 4.75, f = this.figs[o.fig];
    this.text([{ text: this.label, options: { fontSize: 20, bold: true, color: "F2B8B2" } }], { x: MX, y: .95, w: 4.5, h: .4, margin: 0, valign: "middle" }, "Chapter number");
    this.shape("rect", { x, y: 0, w, h: H, fill: { color: "FFFFFF" } }, "Panel");
    if (f) { const [pw, ph] = dims(f.file), s = Math.min((w - .7) / pw, (H - .4) / ph); this.s.addImage({ path: f.file, x: x + (w - pw * s) / 2, y: (H - ph * s) / 2, w: pw * s, h: ph * s, altText: f.alt, objectName: "Picture" }); this.used.add(o.fig); }
    else this.text([{ text: o.big, options: { fontSize: 54, bold: true, color: "tx2" } }], { x: x + .3, y: .3, w: w - .6, h: H - .6, align: "center", valign: "middle", margin: 0 }, "Formula");
    this.shape("rect", { x, y: H, w, h: PH - H, fill: { color: "bg2" } }, "Panel");
    this.text([{ text: "In this session", options: { fontSize: 18, bold: true, color: "tx2", breakLine: true, paraSpaceAfter: 5 } }].concat(o.topics.map((t, i) => ({ text: t, options: { fontSize: 18, color: "tx1", bullet: { indent: 15 }, breakLine: i < o.topics.length - 1, paraSpaceAfter: 3 } }))), { x: x + .35, y: H + .2, w: w - .7, h: PH - H - .4, margin: 0, valign: "top" }, "Topics");
    this.text([{ text: "Andrew Lee, BEd, BN, MN, RN, CCN(C)", options: { fontSize: 16, bold: true, color: "FFFFFF", breakLine: true, paraSpaceAfter: 4 } }, { text: this.bookName, options: { fontSize: 14, color: "FFFFFF", breakLine: true, paraSpaceAfter: 4 } }, { text: "opensourcenursing.ca", options: { fontSize: 14, color: "FFFFFF", hyperlink: { url: "https://opensourcenursing.ca" }, breakLine: true, paraSpaceAfter: 10 } }, { text: "Licensed CC BY-NC-SA 4.0", options: { fontSize: 12, color: "FFFFFF" } }], { x: MX, y: 5.05, w: 4.5, h: 1.95, margin: 0, valign: "bottom" }, "Author and licence");
  }
  outcomes(L, n) { this.slide({ k: "Learning outcomes", t: `By the end of this ${/Appendix/.test(this.label) ? "appendix" : "chapter"} you will be able to`, max: 24, body: [{ steps: L, cols: L.length > 4 ? 2 : 1 }], n: `${n ? n + "\n\n" : ""}In the book's words: ${this.B.outcomes.join(" ")}` }); }
  // a worked example of the book. two: a slide with only the order and the label comes first. say: {Check: ["shorter words"]}; drop: ["If you skip the fix"]
  ex(num, o = {}) {
    const e = this.B.ex[num]; if (!e) throw new Error("No example " + num); const say = o.say || {}, W = [];
    for (let s of e.steps) { if ((o.drop || []).includes(s.l)) continue; if (/^(Find|Work)/.test(s.l)) s = { l: s.l, items: s.items.flatMap(i => i.p !== undefined && facts(i.p.replace(/\*\*/g, "")).length > 1 && chipsOf(facts(i.p.replace(/\*\*/g, ""))) ? facts(i.p.replace(/\*\*/g, "")).map(p => ({ p })) : [i]) };
      const P = s.items.filter(i => i.p !== undefined).map(i => i.p.replace(/\*\*/g, "")), fact = /^(Find|Work)/.test(s.l) ? P.filter(p => chipsOf([p])) : [], chips = fact.length > 1 || (fact.length && fact.length === P.length) ? fact : null, items = []; let put = false, kept = 0; const own = say[s.l] ? [].concat(say[s.l]) : null;
      if (chips) items.push({ chips });
      if (own && own.includes("@")) { const K = s.items.filter(i => i.p === undefined); own.forEach(p => items.push(p === "@" ? K.shift() : { p })); items.push(...K); }
      else for (const i of s.items) { if (i.p === undefined) { items.push(i); continue; } if (chips && fact.includes(i.p.replace(/\*\*/g, ""))) continue; if (own) { if (!put) { own.forEach(p => items.push({ p })); put = true; } continue; }
        const q = i.p.replace(/The next digit is (\d)\. That is (?:5 or more, so|4 or less:) ([^.]+(?:\.\d+)?)\.$/, "The next digit is $1: $2."), most = s.l === "Check" ? 18 : 15, t = count(q) <= most ? q : count(first(q)) <= most ? first(q) : ""; if (t && kept < (s.l === "Check" ? 2 : 4)) { items.push({ p: t }); kept++; } }
      for (let i = 1; i < items.length; i++) if (items[i].p && /^(Now|That is|So) /.test(items[i].p) && items[i].p.length < 34 && items[i - 1].keys && !items[i - 1].tail) { items[i - 1].tail = items[i].p; items.splice(i--, 1); }
      if (!o.fig && (o.two || !e.cards.length)) for (let i = 1; i < items.length; i++) if (items[i].keys && !items[i].tail && /:$/.test(items[i - 1].p || "") && items[i - 1].p.length < 46 && rowParts({ ...items[i], tail: items[i - 1].p }, items.filter(z => z.keys).length > 2 ? 17 : 22, 10.4).rows === 1) { items[i].tail = items[i - 1].p.replace(/:$/, "").replace(/\*\*/g, ""); items.splice(--i, 1); }
      if (!items.length && P.length) items.push({ p: first(P[0]) }); if (items.length) W.push({ l: s.l, items }); }
    const k = `${e.sec.toUpperCase()} Example ${num}`, C = cardsOf(e.cards), full = "Worked solution\n" + e.steps.map(said).join("\n");
    if (o.two) this.slide({ k: k + " · Your turn first", t: o.t || e.t, long: true, max: 28, body: [...(C.length ? [{ cards: C }] : o.facts ? [{ cards: o.facts.map(([h, b], i) => ({ h, b, c: ["accent1", "accent3", "accent5"][i] })) }] : []), { box: "ask", h: "Before the next slide", b: o.ask || "Write the numbers with their units. **Guess** the answer. Then plug." }], n: `${o.pre ? o.pre + "\n\n" : ""}Give the class a minute or two with their own calculators. Ask for a guess first, then for the keys they pressed.` });
    const why = e.why ? e.why + "\n\n" : "", body = [{ work: W }]; if (o.box) body.push(o.box);
    this.slide(Object.assign({ k, max: 26, t: o.two ? (o.t2 || (z => /[?.]$/.test(z) ? z + " The work" : z + ": the work")(o.t || e.t)) : o.t || e.t, long: true, min: 13, n: why + (o.n ? o.n + "\n\n" : "") + full }, !o.two && C.length && !o.fig ? { split: o.split || .36, left: [{ cards: C, cols: 1 }], right: body } : o.fig ? { split: o.split || .62, left: [...(!o.two && C.length ? [{ cards: C, cols: C.length }] : []), ...body], right: [{ fig: o.fig }] } : { body }));
  }
  // a question of the book on two slides
  q(num, o = {}) {
    const x = this.B.q[num]; if (!x) throw new Error("No question " + num); const k = o.k || `Practice · question ${num} of the ${/App/.test(this.label) ? "appendix" : "chapter"}`, C = [], note = o.n || "Give the class a minute or two. Ask for a guess first.";
    const rest = x.stem.replace(/(Order|Label|Bag|Reference|Tubing|Protocol): \*\*(.*?)\*\*( \([^)]*\))?\.?\s*/g, (m, a, b, c) => { C.push({ who: a === "Reference" ? "The reference says" : a === "Order" ? "The order says" : a === "Bag" ? "The bag says" : a === "Tubing" ? "The tubing" : a === "Protocol" ? "The protocol says" : "The label says", what: b + (c || "") }); return ""; }).trim();
    if (!x.num) { const why = x.why.map(([a, c, t]) => [a.replace(/ and /g, ", "), cap(t.replace(/ Review Chapters? [\d, and]+\.$/, ""))]), right = [].concat(x.ans).map(a => a.toUpperCase()).join("");
      this.slide({ k, t: o.t || "What would you choose?", n: note, long: true, max: 22, body: [{ p: x.stem }, { opts: x.opts }] });
      return this.slide({ k, t: "Answer: " + [...right].join(", ").replace(/, (?=.$)/, " and "), n: (o.na ? o.na + "\n\n" : "") + "Why: " + why.map(r => r.join(": ")).join(" "), long: true, max: 20, body: [{ opts: [...right].map(l => x.opts["ABCDEF".indexOf(l)]), right, letters: right }, { table: [["Choice", "Why"], ...why], w: [1.1, 10], less: 0 }] }); }
    this.slide({ k, t: o.t || "Your turn", n: note, long: true, max: C.length ? 28 : 34, body: [...(C.length ? [{ cards: cardsOf(C) }] : []), { p: rest }, { box: "ask", h: "Before the next slide", b: o.ask || "**Guess** first. Then Find, Plug, Check." }] });
    const W = this.rows(x), s = (x.slips || [])[o.slip === undefined ? 0 : o.slip], body = [{ work: W }]; if (s && o.slip !== null) body.push({ box: "safety", h: `If you got ${short(s[0])}`, b: s[1].replace(/\*\*/g, "") });
    this.slide({ k, t: "Answer: " + this.ans(x), long: true, max: 26, min: 13, body, n: (o.na ? o.na + "\n\n" : "") + "Solution. " + x.rows.join(" ") + ((x.slips || []).length > 1 ? "\n\nOther common slips: " + x.slips.slice(1).map(z => `${short(z[0])}: ${z[1]}`).join(" ") : "") });
  }
  ans(x) { const v = String(+(+x.ans).toFixed(4)).replace("-", "−"), n = +x.ans; return `${n >= 10000 ? v.replace(/\B(?=(\d{3})+(?!\d))/g, "\u00a0") : v} ${x.unit.replace(/\(s\)/, n === 1 || n < 1 ? "" : "s")}`; }
  rows(x) { const W = this.rows_(x); for (let i = W.length - 2; i > 0; i--) if (W[i].items[0].give && W[i].l === "Answer") { W[i - 1].items.push({ p: W[i].items[0].give }); W.splice(i, 1); } return W; }
  rows_(x) { const W = []; for (const r of x.rows) { const m = r.match(/^\*\*([^*]+?):\*\*\s*(.*)$/); if (!m) { const g = r.replace(/\*\*/g, ""); if (/^(Give|Set|Draw|The|Each|Record|Order|Push|It|There|Mix|Stop|Chart|You|About|H|Answer|Waste|Keep|Yes|No)\b/.test(g)) W.push({ l: /^(Give|Draw)/.test(g) ? "Give" : "Answer", items: [{ give: g }] }); continue; }
      const t = m[2].replace(/\*\*/g, ""), L = m[1]; if (L === "Find") { const c = chipsOf(facts(t)); W.push({ l: L, items: c ? [{ chips: c }] : [{ p: t }] }); continue; }
      const eq = t.replace(/(\d)\u00a0(\d)/g, "$1$2").match(/^([√(]?[\d. ]+(?: ?[÷×+−] ?[\d. ]+)+) = (.+?)\.?$/); if (eq && eq[2].split(" ").length < 4) { W.push({ l: L, items: [{ keys: eq[1].trim().split(/\s*([÷×+−])\s*/).filter(Boolean).map(z => z.replace(/ /g, "")).concat("="), res: eq[2] }] }); continue; }
      const S = t.match(/[^.?!]*(?:\.(?=\d)[^.?!]*)*[.?!]+/g) || [t]; let u = "", i = 0; while (i < S.length && (i === 0 || count(u + S[i]) <= 22)) u += S[i++]; W.push({ l: L, items: [{ p: cap(u.trim()) }] }); } return W; }
  // several short questions of the book on one slide, then the same slide with the answers. rows: [[number, "short question", "short reason"], ...]
  quick(t, rows, o = {}) {
    const N = rows.map(r => r[0]), k = `Practice · questions ${N.sort((a, b) => a - b).slice(0, -1).join(", ")} and ${N[N.length - 1]} of the ${/App/.test(this.label) ? "appendix" : "chapter"}`, A = rows.map(([q, s, w]) => { const x = this.B.q[q]; return [s, x.num ? this.ans(x) : x.opts["abcdef".indexOf([].concat(x.ans)[0])], w || ""]; }), why = A.some(a => a[2]);
    this.slide({ k, t, long: true, max: 26, body: [{ table: [[o.h || "The question", "Your answer"], ...rows.map(r => [r[1], ""])], w: o.w || [3, 1.3], less: 0 }], n: o.n || "Students write the answers on paper first, alone. Then they compare with a partner." });
    this.slide({ k, t: o.t2 || "The answers", long: true, max: 26, min: 13, body: [{ table: [[o.h || "The question", "Answer", ...(why ? ["Why"] : [])], ...A.map(a => why ? a : a.slice(0, 2))], w: why ? o.w2 || [2.4, 1.1, 2] : o.w || [3, 1.3], less: 0 }], n: `${o.na ? o.na + "\n\n" : ""}Full solutions\n` + rows.map(([q]) => { const x = this.B.q[q]; return `Question ${q}: ` + (x.num ? x.rows.join(" ") : x.why.map(z => `${z[0]} is ${z[1]}. ${z[2]}`).join(" ")); }).join("\n") });
  }
  // a chart-based case: the chart on a dark slide, then the questions with their work. rows: [[question number, "short question"], ...]
  chart(num, rows, o = {}) {
    const c = this.B.q[num].lead; if (!c) throw new Error(`Question ${num} opens no case`); const ask = o.ask || rows.map(r => r[1]);
    this.slide({ dark: true, k: "From the chart", t: o.t || c.t.replace(/^(Case \d+|Mixed case): /, ""), long: true, max: 20, min: 13, split: o.split || .5, left: [{ table: [["In the chart", "What it says"], ...c.chart], w: [2.2, 3.4], less: 0 }], right: [...(!c.cards.length ? [] : [{ cards: cardsOf(c.cards).map(z => (z.c === "accent1" && (z.c = "accent2"), z.c === "accent3" && (z.c = "accent4"), z)), cols: 1 }]), ...(o.two ? [] : [{ box: "ask", b: ask, dot: ask.length > 1 }])], n: `${o.n ? o.n + "\n\n" : ""}Some numbers in the chart are not needed for the math. Ask which ones, and why a nurse still reads them.` });
    if (o.two) this.slide({ dark: true, k: "From the chart", t: "Before the next slide", long: true, max: 28, body: [{ box: "ask", b: ask, dot: ask.length > 1 }], n: "Work in pairs. Go back to the chart slide when a number is needed." });
    const T = rows.map(([q, t, own]) => { const x = this.B.q[q]; if (!x.num) { const l = [].concat(x.ans)[0]; return [t, own || (x.why.find(w => w[1] === "correct") || ["", "", ""])[2], x.opts["abcdef".indexOf(l)]]; } const p = x.rows.map(r => r.replace(/\*\*/g, "")).find(r => /^Plug:/.test(r)); return [t, own || (p || "").replace(/^Plug: /, ""), this.ans(x)]; });
    this.slide({ dark: true, k: "From the chart", t: o.t2 || "What did you get?", long: true, max: 20, min: 13, body: [{ table: [["Question", "Work", "Answer"], ...T], w: o.w || [4, 5, 3], less: 0 }, ...(o.box ? [o.box] : [])], n: `${o.na ? o.na + "\n\n" : ""}Full solutions\n` + rows.map(([q]) => { const x = this.B.q[q]; return `Question ${q}: ` + (x.num ? x.rows.join(" ") : x.why.map(w => `${w[0]} is ${w[1]}. ${w[2]}`).join(" ")); }).join("\n") });
  }
  second(num, o = {}) { const x = this.B.q[num], c = x.lead, k = `The Second Check · question ${num}`, l = x.ans[0].toUpperCase();
    this.slide({ k, t: o.t || c.t, long: true, max: 20, min: 13, split: .5, left: [{ cards: cardsOf(c.cards), cols: 1 }, { box: "ask", h: "You are the second nurse", b: "Work it out **alone** first. Then compare. Where is the first mistake, if there is one?" }], right: [{ table: [["Step", "The first nurse wrote"], ...c.chart], w: [1, 3.4], less: 0 }], n: o.n || "Students work alone and quietly for one minute. Then they compare with a partner. That is how an independent double check works." });
    this.slide({ k, t: l === "D" ? "Nothing is wrong" : `The mistake is in ${x.opts["ABCD".indexOf(l)].split(":")[0]}`, long: true, max: 22, body: [{ table: [["Step", "The first nurse wrote"], ...c.chart], w: [1, 5], less: 0 }, { box: l === "D" ? "teach" : "safety", h: l === "D" ? "You agree" : "What went wrong", b: x.why[0][2].replace(/ Review Chapter.*$/, "") }], n: `${o.na ? o.na + "\n\n" : ""}${x.why[0][2]}` }); }
  checks(n, o = {}) { const c = this.B.card.find(x => /five survival checks/i.test(x[0])), R = this.B.card.find(x => /Red flags/.test(x[0])); this.slide({ k: o.k || "Survival checks", t: o.t || "Five questions, every time", src: o.src, long: true, max: 24, body: [{ steps: c[1], cols: c[1].join(" ").length > 230 || (R[1].length > 1 && o.flags !== false) ? 2 : 1 }, ...(o.flags === false ? [] : [{ box: "safety", h: "Red flags: Stop. Recheck. Ask.", b: R[1], dot: R[1].length > 1 }])], n }); }
  checks_(k, t, L, box, n, src) { this.slide({ k, t, src, long: true, max: 24, body: [{ steps: L, cols: L.join(" ").length > 230 ? 2 : 1 }, box], n }); }
  // the survival card of the chapter, word for word, without the checks that have their own slide
  card(n, o = {}) {
    const words = L => count(L.map(x => x[1].map(y => y.f ? y.f.join(" ") : y).join(" ")).join(" ")), base = this.B.card.filter(x => !/five survival checks/i.test(x[0])), G = o.short === false || words(this.B.card) <= 105 ? this.B.card : words(base) <= 120 ? base : base.filter(x => !/Red flags/.test(x[0])), one = ([h, L]) => { const f = L.filter(x => x.f), t = L.filter(x => !x.f); return [...f.map(x => / = /.test(x.f[x.f.length - 1]) ? { formula: [x.f[x.f.length - 1]], h: x.f[0] } : { cards: [{ h: x.f[0], b: x.f.slice(1), c: "accent4" }] }), ...(t.length ? [{ cards: [{ h, b: t, c: /Red flags/.test(h) ? "accent4" : /checks/.test(h) ? "accent5" : "accent2" }], dot: t.length > 1 }] : [])]; };
    const size = B => B.reduce((a, b) => a + (b.formula ? 1 : .6 + b.cards[0].b.reduce((s, z) => s + Math.ceil(z.length / 52) * .3 + .07, 0)), 0), all = G.map(one).flat().map(x => [x]); let at = all.length, best = size(all.flat()) > 3.4 ? 99 : 0;
    if (best) for (let i = 1; i < all.length; i++) { const m = Math.max(size(all.slice(0, i).flat()), size(all.slice(i).flat())); if (m < best - .05) { best = m; at = i; } } const pick = c => c.flatMap(i => all[i].flat()), L = o.cols ? pick(o.cols[0]) : all.slice(0, at).flat(), R = o.cols ? pick(o.cols[1]) : all.slice(at).flat();   // cols: [[0, 2], [1]] puts the parts in these columns
    this.slide(Object.assign({ dark: true, k: "Summary", t: "Survival card", long: true, max: R.length ? 18 : 22, min: 11.5, n: `${n}\n\nThese are the words of the Survival Card at the end of the ${/App/.test(this.label) ? "appendix" : "chapter"}. Students can take a screenshot of it online.` }, R.length ? { split: o.split || .5, left: L, right: R } : { body: L })); }
  end(refs, more, n) {
    const R = refs.map(r => { const m = this.B.refs.filter(x => x.startsWith(r)); if (m.length !== 1) throw new Error(`Reference "${r}" matches ${m.length}`); return m[0].replace(/\s*(Retrieved [A-Z][a-z]+ \d+, \d{4}, from )?https?:\/\/\S+/g, "").trim(); });
    for (const r of refs) { const w = r.split(/[.,(]/)[0].trim(); if (!this.said.replace(/’/g, "'").includes(w.replace(/’/g, "'"))) this.warn("reference not named on any slide: " + r); }
    const lic = { box: "key", h: "Licence", b: "This presentation and its drawings: Andrew Lee, Survival Math: A Canadian Open Text, opensourcenursing.ca, CC BY-NC-SA 4.0. Every drug name, strength and dose is an example for practising the math." }, prac = { cards: [{ h: "On the website", c: "accent5", b: more }], dot: true };
    this.slide(Object.assign({ k: "Wrap-up", t: R.length ? "Keep practising, and sources" : "Keep practising", long: true, max: R.length ? 17 : 22, min: 10.5, n: `${n ? n + "\n\n" : ""}Assign the practice questions that were not used today. The website explains the common mistakes as students answer. Full references, with links, are on the About page of the chapter.` }, R.length ? { split: .5, left: [prac, lic], right: [{ cards: [{ h: "Sources", c: "accent3", b: R }] }] } : { body: [prac, lic] })); }
}
module.exports = { MathDeck };

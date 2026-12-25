/* Textbook look (optimize_site.py, _tools/book_look.js): every chapter was built with its own page code, so this marks the same
   parts (title, headings, callouts, questions, glossary) with the same names and book_look.css styles them once. It changes no wording. */
(function(){
  "use strict";
  var main = document.querySelector("main"); if(!main) return;
  var M = {}; try { M = JSON.parse(document.getElementById("data").textContent).meta || {}; } catch(e){}
  var KICK = "Chapter " + M.chapter + " · " + M.title;
  var LAB = /^\s*(?:(?:Patient Education|Clinical Safety|Going Deeper|Canadian Context|Lifespan Considerations|Scope in Practice|Medications|Practice Story|Clinical Judgment)(?:\s*[·:(]?\s*RN required[,;·]?\s*PN optional\)?)?|Advanced(?:\s*[·:(—-]\s*optional for PN students\)?)?|RN only(?:\s*[·:(—-]\s*not required for PN students\)?)?)(?=\s*(?:[·:—–]|$))/i;
  var MATH = {"clinical-safety": "Safety", "scope-in-practice": "Scope in practice", "clinical-judgment": "Clinical judgment", "canadian-context": "Canadian context", "math-tip": "Math tip"};
  document.documentElement.classList.add("bk");
  function all(s, r){ return Array.prototype.slice.call((r || main).querySelectorAll(s)); }
  function cls(e, c){ if(e && !e.classList.contains(c)) e.classList.add(c); }
  function txt(e){ return (e.textContent || "").replace(/\s+/g, " ").trim(); }

  /* wrap the characters from a to b of an element in a span */
  function wrap(el, a, b, name){
    var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), n, at = 0, r = document.createRange(), s = false;
    while((n = w.nextNode())){
      var end = at + n.data.length;
      if(!s && a >= at && a < end){ r.setStart(n, a - at); s = true; }
      if(s && b > at && b < end){ r.setEnd(n, b - at); break; }
      if(s && b === end){ r.setEnd(n, n.data.length); at = -1; break; }
      at = end;
    }
    if(at >= 0 || b >= el.textContent.length) r.setEnd(el, el.childNodes.length);   /* to the end: take whole tags, so no empty copy is left behind */
    var sp = document.createElement("span"); sp.className = name;
    sp.appendChild(r.extractContents()); r.insertNode(sp);
  }
  function callout(box){
    if(box.classList.contains("bk-box")) return;
    cls(box, "bk-box");
    var f = box.firstElementChild; if(!f) return;
    var t = f.textContent, m = LAB.exec(t);
    if(!m && MATH[(box.className.match(/box-([\w-]+)/) || [])[1]] && /^Survival Math/.test(M.book || "")){      /* Survival Math: the same small label as in its PDF */
      var l = document.createElement("span"); l.className = "bk-lab"; l.textContent = MATH[box.className.match(/box-([\w-]+)/)[1]];
      var ti = document.createElement("span"); ti.className = "bk-boxt"; ti.append.apply(ti, Array.prototype.slice.call(f.childNodes));
      var s = document.createElement("span"); s.className = "bk-sep"; s.textContent = ": ";
      f.append(l, s, ti); cls(f, "bk-boxh"); return;
    }
    if(!m){ if(/^H\d$/.test(f.tagName) || /title/.test(f.className)) cls(f, "bk-boxh"); return; }
    cls(f, "bk-boxh");
    var rest = /^\s*[·:—–]?\s*/.exec(t.slice(m[0].length))[0].length, a = m[0].length, b = a + rest;
    if(b >= t.trimEnd().length){
      cls(f, "bk-only");
      var n = f.nextElementSibling;
      if(n && (/^H\d$/.test(n.tagName) || /box-(sub|title)/.test(n.className))) cls(n, "bk-boxt");
      return;
    }
    wrap(f, b, t.length, "bk-boxt"); if(b > a) wrap(f, a, b, "bk-sep"); wrap(f, 0, a, "bk-lab");
  }
  /* "Chapter 22: Diabetes Mellitus" as a large number above the title. The words stay as they were for a screen reader. */
  function opener(h){
    var m = h && !h.classList.contains("bk-chap") && /^(Chapter|Appendix)\s+(\w+):\s+(.+)$/.exec(txt(h));
    if(!m) return;
    var no = document.createElement("span"), b = document.createElement("b"), i = document.createElement("i");
    no.className = "bk-chno"; b.textContent = m[2]; i.textContent = ": ";
    no.append(m[1] + " ", b, i); h.replaceChildren(no, m[3]); cls(h, "bk-chap");
  }
  function mark(){
    var open = main.querySelector(".osn-open");
    if(open){ for(var o = open; o && o !== main; o = o.parentElement) cls(o, "bk-wrap"); opener(open.querySelector("h1")); return; }
    all("input[type=radio],input[type=checkbox],.q button.opt,.numrow input,.q select,.q input.num").forEach(function(i){   /* Chapter 36 uses buttons; .qf is question_formats.js; lists and number boxes are Clinical Skills */
      var q = i.closest(".qcard,.q,.qblock") || i.closest("fieldset"), l = i.closest("label,button");
      if(!q || i.closest(".qf")) return;
      cls(q, "bk-q"); if(l && !i.matches("select,.num") && !i.closest(".numrow")) cls(l, "bk-opt");
      for(var p = q.parentElement; p && p !== main; p = p.parentElement) cls(p, "bk-flat");
    });
    all("aside.box,div.box[class*=\"box-\"]").forEach(callout);
    var hs = all("h1,h2,h3,h4,h5,h6").filter(function(h){ return !h.closest(".bk-box,.bk-q,.sm-ex,.sm-card,.sm-card2,.sm-formula,.plug,footer,.pager,[data-osn-hid]"); });
    var t = hs.filter(function(h){ return /^H[12]$/.test(h.tagName) && h.getClientRects().length; })[0];
    if(t){
      cls(t, "bk-title");
      for(var p = t.parentElement; p && p !== main; p = p.parentElement) cls(p, "bk-wrap");
      var k = t.previousElementSibling;
      if(!k || !k.classList.contains("bk-kicker")){
        if(k && /kicker|eyebrow|crumb/.test(k.className)) cls(k, "bk-oldk");
        k = document.createElement("p"); k.className = "bk-kicker"; k.textContent = KICK; t.parentNode.insertBefore(k, t);
      }
      all(".kicker,.page-kicker,.eyebrow,.crumb").forEach(function(c){ if(c !== k && !c.closest(".bk-box,.bk-q") && (c.compareDocumentPosition(t) & 4)) cls(c, "bk-oldk"); });
      var sub = hs.slice(hs.indexOf(t) + 1), top = Math.min.apply(null, sub.map(function(h){ return +h.tagName[1]; }));
      sub.forEach(function(h){
        var c = "bk-h" + Math.min(4, +h.tagName[1] - top + 2);
        ["bk-h2", "bk-h3", "bk-h4"].forEach(function(x){ if(x !== c) h.classList.remove(x); }); cls(h, c);
      });
    }
    if(/^#\/?terms/.test(location.hash) && !main.querySelector(".bk-flash")){
      var f = all(".flash,.flashcard,.fc-card,.fc,.cardwrap,.card").filter(function(e){ return !e.closest(".pager,.cards") && !e.querySelector(".card-inner,.card-face"); });
      cls(f.filter(function(e){ return e.tagName === "BUTTON"; })[0] || f[0], "bk-flash");
    }
    all("p,div").forEach(function(e){ if(!e.children.length || e.children.length < 3) if(!e.closest(".bk-q,.bk-flash,.pager,footer") && /^(Score: )?\d+ (of|\/) \d+ correct/.test(txt(e)) && txt(e).length < 60 && !e.querySelector("button,p,div")) cls(e, "bk-score"); });
    /* tables of four or more columns, or three with long entries: on a phone each row becomes a short labelled list (book_look.css) */
    all(".tbl table:not(.bk-stack,.bk-stack-s,.steps,.lo)").forEach(function(t){
      var h = t.tHead && t.tHead.rows.length === 1 && t.tHead.rows[0].cells;
      if(!h || h.length < 3 || t.closest(".qf,.bk-q") || t.querySelector("thead [colspan],[rowspan]")) return;
      cls(t, h.length > 3 || all("td", t).some(function(c){ return txt(c).length > 70; }) ? "bk-stack" : "bk-stack-s");   /* -s: only on the narrowest phones */
      Array.prototype.forEach.call(t.tBodies, function(b){ Array.prototype.forEach.call(b.rows, function(r){
        var i = 0;   /* a merged cell gets the names of all its columns */
        Array.prototype.forEach.call(r.cells, function(c){ var to = i + c.colSpan, l = Array.prototype.slice.call(h, i, to).map(txt).filter(Boolean); if(i && l.length) c.setAttribute("data-l", l.join(", ")); i = to; });
      }); });
    });
    all("dl").forEach(function(d){ if(d.querySelectorAll("dt").length > 8 && !d.closest(".box")) cls(d, "bk-gloss"); });
  }
  var obs = new MutationObserver(run);
  function arrows(){   /* the same arrows in every chapter, on the start page too */
    document.querySelectorAll(".pager a > :first-child").forEach(function(e){
      var t = e.textContent.trim(); if(!e.children.length && /^(Previous|Next)$/.test(t)) e.textContent = t === "Next" ? "Next \u203a" : "\u2039 Previous";
      var x = e.nextSibling, y = x && x.textContent.replace(/^\s*[\u2190\u2039]\s*|\s*[\u2192\u203a]\s*$/g, "");   /* one arrow for each link */
      if(x && !(x.children && x.children.length) && y !== x.textContent) x.textContent = y;
    });
    document.querySelectorAll(".pager > a").forEach(function(a){   /* links that are only a title and an arrow get the same label line */
      var t = a.textContent.trim(), m = !a.children.length && (/^([\u2190\u2039])\s*(.+)$/.exec(t) || /^(.+?)\s*([\u2192\u203a])$/.exec(t)); if(!m) return;
      var back = /^[\u2190\u2039]$/.test(m[1]), s = document.createElement("small"); s.textContent = back ? "\u2039 Previous" : "Next \u203a";
      a.textContent = back ? m[2] : m[1]; a.insertBefore(s, a.firstChild);
    });
    /* a chevron in place of an arrow at the start or end of a button or link. Arrows inside the text of the chapter stay. */
    document.querySelectorAll("button,a[href]").forEach(function(b){
      if(!/^\s*\u2190|\u2192\s*$/.test(b.textContent) && !b.querySelector("small,span")) return;
      var w = document.createTreeWalker(b, NodeFilter.SHOW_TEXT), t, s;
      while((t = w.nextNode())){
        s = t.data.replace(/^(\s*)\u2190(?=\s)/, "$1\u2039").replace(/(\s)\u2192(\s*)$/, "$1\u203a$2");
        if(s !== t.data) t.data = s;
      }
    });
  }
  /* a number stays on the same line as its unit ("2 mmol/L"), and in a heading "12-Lead" stays whole. Only what is shown changes, not the chapter's text. */
  var UNIT = /(\d) (?=(?:mg|mcg|g|kg|mL|dL|L|mmol|µmol|umol|nmol|pmol|mEq|units?|mmHg|cm|mm|kPa|kcal|lb|°C|h|min|bpm|IU|gtt)(?![A-Za-z]))/g;
  function together(){
    var w = document.createTreeWalker(main, NodeFilter.SHOW_TEXT), t, p, s;
    while((t = w.nextNode())){
      if(t.data.indexOf(" ") < 0 || !/\d /.test(t.data)) continue;
      p = t.parentElement; if(!p || p.closest("script,style,textarea,select,table:has(tr>:nth-child(3)):not(.bk-stack,.bk-stack-s,.steps,.sk-steps,.lo)")) continue;
      s = t.data.replace(UNIT, "$1\u00a0"); if(s !== t.data) t.data = s;
    }
    /* a range stays whole too: "135\u2013145" */
    var some = [], R = /\d+(?:[.,]\d+)*(?:[\u2013-]\d+(?:[.,]\d+)*)+/;
    if(!/ref/i.test(location.hash)){
      w = document.createTreeWalker(main, NodeFilter.SHOW_TEXT);
      while((t = w.nextNode())) if(R.test(t.data) && (p = t.parentElement) && !p.closest("script,style,textarea,select,a,.bk-nb,svg")) some.push(t);
      some.forEach(function(k){
        var m, e;
        while(k && (m = R.exec(k.data))){
          k = k.splitText(m.index); t = k.data.length > m[0].length ? k.splitText(m[0].length) : null;
          e = document.createElement("span"); e.className = "bk-nb"; k.replaceWith(e); e.appendChild(k); k = t;
        }
      });
    }
    all("h1,h2,h3,h4").forEach(function(h){
      if(!/\d-[A-Za-z]/.test(h.textContent) || h.querySelector(".bk-nb")) return;
      var x = document.createTreeWalker(h, NodeFilter.SHOW_TEXT), k, m, s;
      while((k = x.nextNode())) if((m = /\d+-[A-Za-z]+/.exec(k.data))){ k = k.splitText(m.index); k.splitText(m[0].length); s = document.createElement("span"); s.className = "bk-nb"; k.replaceWith(s); s.appendChild(k); return; }
    });
  }
  function run(){ obs.disconnect(); arrows(); try { mark(); together(); } catch(e){ if(window.console) console.error(e); } finally { obs.observe(main, {childList: true, subtree: true}); } }
  window.addEventListener("hashchange", function(){ setTimeout(run, 0); }); window.addEventListener("load", function(){ setTimeout(arrows, 0); });
  run();
})();

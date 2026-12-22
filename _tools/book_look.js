/* Textbook look (optimize_site.py, _tools/book_look.js): every chapter was built with its own page code, so this marks the same
   parts (title, headings, callouts, questions, glossary) with the same names and book_look.css styles them once. It changes no wording. */
(function(){
  "use strict";
  var main = document.querySelector("main"); if(!main) return;
  var M = {}; try { M = JSON.parse(document.getElementById("data").textContent).meta || {}; } catch(e){}
  var KICK = "Chapter " + M.chapter + " · " + M.title;
  var LAB = /^\s*(?:(?:Patient Education|Clinical Safety|Going Deeper|Canadian Context|Lifespan Considerations|Scope in Practice|Medications|Practice Story|Clinical Judgment)(?:\s*[·:(]?\s*RN required[,;·]?\s*PN optional\)?)?|Advanced(?:\s*[·:(—-]\s*optional for PN students\)?)?|RN only(?:\s*[·:(—-]\s*not required for PN students\)?)?)(?=\s*(?:[·:—–]|$))/i;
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
  function mark(){
    var open = main.querySelector(".osn-open");
    if(open){ for(var o = open; o && o !== main; o = o.parentElement) cls(o, "bk-wrap"); return; }
    all("input[type=radio],input[type=checkbox],.q button.opt").forEach(function(i){   /* Chapter 36 uses buttons; .qf is question_formats.js */
      var q = i.closest(".qcard,.q,.qblock") || i.closest("fieldset"), l = i.closest("label,button");
      if(!q || i.closest(".qf")) return;
      cls(q, "bk-q"); if(l) cls(l, "bk-opt");
      for(var p = q.parentElement; p && p !== main; p = p.parentElement) cls(p, "bk-flat");
    });
    all("aside.box").forEach(callout);
    var hs = all("h1,h2,h3,h4,h5,h6").filter(function(h){ return !h.closest(".bk-box,.bk-q,footer,.pager,[data-osn-hid]"); });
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
    all("dl").forEach(function(d){ if(d.querySelectorAll("dt").length > 8 && !d.closest(".box")) cls(d, "bk-gloss"); });
  }
  var obs = new MutationObserver(run);
  function run(){ obs.disconnect(); try { mark(); } catch(e){ if(window.console) console.error(e); } finally { obs.observe(main, {childList: true, subtree: true}); } }
  window.addEventListener("hashchange", function(){ setTimeout(run, 0); });
  run();
})();

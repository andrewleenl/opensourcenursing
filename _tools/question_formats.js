/* Question formats beyond multiple choice and select-all: calc (typed number), order, matrix and bowtie.
   Every chapter has its own page code, which only knows options A to F. A question with a "type" therefore reaches that code as
   a two-way question, right (option a) or wrong (option b), so scores, progress and "Try again" keep working. This script hides
   those options, shows the real question, marks it, and passes the result on.
   Data: type; key; and opts (order), rows + cols (matrix), groups [{label, opts, key}] (bowtie) or unit + tol (calc);
   answer is the key in words. The PDF prints the same fields (_tools/medsurg_pdf/build_medsurg_pdf.py). */
(function(){
  "use strict";
  var main = document.querySelector("main"), D; if(!main) return;
  try { D = JSON.parse(document.getElementById("data").textContent); } catch(e){ return; }
  var Q = {}, AZ = "abcdefghij"; (D.questions || []).forEach(function(q){ if(q.type) Q[q.id] = q; });
  if(!Object.keys(Q).length) return;
  var KEY = "osn-qf-" + (D.meta && D.meta.store || location.pathname), S = {}, busy = false;
  try { S = JSON.parse(localStorage.getItem(KEY)) || {}; } catch(e){}
  function save(){ try { localStorage.setItem(KEY, JSON.stringify(S)); } catch(e){} }
  function el(t, a, h){ var e = document.createElement(t); for(var k in a || {}) e.setAttribute(k, a[k]); if(h != null) e.innerHTML = h; return e; }
  function arr(l){ return Array.prototype.slice.call(l); }
  function plain(h){ return el("div", null, h).textContent; }
  function natives(card){ return arr(card.querySelectorAll(".bk-opt")).filter(function(o){ return !o.closest(".qf"); }); }
  function button(card, re){ return arr(card.querySelectorAll("button")).filter(function(b){ return !b.closest(".qf") && !b.classList.contains("bk-opt") && re.test(b.textContent); })[0]; }
  function idOf(card){
    var i = natives(card)[0], n = i && i.querySelector("input"), s = [card.id, card.getAttribute("data-q"), card.getAttribute("data-qid"), n && n.name, n && n.id, i && i.getAttribute("data-q"), i && i.id];
    for(var k = 0; k < s.length; k++){ var m = /(?:^|[^a-z])(q\d+)(?!\d)/i.exec(s[k] || ""); if(m) return m[1]; }
  }
  function cardOf(id){ return arr(main.querySelectorAll(".bk-q")).filter(function(c){ return (c.getAttribute("data-qf") || idOf(c)) === id; })[0]; }

  function select(n, label){ var s = el("select", {"aria-label": label}); s.appendChild(el("option", {value: ""}, "–")); for(var i = 0; i < n; i++) s.appendChild(el("option", {value: i}, String(i + 1))); return s; }
  function build(q){
    var w = el("div", {"class": "qf", role: "group", "aria-label": "Your answer"}), nm = "qf-" + q.id;
    if(q.type === "calc"){
      var l = el("label", {"class": "qf-num"}, "Your answer"); l.appendChild(el("input", {type: "text", inputmode: "decimal", autocomplete: "off"})); l.appendChild(el("span", null, q.unit)); w.appendChild(l);
    } else if(q.type === "order"){
      w.appendChild(el("p", {"class": "qf-hint"}, "Choose the place of each step, from 1 to " + q.opts.length + "."));
      q.opts.forEach(function(o, i){ var L = AZ[i].toUpperCase(), r = el("div", {"class": "qf-row"}); r.appendChild(select(q.opts.length, "Place of step " + L + ": " + plain(o))); r.appendChild(el("b", null, L + ".")); r.appendChild(el("span", null, o)); w.appendChild(r); });
    } else if(q.type === "matrix"){
      w.appendChild(el("p", {"class": "qf-hint"}, "Choose one answer for each row."));
      var t = '<table class="qf-tab"><thead><tr><th scope="col"><span>Row</span></th>' + q.cols.map(function(c){ return '<th scope="col">' + c + "</th>"; }).join("") + "</tr></thead><tbody>";
      q.rows.forEach(function(r, i){ t += '<tr><th scope="row">' + (i + 1) + ". " + r + "</th>" + q.cols.map(function(c, j){
        return '<td><label><input type="radio" name="' + nm + "-" + i + '" value="' + j + '" aria-label="' + plain("Row " + (i + 1) + ": " + c).replace(/"/g, "&quot;") + '"><span>' + c + "</span></label></td>"; }).join("") + "</tr>"; });
      w.appendChild(el("div", null, t + "</tbody></table>"));
    } else {
      var b = el("div", {"class": "qf-bow"});
      q.groups.forEach(function(g, i){
        var f = el("fieldset"); f.appendChild(el("legend", null, g.label + " (choose " + (g.key.length > 1 ? "two" : "one") + ")"));
        g.opts.forEach(function(o, j){ f.appendChild(el("label", {"class": "qf-pick"}, '<input type="' + (g.key.length > 1 ? "checkbox" : "radio") + '" name="' + nm + "-" + i + '" value="' + AZ[j] + '"><b>' + AZ[j].toUpperCase() + ".</b><span>" + o + "</span>")); });
        b.appendChild(f);
      });
      w.appendChild(b);
    }
    var msg = el("p", {"class": "qf-msg", role: "status"}); w.appendChild(msg);
    /* keep the chapter's own click and change handlers away from these controls */
    ["click", "change", "input", "keyup"].forEach(function(e){ w.addEventListener(e, function(ev){ ev.stopPropagation(); }); });
    w.addEventListener("input", function(){ msg.textContent = ""; });
    w.addEventListener("keydown", function(ev){ ev.stopPropagation(); if(ev.key === "Enter" && q.type === "calc"){ ev.preventDefault(); check(q.id); } });
    return w;
  }
  function read(q, w){
    if(q.type === "calc"){ var v = w.querySelector("input").value.trim().replace(/[\s\u00a0,]+/g, ""); return /^\d*\.?\d+$/.test(v) ? v : null; }
    if(q.type === "order"){ var o = [], full = true; arr(w.querySelectorAll("select")).forEach(function(s, i){ if(s.value === "" || o[+s.value]) full = false; else o[+s.value] = AZ[i]; }); return full ? o : null; }
    if(q.type === "matrix"){ var m = q.rows.map(function(_, i){ var c = w.querySelector('input[name="qf-' + q.id + "-" + i + '"]:checked'); return c ? +c.value : null; }); return m.indexOf(null) < 0 ? m : null; }
    var g = q.groups.map(function(_, i){ return arr(w.querySelectorAll('input[name="qf-' + q.id + "-" + i + '"]:checked')).map(function(c){ return c.value; }); });
    return g.every(function(x, i){ return x.length === q.groups[i].key.length; }) ? g : null;
  }
  var NAME = {calc: "Calculation", order: "Put in order", matrix: "Matrix", bowtie: "Bow-tie"};
  var MISS = {calc: "Type a number first.", order: "Give every step a different place first.", matrix: "Choose one answer in every row first.", bowtie: "Choose two actions, one condition and two things to monitor first."};
  function right(q, g){
    if(q.type === "calc") return Math.abs(parseFloat(g) - parseFloat(q.key)) <= (q.tol || 0) + 1e-9;
    if(q.type === "bowtie") return q.groups.every(function(x, i){ return x.key.slice().sort().join() === g[i].slice().sort().join(); });
    return q.key.join() === g.join();
  }
  function tone(e, ok){ e.classList.add(ok ? "qf-good" : "qf-bad"); }
  function fill(q, w, g){
    function mark(e, ok, say){ tone(e, ok); if(say) e.appendChild(el("span", {"class": "qf-say"}, say)); }
    if(q.type === "calc"){ var n = w.querySelector("input"); if(g){ n.value = g; tone(n, right(q, g)); } }
    else if(q.type === "order") arr(w.querySelectorAll(".qf-row")).forEach(function(r, i){ var s = r.querySelector("select"), k = q.key.indexOf(AZ[i]); if(g){ s.value = String(g.indexOf(AZ[i])); tone(s, g[k] === AZ[i]); if(g[k] !== AZ[i]) r.appendChild(el("span", {"class": "qf-say"}, "Place " + (k + 1))); } });
    else if(q.type === "matrix") q.rows.forEach(function(_, i){ arr(w.querySelectorAll('input[name="qf-' + q.id + "-" + i + '"]')).forEach(function(r, j){ r.checked = !!g && g[i] === j; if(j === q.key[i]) mark(r.closest("label"), true); else if(r.checked) mark(r.closest("label"), false); }); });
    else q.groups.forEach(function(x, i){ arr(w.querySelectorAll('input[name="qf-' + q.id + "-" + i + '"]')).forEach(function(r){ r.checked = !!g && g[i].indexOf(r.value) > -1; if(x.key.indexOf(r.value) > -1) mark(r.closest("label"), true, "Correct"); else if(r.checked) mark(r.closest("label"), false, "Not correct"); }); });
    arr(w.querySelectorAll("input,select")).forEach(function(x){ x.disabled = true; });
  }
  /* "Answer: A" in the chapter's own feedback becomes the answer in words */
  function verdict(q, card, w){
    var t = document.createTreeWalker(card, NodeFilter.SHOW_TEXT), n, re = /((?:the )?(?:correct )?answers?(?: is|:|s:)?\s*)([A-F](?:, [A-F])*)?\.?\s*$/i, hit = null;
    while((n = t.nextNode())){
      if(w.contains(n) || n.parentElement.closest("button,legend")) continue;
      if(hit){ var m2 = /^\s*[A-F]\.?\s*$/.exec(n.data); if(m2) n.data = q.answer + "."; hit = null; if(m2) return; }
      var m = re.exec(n.data); if(!m || !/(is|:)\s*$/i.test(m[1])) continue;
      if(m[2]){ n.data = n.data.slice(0, m.index) + m[1] + q.answer + "."; return; }
      hit = n;
    }
    var v = card.querySelector(".verdict,.fb");
    if(v && !w.contains(v) && !v.querySelector(".qf-ans")) v.insertAdjacentHTML(v.classList.contains("verdict") ? "beforeend" : "afterend", ' <span class="qf-ans">Answer: ' + q.answer + ".</span>");
  }
  function done(card){ return natives(card).some(function(o){ var li = o.closest("li"); return /\b(correct|right)\b/.test(o.className + " " + (li ? li.className : "")); }); }
  function dress(card){
    var id = card.getAttribute("data-qf") || idOf(card), q = Q[id]; if(!q) return;
    var nat = natives(card); if(!nat.length) return;
    var state = done(card) ? "done" : "open", w = card.querySelector(".qf");
    if(w && w.getAttribute("data-state") === state) return;
    if(w){ w.remove(); if(state === "open"){ delete S[id]; save(); } }
    card.setAttribute("data-qf", id);
    nat.forEach(function(o){ (o.closest("li") || o).classList.add("qf-native"); });
    var tw = document.createTreeWalker(card, NodeFilter.SHOW_TEXT), n;      /* the card's own label for the format */
    while((n = tw.nextNode())) if(n.data.length < 90 && !n.parentElement.closest(".qf-native,button")) n.data = n.data.replace(/\b(multiple[- ]choice|single answer|(choose|select) one( answer)?|one answer)\b/i, NAME[q.type]);
    w = build(q); w.setAttribute("data-state", state);
    var at = nat[0].closest("ul,ol"); if(!at || !card.contains(at)) at = nat[0];
    while(at.parentElement !== card && at.parentElement.tagName !== "FIELDSET" && at.parentElement.children.length === natives(card).length) at = at.parentElement;
    at.parentNode.insertBefore(w, at);
    var c = button(card, /check answer/i); if(c && state === "open") c.disabled = false;
    if(state === "done"){ fill(q, w, S[id]); verdict(q, card, w); }
  }
  function check(id){
    var card = cardOf(id), q = Q[id], w = card && card.querySelector(".qf"); if(!w || w.getAttribute("data-state") === "done") return;
    var g = read(q, w);
    if(g === null){ w.querySelector(".qf-msg").textContent = MISS[q.type]; return; }
    S[id] = g; save();
    var pick = right(q, g) ? 0 : 1, o = natives(card)[pick], inp = o.querySelector("input");
    obs.disconnect(); w.remove();                           /* the chapter's code must only see its own options */
    if(inp){ if(!inp.checked) inp.click(); } else o.click();
    var again = function(){ var c = cardOf(id) || card, b = button(c, /check answer/i); if(b){ busy = true; b.disabled = false; b.click(); busy = false; } setTimeout(run, 0); };
    setTimeout(again, 0);
  }
  main.addEventListener("click", function(e){
    if(busy) return;
    var b = e.target.closest && e.target.closest("button"); if(!b || b.closest(".qf") || b.classList.contains("bk-opt")) return;
    var card = b.closest(".bk-q"), id = card && (card.getAttribute("data-qf") || idOf(card)); if(!id || !Q[id]) return;
    if(!/check answer/i.test(b.textContent)){               /* Try again: the chapter's code must not meet these controls */
      var w = card.querySelector(".qf"); if(w){ obs.disconnect(); w.remove(); delete S[id]; save(); setTimeout(run, 0); }
      return;
    }
    e.preventDefault(); e.stopImmediatePropagation(); check(id);
  }, true);
  var obs = new MutationObserver(run);
  function run(){ obs.disconnect(); try { arr(main.querySelectorAll(".bk-q")).forEach(dress); } catch(e){ if(window.console) console.error(e); } finally { obs.observe(main, {childList: true, subtree: true, attributes: true, attributeFilter: ["class"]}); } }
  window.addEventListener("hashchange", function(){ setTimeout(run, 0); });
  run();
})();

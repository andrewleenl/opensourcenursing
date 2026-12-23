/* Text around the figures (optimize_site.py, _tools/book_flow.js): the way a printed textbook sets them.
   Each page is measured as it stands on the reader's screen, and every figure gets the best of four places:
     side  text flows beside it, on the right of the column
     row   two or three figures that follow each other stand in one row, at one height
     cap   there is no text to go beside it, so its own caption does
     full  a picture with small lettering, or a very wide one, keeps the whole column
   A figure moves up past the paragraphs that lead to it when that puts text beside it, never out of its section and
   never past another figure. On a phone everything is one column. "Enlarge" opens the picture at full size.
   MIN gives the narrowest width, in pixels, at which the lettering of a picture can be read
   (_tools/skills_pdf/web_min_width.json): no figure is set narrower than that where the column allows it.
   Names in WIDE and LARGE come from _tools/<book>_pdf/wide_figures.json and large_figures.json. No wording is changed. */
(function(){
  "use strict";
  var WIDE = /*WIDE*/[], LARGE = /*LARGE*/[], MIN = /*MIN*/{};
  var main = document.querySelector("main"); if(!main) return;
  var NARROW = 540, TALL = 430, GAP = 28, WIDEST = 2.6, log = [], last = 0;

  function name(f){ var i = f.querySelector("img"); return i ? (i.getAttribute("src") || "").split("/").pop() : ""; }
  function ratio(f){ var i = f.querySelector("img"), w = +i.getAttribute("width"), h = +i.getAttribute("height"); return w && h ? w / h : i.naturalWidth / i.naturalHeight || 1.4; }
  function has(list, f){ return list.indexOf(name(f)) >= 0; }
  function need(f){ return Math.min(MIN[name(f)] || 0, f.parentNode.clientWidth || 0); }
  function box(e){ return e.getBoundingClientRect(); }
  function add(e, c){ if(!e.classList.contains(c)){ e.classList.add(c); log.push(function(){ e.classList.remove(c); }); } }
  function width(f, v){ f.style.setProperty("--fw", v); log.push(function(){ f.style.removeProperty("--fw"); }); }
  function put(f, before){            /* move a figure up, and remember where it came from */
    var mark = document.createComment("figure"); f.parentNode.insertBefore(mark, f); f.parentNode.insertBefore(f, before);
    log.push(function(){ if(mark.parentNode) mark.parentNode.replaceChild(f, mark); });
  }
  function back(to){ while(log.length > to) log.pop()(); }
  function mode(f, m){ f.setAttribute("data-fl", m); }

  function isFig(e){ return !!e && e.tagName === "FIGURE" && !!e.querySelector("img"); }
  function isHead(e){ return /^H[1-6]$/.test(e.tagName); }
  function isText(e){ return /^(P|UL|OL|DL|H[2-6]|BLOCKQUOTE)$/.test(e.tagName) && !/\b(formula|docnote|sbar|content-note|bk-gloss)\b/.test(e.className); }
  function mayNarrow(e){              /* boxes, short notes and small tables may stand beside a figure, if they end with it */
    if(e.classList.contains("tbl")){
      var t = e.querySelector("table"), r = t && t.rows[0];
      return !!r && r.cells.length <= 3 && !t.classList.contains("steps") && !t.classList.contains("lo");
    }
    return /^(ASIDE|DL|P|UL)$/.test(e.tagName) || /\b(docnote|sbar|formula)\b/.test(e.className);
  }

  /* Float a figure where it stands. Returns the blank space it leaves below the text beside it, in pixels.
     own: only text of the section that the figure is in. */
  function side(f, size, own){
    var W = f.parentNode.clientWidth, r = ratio(f);
    var w = r >= 1.15 ? .46 * W : Math.max(.29 * W, Math.min(.44 * W, TALL * r));
    w = Math.min(.53 * W, Math.max(has(LARGE, f) ? .5 * W : 0, w * size, need(f)));
    add(f, "bk-side"); width(f, (100 * w / W).toFixed(2) + "%");
    var F = box(f), end = F.top, e = f.nextElementSibling, seen = [], b, late;
    while(e){
      if(isFig(e) || e.classList.contains("fig-row") || e.classList.contains("bk-row") || e.classList.contains("pager")) { add(e, "bk-clear"); break; }
      if(!isText(e)){
        b = false;
        if(mayNarrow(e)){
          var n = log.length; add(e, "bk-beside"); b = box(e);
          if(b.top < F.bottom - 60 && b.bottom < F.bottom + 100 && e.scrollWidth <= e.clientWidth + 1) { end = b.bottom; seen.push(e); e = e.nextElementSibling; continue; }
          if(b.top >= F.bottom - 1){ end = F.bottom; back(n); break; }
          back(n);
        }
        add(e, "bk-clear");
        break;
      }
      b = box(e);
      if(b.top >= F.bottom - 1){ end = F.bottom; break; }
      if(isHead(e) && own){ add(e, "bk-clear"); break; }
      if(isHead(e) && b.top > F.bottom - 84){ add(e, "bk-clear"); break; }     /* a heading with only a line of text beside the figure */
      seen.push(e); end = b.bottom;
      if(end >= F.bottom) break;
      e = e.nextElementSibling;
    }
    if(e && e.classList.contains("bk-clear")) while(seen.length && isHead(seen[seen.length - 1])){       /* a heading stays with what it heads */
      add(late = seen.pop(), "bk-clear"); end = seen.length ? box(seen[seen.length - 1]).bottom : F.top;
    }
    return seen.length ? Math.max(0, F.bottom - end) : F.height;
  }
  function good(f, blank){ return blank <= Math.max(60, .17 * box(f).height); }
  var SIZES = [1, .86, 1.14];          /* the usual width first, then a little smaller or larger if that fits the text better */
  function fits(f, own, ok){
    var n = log.length;
    for(var i = 0; i < SIZES.length; i++){ if(good(f, side(f, SIZES[i], own)) && (!ok || ok())) return true; back(n); }
    return false;
  }
  function down(f, own){ if(!fits(f, own)) return false; mode(f, "side"); return true; }
  function up(f){
    var n = log.length, e = f, k;
    for(k = 0; k < 5; k++){
      e = e.previousElementSibling;
      if(!e || !isText(e) || e.classList.contains("bk-clear")) break;
      put(f, e);
      if(fits(f, false, function(){ return Math.abs(box(f).top - box(e).top) < 60; })){ mode(f, "up"); return true; }
      back(n);
      if(isHead(e)) break;            /* beside the heading of its own section, but no higher */
    }
    return false;
  }
  /* text of its own section first: below it, then above it; the next section only after that */
  function beside(f){ return down(f, true) || up(f) || down(f, false); }
  function cap(f){
    var W = f.parentNode.clientWidth, r = ratio(f);
    if(r > 1.9){ mode(f, "full"); return; }
    add(f, "bk-cap"); width(f, (100 * Math.max(need(f) / W, Math.min(.58, TALL * r / W))).toFixed(2) + "%"); mode(f, "cap");
  }
  function full(f){                   /* the whole column; a tall picture may be higher than usual if its lettering needs it */
    var im = f.querySelector("img"), n = need(f), r = ratio(f), rem = parseFloat(getComputedStyle(document.documentElement).fontSize) || 16;
    mode(f, "full");
    if(n && 36 * rem * r < n){ im.style.maxHeight = Math.min(900, Math.ceil(n / r)) + "px"; log.push(function(){ im.style.maxHeight = ""; }); }
  }
  function shares(figs){ var rs = figs.map(ratio), all = rs.reduce(function(a, b){ return a + b; }, 0); return rs.map(function(r){ return Math.max(r, .56 * all / figs.length); }); }
  function readable(figs){            /* does every picture of this row get the width that its lettering needs? */
    var rs = shares(figs), sum = rs.reduce(function(a, b){ return a + b; }, 0), gaps = GAP * (figs.length - 1), W = Math.min(figs[0].parentNode.clientWidth, 400 * sum + gaps) - gaps;
    return figs.every(function(f, i){ return W * rs[i] / sum >= need(f) - 1; });
  }
  function row(figs){
    var W = figs[0].parentNode.clientWidth, d = document.createElement("div"), sum = 0, p = figs[0].parentNode;
    var rs = figs.map(ratio), all = rs.reduce(function(a, b){ return a + b; }, 0);
    rs = rs.map(function(r){ return Math.max(r, .56 * all / figs.length); });
    sum = rs.reduce(function(a, b){ return a + b; }, 0);
    d.className = "bk-row"; p.insertBefore(d, figs[0]);
    d.style.maxWidth = Math.round(Math.min(W, 400 * sum + GAP * (figs.length - 1))) + "px";
    figs.forEach(function(f, i){ d.appendChild(f); f.style.setProperty("--fg", rs[i].toFixed(3)); mode(f, "row"); });
    log.push(function(){ figs.forEach(function(f){ if(d.parentNode) d.parentNode.insertBefore(f, d); f.style.removeProperty("--fg"); }); d.remove(); });
  }
  function rows(figs){
    var n = figs.length, W = n && figs[0].parentNode.clientWidth;
    if(!n) return;
    if(n === 1){ if(!beside(figs[0])) cap(figs[0]); return; }
    var three = n === 3 || n >= 5;
    if(three){
      var r3 = figs.slice(0, 3).map(ratio), s = r3[0] + r3[1] + r3[2];
      three = s <= 4.3 && Math.min.apply(null, r3) * (W - 2 * GAP) / s >= 165;
    }
    var k = three && readable(figs.slice(0, 3)) ? 3 : 2;
    if(k === 2 && !readable(figs.slice(0, 2))){ if(!beside(figs[0])) cap(figs[0]); rows(figs.slice(1)); return; }
    row(figs.slice(0, k)); rows(figs.slice(k));
  }
  function solve(run){
    var n = log.length;
    if(run.length === 1){ rows(run); return; }
    var a = up(run[0]), z = down(run[run.length - 1]), left = run.length - (a ? 1 : 0) - (z ? 1 : 0);
    if(left === 1){             /* one would be left alone: keep it with a neighbour instead */
      back(n); a = run.length > 2 && up(run[0]);
      z = !a && run.length > 2 && down(run[run.length - 1]);
    }
    rows(run.slice(a ? 1 : 0, run.length - (z ? 1 : 0)));
  }
  function whole(f){ return has(WIDE, f) || ratio(f) > WIDEST || need(f) > .6 * f.parentNode.clientWidth; }
  function lay(){
    var figs = Array.prototype.slice.call(main.querySelectorAll("figure.fig")).filter(isFig);
    if(!figs.length || figs.every(function(f){ return f.hasAttribute("data-fl"); }) && main.clientWidth === last) return;
    back(0); last = main.clientWidth;
    figs.forEach(function(f){ enlarge(f); f.removeAttribute("data-fl"); });
    var run = [];
    figs.forEach(function(f, i){
      var p = f.parentNode, plain = !p.classList.contains("fig-row") && p.clientWidth >= NARROW && !f.closest(".bk-q");
      if(!plain){ mode(f, "as-is"); return; }
      if(whole(f)){ full(f); return; }
      run.push(f);
      if(f.nextElementSibling === figs[i + 1] && figs[i + 1] && !whole(figs[i + 1])) return;
      solve(run); run = [];
    });
  }

  /* Enlarge */
  var dlg;
  function open(f){
    var im = f.querySelector("img"), c = f.querySelector("figcaption");
    if(!dlg){
      dlg = document.createElement("dialog"); dlg.className = "bk-dialog";
      dlg.innerHTML = '<form method="dialog"><button class="bk-close">Close</button></form><div class="bk-big"></div><div class="bk-bigcap"></div>';
      document.body.appendChild(dlg);
      dlg.addEventListener("click", function(e){ if(e.target === dlg) dlg.close(); });
    }
    var big = document.createElement("img"); big.src = im.src; big.alt = im.alt; big.width = im.getAttribute("width"); big.height = im.getAttribute("height");
    dlg.children[1].replaceChildren(big);
    dlg.children[2].innerHTML = c ? c.innerHTML : "";
    dlg.setAttribute("aria-label", title(f)); dlg.showModal();
  }
  function title(f){ var m = /Figure\s+\d+\.\d+/.exec(f.textContent); return m ? m[0] : "Figure"; }
  function enlarge(f){
    var im = f.querySelector("img");
    if(f.querySelector(".bk-zoom") || im.closest("button,a")) return;
    var s = document.createElement("span"), b = document.createElement("button");
    s.className = "bk-pic"; im.parentNode.insertBefore(s, im); s.appendChild(im);
    /* the size the picture will have, so that it holds its place before it arrives and the text below does not jump */
    var iw = +im.getAttribute("width"), ih = +im.getAttribute("height");
    if(iw && ih){ s.style.setProperty("--iw", iw + "px"); s.style.setProperty("--ir", (iw / ih).toFixed(4)); var mh = getComputedStyle(im).maxHeight; if(/px$/.test(mh)) s.style.setProperty("--mh", mh); im.setAttribute("data-size", ""); }
    b.type = "button"; b.className = "bk-zoom"; b.textContent = "Enlarge"; b.setAttribute("aria-label", "Enlarge " + title(f));
    b.addEventListener("click", function(){ open(f); }); im.addEventListener("click", function(){ open(f); });
    s.appendChild(b);
  }

  var obs = new MutationObserver(run), wait;
  function run(){
    obs.disconnect();
    try { lay(); } catch(e){ if(window.console) console.error(e); } finally { obs.observe(main, {childList: true, subtree: true}); }
  }
  function again(){ if(main.clientWidth !== last || again.force){ again.force = false; last = -1; run(); } }
  window.addEventListener("resize", function(){ clearTimeout(wait); wait = setTimeout(again, 120); });
  if(document.fonts && document.fonts.ready) document.fonts.ready.then(function(){ again.force = true; again(); });
  run();
})();

"""The question formats of Clinical Nursing Skills: how each one is checked, printed and shown on the page.

Every question has id, tag ("Core" or "RN"), level, skill (a list such as ["5.3"]), stem and rat (the rationale).
Optional: data, HTML shown above the stem (a small table of trends, for example). The rest depends on "type":

  mc      (the default)  opts, ans ["b"], multi False
  sata    select all     opts, ans ["a", "d"], multi True
  calc    a number       ans ["75"], unit "mL/h", tol 0 (how far off still counts)
  order   put in order   opts as shown (shuffled), ans the letters in the right order ["c", "a", "d", "b"]
  matrix  one per row    rows ["...", "..."], cols ["Expected", "Report now"], ans [1, 0] (column number per row, from 0)
  cloze   drop-downs     text "Give [[1]] first because [[2]]", drops [["x", "y"], ["p", "q", "r"]], ans [0, 2]
  bowtie  three lists    groups [{"label": "...", "opts": [...], "ans": ["a", "c"]}, ...]: actions, condition, what to monitor
"""
import re

NAMES = {"mc": "Multiple choice", "sata": "Select all that apply", "calc": "Calculation", "order": "Put in order",
         "matrix": "Matrix", "cloze": "Drop-down", "bowtie": "Bow-tie"}
AZ = "abcdefghij"

def kind(q): return q.get("type") or ("sata" if q.get("multi") else "mc")
def label(chapter, q): return "Q%d-%02d" % (int(chapter), q["n"])
def bare(h): return re.sub(r"<[^>]+>", "", h)

def answer(q):
    """The answer in words, for the verdict and the answer appendix."""
    k = kind(q)
    if k in ("mc", "sata"): return ", ".join(x.upper() for x in q["ans"])
    if k == "calc": return q["ans"][0] + " " + q["unit"]
    if k == "order": return ", ".join(x.upper() for x in q["ans"])
    if k == "matrix": return "; ".join(f"{i}, {bare(q['cols'][a])}" for i, a in enumerate(q["ans"], 1))
    if k == "cloze": return "; ".join(f"blank {i}, {bare(q['drops'][i - 1][a])}" for i, a in enumerate(q["ans"], 1))
    return "; ".join(g["label"] + ": " + ", ".join(x.upper() for x in g["ans"]) for g in q["groups"])

def key(q):
    k = kind(q)
    if k in ("matrix", "cloze"): return [str(a) for a in q["ans"]]
    if k == "bowtie": return [f"{i}{a}" for i, g in enumerate(q["groups"]) for a in g["ans"]]
    return list(q["ans"])

def words(q):
    """Everything a student reads before answering."""
    t = [q.get("data", ""), q["stem"], q.get("text", "")] + q.get("opts", []) + q.get("rows", []) + q.get("cols", [])
    for d in q.get("drops", []): t += d
    for g in q.get("groups", []): t += [g["label"]] + g["opts"]
    return " ".join(t)

def prepare(q):
    """Fill in what the page code needs."""
    q = dict(q); q["type"] = kind(q); q["multi"] = q["type"] == "sata"; q["answer"] = answer(q); q["key"] = key(q)
    q.setdefault("opts", []); q["words"] = words(q) if q["type"] not in ("mc", "sata") else ""
    return q

def problems(q):
    k, out, i = kind(q), [], q.get("id", "?")
    if not q.get("skill"): out.append(f"{i}: no skill named")
    if q.get("tag") not in ("Core", "RN"): out.append(f"{i}: tag must be Core or RN")
    if not q.get("rat", "").strip(): out.append(f"{i}: no rationale")
    n = len(q.get("opts", []))
    if k in ("mc", "sata", "order"):
        if any(a not in AZ[:n] for a in q["ans"]): out.append(f"{i}: the answer is not one of the options")
        if len(set(q["opts"])) != n: out.append(f"{i}: two options are the same")
    if k == "mc" and (len(q["ans"]) != 1 or n != 4): out.append(f"{i}: multiple choice needs 4 options and 1 answer")
    if k == "sata" and (not 5 <= n <= 6 or not 2 <= len(q["ans"]) < n): out.append(f"{i}: select-all needs 5 or 6 options, and from 2 to all but one correct")
    if k == "order":
        if sorted(q["ans"]) != list(AZ[:n]): out.append(f"{i}: the order must use every option once")
        if q["ans"] == list(AZ[:n]): out.append(f"{i}: the steps are already in order")
    if k == "calc":
        try: float(q["ans"][0])
        except ValueError: out.append(f"{i}: the answer must be a number")
        if not q.get("unit"): out.append(f"{i}: calculation without a unit")
    if k == "matrix" and (len(q["ans"]) != len(q["rows"]) or max(q["ans"]) >= len(q["cols"]) or len(set(q["ans"])) < 2): out.append(f"{i}: matrix answers do not fit the rows and columns")
    if k == "cloze":
        if re.findall(r"\[\[(\d)\]\]", q["text"]) != [str(j) for j in range(1, len(q["drops"]) + 1)] or len(q["ans"]) != len(q["drops"]): out.append(f"{i}: blanks and drop-downs do not match")
        elif any(a >= len(d) for a, d in zip(q["ans"], q["drops"])): out.append(f"{i}: a drop-down answer is out of range")
    if k == "bowtie" and len(q["groups"]) != 3: out.append(f"{i}: a bow-tie has three lists")
    return out

def printed(q):
    """The question body for the PDF: everything between the stem and the answer line."""
    k = kind(q)
    def lst(opts): return '<ol class="opts" type="A">' + "".join(f'<li><span class="ol">{AZ[i].upper()}.</span> {o}</li>' for i, o in enumerate(opts)) + "</ol>"
    if k in ("mc", "sata"): return lst(q["opts"])
    if k == "order": return lst(q["opts"]) + '<p class="qwrite">Order: ' + " ".join(["____"] * len(q["opts"])) + "</p>"
    if k == "calc": return f'<p class="qwrite">Answer: ____________ {q["unit"]}</p>'
    if k == "matrix":
        return ('<table class="qmatrix"><thead><tr><th scope="col">Choose one for each row</th>' + "".join(f'<th scope="col">{c}</th>' for c in q["cols"]) + "</tr></thead><tbody>" +
                "".join(f'<tr><th scope="row">{i}. {r}</th>' + "<td>○</td>" * len(q["cols"]) + "</tr>" for i, r in enumerate(q["rows"], 1)) + "</tbody></table>")
    if k == "cloze":
        body = re.sub(r"\[\[(\d)\]\]", r"<strong>____ (\1)</strong>", q["text"])
        return f"<p>{body}</p>" + "".join(f'<p class="qwrite"><strong>Blank {i}:</strong> ' + " / ".join(d) + "</p>" for i, d in enumerate(q["drops"], 1))
    return "".join(f'<p class="qwrite"><strong>{g["label"]}</strong> (choose {len(g["ans"])})</p>' + lst(g["opts"]) for g in q["groups"])

CSS = """
.q .opt .num{font:inherit;width:8rem;height:2.6rem;padding:.3rem .6rem;border:2px solid var(--muted,#55616f);border-radius:6px;background:var(--surface,#fff);color:inherit}
.q select{font:inherit;margin:0 .25rem;max-width:100%;padding:.4rem .5rem;border:2px solid var(--muted,#55616f);border-radius:6px;background:var(--surface,#fff);color:inherit}
.q .opt.pick{display:flex;gap:.6rem;align-items:center}.q .opt.pick select{flex:none}
.q .qtab{width:100%;border-collapse:collapse;margin:.6rem 0}.q .qtab th,.q .qtab td{border:1px solid var(--line,#c9d1dc);padding:.45rem .5rem;text-align:center;vertical-align:middle}
.q .qtab th[scope=row]{text-align:left;font-weight:400}.q .qtab input{width:1.25rem;height:1.25rem}.q .qtab td label{display:contents;cursor:pointer}.q .qtab td label span{display:none}
@media screen and (max-width:46rem){html.bk main .q .qtab.qtab :is(tbody,tr,th[scope=row],td),html.bk main .q .qtab.qtab{display:block;width:auto;min-width:0;text-align:left}
html.bk main .q .qtab.qtab thead{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
html.bk main .q .qtab.qtab tbody tr{padding:.8rem 0 .5rem;border-bottom:1px solid var(--line)}html.bk main .q .qtab.qtab :is(th[scope=row],td){padding:0!important;border:0!important}
.q .qtab td label{display:flex;align-items:center;gap:.7rem;min-height:44px}.q .qtab td label span{display:inline}.q .qtab td input{flex:none;margin:0 0 0 .2rem}}
.q .cloze{line-height:2.4}.q .grp{margin:.8rem 0 0;padding:.4rem .8rem .8rem;border:1px solid var(--line,#c9d1dc);border-radius:8px}.q .grp legend{font-weight:700;padding:0 .3rem;font-size:1rem}
.q .good{outline:3px solid #2E7D4F;outline-offset:1px}.q .bad{outline:3px dashed #B3261E;outline-offset:1px}
.box-rn-focus{border-left-color:#5a4b81}
"""

# replaces qText, correct and qCard in the page code borrowed from the med-surg book
JS_TEXT = 'function qText(q){return (q.data||"")+" "+q.stem+" "+(q.words||q.opts.join(" "))+" "+q.rat;}'
JS_CORRECT = '''function correct(q,given){if(!given) return false; var k=q.key;
  if(q.type==="calc"){var v=parseFloat(String(given[0]).replace(/[,\\s]/g,"")); return !isNaN(v)&&Math.abs(v-parseFloat(k[0]))<=(q.tol||0)+1e-9;}
  if(q.type==="order"||q.type==="matrix"||q.type==="cloze") return given.join("|")===k.join("|");
  return given.slice().sort().join("|")===k.slice().sort().join("|");}'''
JS_CARD = '''var QNAME={mc:"Multiple choice",sata:"Select all that apply",calc:"Calculation",order:"Put in order",matrix:"Matrix",cloze:"Drop-down",bowtie:"Bow-tie"};
function qCard(q){
  var AZ="abcdefghij", T=q.type||"mc", box=el("div",{class:"q",id:"card-"+q.id}), name="Q"+M.chapter+"-"+(q.n<10?"0":"")+q.n;
  box.appendChild(el("div",{class:"q-meta"},'<span class="tag">'+name+'</span><span class="tag'+(q.tag==="RN"?" rn":"")+'">'+(q.tag==="RN"?"RN":"Core")+'</span><span class="tag">'+QNAME[T]+'</span><span class="tag">'+q.level+'</span>'));
  if(q.data) box.appendChild(el("div",{class:"q-data"},q.data));
  var fs=el("fieldset"); fs.appendChild(el("legend",null,q.stem)); box.appendChild(fs);
  function sel(list,lab){var s=el("select",{"aria-label":lab}); s.appendChild(el("option",{value:""},"Choose")); list.forEach(function(o){s.appendChild(el("option",{value:o[0]},o[1]));}); return s;}
  function choices(into,opts,type,nm,pre){opts.forEach(function(o,i){var L=AZ[i], lab=el("label",{class:"opt"}), inp=el("input",{type:type,name:nm,value:pre+L});
    lab.appendChild(inp); lab.appendChild(el("span",{class:"let"},L.toUpperCase()+".")); lab.appendChild(el("span",null,o)); into.appendChild(lab);});}
  if(T==="mc"||T==="sata") choices(fs,q.opts,T==="sata"?"checkbox":"radio","opt-"+q.id,"");
  else if(T==="calc"){var lb=el("label",{class:"opt"},"<span>Your answer</span>"); lb.appendChild(el("input",{class:"num",type:"text",inputmode:"decimal",autocomplete:"off"})); lb.appendChild(el("span",null,q.unit)); fs.appendChild(lb);}
  else if(T==="order"){fs.appendChild(el("p",{class:"small"},"Give each step its place in the order.")); q.opts.forEach(function(o,i){var d=el("div",{class:"opt pick"}), L=AZ[i].toUpperCase();
    d.appendChild(sel(q.opts.map(function(_,j){return [j,String(j+1)];}),"Place of step "+L)); d.appendChild(el("span",{class:"let"},L+".")); d.appendChild(el("span",null,o)); fs.appendChild(d);});}
  else if(T==="matrix"){var t='<table class="qtab"><thead><tr><th scope="col">Choose one for each row</th>'+q.cols.map(function(c){return '<th scope="col">'+c+'</th>';}).join("")+'</tr></thead><tbody>';
    q.rows.forEach(function(r,i){t+='<tr><th scope="row">'+(i+1)+'. '+r+'</th>'+q.cols.map(function(c,j){return '<td><label><input type="radio" name="m-'+q.id+'-'+i+'" value="'+j+'" aria-label="'+strip("Row "+(i+1)+": "+c).replace(/"/g,"&quot;")+'"><span>'+c+'</span></label></td>';}).join("")+'</tr>';}); fs.appendChild(el("div",{class:"tbl"},t+'</tbody></table>'));}
  else if(T==="cloze"){var p=el("p",{class:"cloze"}); q.text.split(/\\[\\[\\d\\]\\]/).forEach(function(s,i){p.appendChild(el("span",null,s)); if(i<q.drops.length) p.appendChild(sel(q.drops[i].map(function(o,j){return [j,o];}),"Blank "+(i+1)));}); fs.appendChild(p);}
  else q.groups.forEach(function(g,i){var f=el("fieldset",{class:"grp"}); f.appendChild(el("legend",null,g.label+" (choose "+g.ans.length+")")); choices(f,g.opts,g.ans.length>1?"checkbox":"radio","g-"+q.id+"-"+i,String(i)); fs.appendChild(f);});
  function read(){
    var sl=[].slice.call(box.querySelectorAll("select"));
    if(T==="calc"){var v=box.querySelector(".num").value.trim(); return v?[v]:null;}
    if(T==="cloze"){var c=sl.map(function(s){return s.value;}); return c.indexOf("")>-1?null:c;}
    if(T==="order"){var o=[],full=true; sl.forEach(function(s,i){if(s.value===""||o[+s.value]) full=false; else o[+s.value]=AZ[i];}); return full?o:null;}
    var g=[].slice.call(box.querySelectorAll("input:checked")).map(function(i){return i.value;});
    if(T==="matrix") return g.length===q.rows.length?g:null;
    if(T==="bowtie") return q.groups.every(function(x,i){return g.filter(function(y){return y[0]===String(i);}).length===x.ans.length;})?g:null;
    return g.length?g:null;}
  var MISS={calc:"Type a number first.",order:"Give every step a different place first.",matrix:"Choose one answer in every row first.",cloze:"Fill every blank first.",bowtie:"Choose the number asked for in each list first."};
  function lock(on){box.querySelectorAll("input,select").forEach(function(x){x.disabled=on;});}
  function mark(e,ok){e.classList.add(ok?"good":"bad");}
  var row=el("div",{class:"btn-row"}), chk=el("button",{class:"btn primary",type:"button"},"Check answer"), rst=el("button",{class:"btn",type:"button"},"Try again");
  row.appendChild(chk); row.appendChild(rst); box.appendChild(row);
  var fb=el("div",{class:"feedback",role:"status","aria-live":"polite"}); fb.hidden=true; box.appendChild(fb);
  function show(given){
    var ok=correct(q,given), k=q.key, sl=[].slice.call(box.querySelectorAll("select"));
    if(T==="mc"||T==="sata"||T==="bowtie") box.querySelectorAll(".opt").forEach(function(lab){var i=lab.querySelector("input"), v=i.value; i.checked=given.indexOf(v)>-1;
      lab.classList.remove("correct","wrong"); if(k.indexOf(v)>-1) lab.classList.add("correct"); else if(i.checked) lab.classList.add("wrong");});
    if(T==="calc"){var n=box.querySelector(".num"); n.value=given[0]; mark(n,ok);}
    if(T==="cloze") sl.forEach(function(s,i){s.value=given[i]; mark(s,given[i]===k[i]);});
    if(T==="order") sl.forEach(function(s,i){var at=given.indexOf(AZ[i]); s.value=String(at); mark(s,k[at]===AZ[i]);});
    if(T==="matrix") q.rows.forEach(function(_,i){box.querySelectorAll('input[name="m-'+q.id+'-'+i+'"]').forEach(function(r){r.checked=r.value===given[i]; if(r.value===k[i]) mark(r,true); else if(r.checked) mark(r,false);});});
    lock(true); fb.hidden=false; fb.className="feedback "+(ok?"ok":"no");
    fb.innerHTML='<p class="verdict">'+(ok?"Correct.":"Not quite.")+' The answer is '+q.answer+'.</p><div>'+q.rat+'</div>'; chk.disabled=true;
  }
  chk.addEventListener("click",function(){
    var given=read(); if(!given){fb.hidden=false; fb.className="feedback"; fb.innerHTML='<p class="verdict">'+(MISS[T]||"Choose an answer first.")+'</p>'; return;}
    ST.ans[q.id]={given:given,ok:correct(q,given)}; save(); show(given); renderToc(cur);});
  rst.addEventListener("click",function(){
    delete ST.ans[q.id]; save(); lock(false);
    box.querySelectorAll(".opt").forEach(function(l){l.classList.remove("correct","wrong");});
    box.querySelectorAll("input,select").forEach(function(x){x.classList.remove("good","bad"); if(x.type==="radio"||x.type==="checkbox") x.checked=false; else x.value="";});
    fb.hidden=true; chk.disabled=false; renderToc(cur);});
  if(ST.ans[q.id]) show(ST.ans[q.id].given);
  return box;
}
'''

def patch(page):
    """Put the skills book's question code into the page shell."""
    a = page.index("function qText(q)"); b = page.index("\n", a); page = page[:a] + JS_TEXT + page[b:]
    a = page.index("function correct(q,given)"); b = page.index("\n", a); page = page[:a] + JS_CORRECT + page[b:]
    a = page.index("function qCard(q){"); b = page.index("function renderHome(){"); return page[:a] + JS_CARD + page[b:]

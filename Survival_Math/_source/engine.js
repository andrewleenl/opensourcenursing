
(function(){
"use strict";
var D=JSON.parse(document.getElementById("data").textContent);
var M=D.meta, P=D.pages, QS={}, LET="abcdefghij";
D.questions.forEach(function(q){QS[q.id]=q;});
var byId={}; P.forEach(function(p,i){p.i=i;byId[p.id]=p;});

/* ---------- storage (always guarded) ---------- */
var S={read:{},ans:{},learn:{},theme:"auto"};
try{var raw=localStorage.getItem(M.store);if(raw){var o=JSON.parse(raw);for(var k in o){S[k]=o[k];}}}catch(e){}
function save(){try{localStorage.setItem(M.store,JSON.stringify(S));}catch(e){}}

/* ---------- helpers ---------- */
function el(tag,attrs,html){var e=document.createElement(tag);if(attrs){for(var a in attrs){if(a==="class")e.className=attrs[a];else e.setAttribute(a,attrs[a]);}}if(html!=null)e.innerHTML=html;return e;}
function strip(h){var d=document.createElement("div");d.innerHTML=String(h||"").replace(/</g," <");return (d.textContent||"").replace(/\s+/g," ").trim();}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function group(p){if(M.flat&&p.id!=="references"&&p.id!=="about")return "Chapter";if(/^(terms|practice)/.test(p.id))return "Practice";if(p.id==="references"||p.id==="about")return "Back matter";return "Chapter";}
function score(p){var c=0;(p.qids||[]).forEach(function(id){if(S.ans[id]&&S.ans[id].ok)c++;});return c;}
/* numbers: no floating-point crumbs, always a leading zero, never a trailing zero */
function tidyNum(x){var r=Math.round(x*1e6)/1e6;return String(r);}

/* ---------- static text ---------- */
var chLabel=(M.label||("Chapter "+M.chapter))+": "+M.title;
document.title=chLabel+" · "+M.book;
document.getElementById("hdrBook").textContent=M.book;
document.getElementById("sideBook").textContent=M.book;
document.getElementById("sideCh").textContent=chLabel;

/* ---------- theme ---------- */
var themeBtn=document.getElementById("themeBtn");
function applyTheme(){var r=document.documentElement;if(S.theme==="auto")r.removeAttribute("data-theme");else r.setAttribute("data-theme",S.theme);themeBtn.textContent="Theme: "+S.theme.charAt(0).toUpperCase()+S.theme.slice(1);syncDark();}
themeBtn.addEventListener("click",function(){S.theme={auto:"light",light:"dark",dark:"auto"}[S.theme]||"auto";save();applyTheme();});
function syncDark(){var b=document.querySelector("main .osn-open");if(!b)return;var c=(getComputedStyle(b).color.match(/[\d.]+/g)||[0,0,0]);b.classList.toggle("osn-dark",(0.2126*c[0]+0.7152*c[1]+0.0722*c[2])>140);}

/* ---------- menu ---------- */
var side=document.getElementById("side"),menuBtn=document.getElementById("menuBtn");
menuBtn.addEventListener("click",function(){var open=side.classList.toggle("open");menuBtn.setAttribute("aria-expanded",open?"true":"false");if(open){var c=side.querySelector('[aria-current="page"]');(c||side.querySelector("a")).focus();}});
function closeMenu(){side.classList.remove("open");menuBtn.setAttribute("aria-expanded","false");}side.addEventListener("focusout",function(e){if(side.classList.contains("open")&&e.relatedTarget&&!side.contains(e.relatedTarget)&&e.relatedTarget!==menuBtn)closeMenu();});
document.addEventListener("keydown",function(e){if(e.key==="Escape"&&side.classList.contains("open")){closeMenu();menuBtn.focus();}});

/* ---------- TOC ---------- */
var toc=document.getElementById("toc");
function buildToc(cur){
  toc.innerHTML="";var groups={};var order=["Chapter","Practice","Back matter"];
  P.forEach(function(p){var g=group(p);(groups[g]=groups[g]||[]).push(p);});
  order.forEach(function(g){if(!groups[g])return;var h=el("h2",null,g);var ul=el("ul");
    groups[g].forEach(function(p){var li=el("li");var a=el("a",{href:"#"+p.id});a.appendChild(el("span",null,esc(p.title)));
      var st="";if(p.qids&&p.qids.length){var done=p.qids.filter(function(id){return S.ans[id];}).length;if(done)st=score(p)+"/"+p.qids.length;}else if(S.read[p.id])st="✓";
      if(st){var s=el("span",{class:"st","aria-hidden":"true"},st);a.appendChild(s);a.appendChild(el("span",{class:"sr-only"},p.qids&&p.qids.length?" ("+score(p)+" of "+p.qids.length+" correct)":" (read)"));}
      if(p.id===cur)a.setAttribute("aria-current","page");li.appendChild(a);ul.appendChild(li);});
    toc.appendChild(h);toc.appendChild(ul);});
}
function meter(){
  var n=P.length,r=P.filter(function(p){return S.read[p.id];}).length;
  var tq=D.questions.length,c=D.questions.filter(function(q){return S.ans[q.id]&&S.ans[q.id].ok;}).length;
  document.getElementById("meterText").textContent=r+" of "+n+" pages read · "+c+" of "+tq+" questions correct";
  document.getElementById("meterFill").style.width=Math.round(100*(r/n))+"%";
}

/* ---------- multiple-choice questions (same as the Medical-Surgical text) ---------- */
function sameSet(a,b){if(a.length!==b.length)return false;var x=a.slice().sort().join(),y=b.slice().sort().join();return x===y;}
function qLegend(q){return '<span class="qn">Q'+q.n+'.</span>'+q.stem+' <span class="badge'+(q.tag==="RN"?" rn":"")+'">'+esc(q.tag)+'</span>';}
function renderQ(q,onChange){
  var card=el("div",{class:"qcard",id:"q-"+q.id});
  var fs=el("fieldset");var lg=el("legend",{id:"lg-"+q.id});
  lg.innerHTML=qLegend(q);
  fs.appendChild(lg);
  var type=q.multi?"checkbox":"radio";var labels=[];
  q.opts.forEach(function(o,i){var L=LET[i];var id=q.id+"-"+L;var lab=el("label",{class:"opt",for:id});
    var inp=el("input",{type:type,name:q.id,id:id,value:L});lab.appendChild(inp);lab.appendChild(el("span",{class:"lt"},L.toUpperCase()+"."));lab.appendChild(el("span",null,o));fs.appendChild(lab);labels.push(lab);});
  card.appendChild(fs);
  var act=el("div",{class:"qactions"});var chk=el("button",{type:"button",class:"btn"},"Check answer");var rst=el("button",{type:"button",class:"btn alt"},"Try again");rst.hidden=true;
  act.appendChild(chk);act.appendChild(rst);card.appendChild(act);
  var fb=el("div",{class:"fb",tabindex:"-1"});fb.hidden=true;card.appendChild(fb);
  function sel(){return Array.prototype.filter.call(fs.querySelectorAll("input"),function(i){return i.checked;}).map(function(i){return i.value;});}
  function show(s){
    var ok=sameSet(s,q.ans);
    labels.forEach(function(lab,i){var L=LET[i];lab.classList.remove("right","wrong");lab.querySelector("input").checked=s.indexOf(L)>-1;lab.querySelector("input").disabled=true;
      if(q.ans.indexOf(L)>-1)lab.classList.add("right");else if(s.indexOf(L)>-1)lab.classList.add("wrong");});
    fb.className="fb "+(ok?"ok":"no");fb.hidden=false;
    fb.innerHTML='<p class="verdict">'+(ok?"Correct.":"Not quite.")+' Answer: '+q.ans.map(function(a){return a.toUpperCase();}).join(", ")+'</p><p>'+q.rat+'</p>';
    chk.hidden=true;rst.hidden=false;
  }
  chk.addEventListener("click",function(){var s=sel();if(!s.length){fb.className="fb";fb.hidden=false;fb.innerHTML="<p>Choose an answer first.</p>";fb.focus();return;}
    S.ans[q.id]={sel:s,ok:sameSet(s,q.ans)};save();show(s);if(onChange)onChange();fb.focus();});
  rst.addEventListener("click",function(){delete S.ans[q.id];save();labels.forEach(function(lab){lab.classList.remove("right","wrong");var i=lab.querySelector("input");i.checked=false;i.disabled=false;});fb.hidden=true;chk.hidden=false;rst.hidden=true;if(onChange)onChange();labels[0].querySelector("input").focus();});
  if(S.ans[q.id])show(S.ans[q.id].sel);
  return card;
}

/* ---------- type-the-answer questions ---------- */
/* Reads 2, 0.5, .5, 1/2, 1 1/2, ½, 1½ and, when given the question's unit, allows that unit after the number (any other unit text gives null). Returns null for anything else (commas, "1 000"), so a mistyped number is never silently read as a different number. */
function parseNum(t,u){
  t=String(t||"").toLowerCase().replace(/½/g," 1/2").replace(/\s+/g," ").trim().replace(/^(\d*),(\d{1,2})(?!\d)/,"$1.$2");
  var tail="$";
  if(u){var b=String(u).toLowerCase(),AL={"min":["minute","minutes"],"minutes":["min"],"hours":["h","hr","hrs"],"ml/h":["ml/hr"],"drops/min":["drop/min"]},vs=[b,b.replace("(s)",""),b.replace("(s)","s"),b.replace(/s(?=\/|$)/,""),/^[a-z]{4,}$/.test(b)&&!/s$/.test(b)?b+"s":b].concat(AL[b]||[]).map(function(x){return x.replace(/[.*+?^${}()|[\]\\\/]/g,"\\$&");});tail="(\\s*(?:"+vs.join("|")+"))?$";}
  var m=t.match(new RegExp("^(\\d+) (\\d+)\\s*/\\s*(\\d+)"+tail));if(m&&+m[3])return (+m[1])+(+m[2])/(+m[3]);
  m=t.match(new RegExp("^(\\d+)\\s*/\\s*(\\d+)"+tail));if(m&&+m[2])return (+m[1])/(+m[2]);
  m=t.match(new RegExp("^\\+?(\\d*\\.?\\d+)"+tail));if(m)return parseFloat(m[1]);
  return null;
}
function renderNum(q,onChange){
  var card=el("div",{class:"qcard",id:"q-"+q.id});
  var lg=el("p",{id:"lg-"+q.id,style:"font-weight:700;margin:0 0 .6rem"});lg.innerHTML=qLegend(q);card.appendChild(lg);
  var row=el("div",{class:"numrow"});
  var lab=el("label",{for:"in-"+q.id},"Your answer to Q"+q.n+":");
  var inp=el("input",{type:"text",inputmode:"decimal",autocomplete:"off",id:"in-"+q.id,"aria-describedby":"lg-"+q.id+" u-"+q.id});
  var unit=el("span",{class:"unit",id:"u-"+q.id},esc(q.unit));
  row.appendChild(lab);row.appendChild(inp);row.appendChild(unit);card.appendChild(row);
  var act=el("div",{class:"qactions"});var chk=el("button",{type:"button",class:"btn"},"Check answer");var rst=el("button",{type:"button",class:"btn alt"},"Try again");rst.hidden=true;
  act.appendChild(chk);act.appendChild(rst);card.appendChild(act);
  var fb=el("div",{class:"fb",tabindex:"-1"});fb.hidden=true;card.appendChild(fb);
  function show(text){
    var v=parseNum(text,q.unit),ok=v!==null&&Math.abs(v-q.ans)<1e-6;
    inp.value=text;inp.disabled=true;
    var note="",tok=(text.trim().replace(/^(\d*),(\d{1,2})(?!\d)/,"$1.$2").match(/^[\d.]+/)||[""])[0];
    if(ok&&/^\./.test(tok))note='<p>One fix: write <strong>'+tidyNum(q.ans)+'</strong>, not <strong>'+esc(tok)+'</strong>. Always put a zero in front of the decimal point.</p>';
    else if(ok&&/\..*0$/.test(tok))note='<p>One fix: write <strong>'+tidyNum(q.ans)+'</strong>, not <strong>'+esc(tok)+'</strong>. Never leave a zero at the end after a decimal point.</p>';
    else if(!ok&&v!==null&&q.raw!=null){var adp=(tidyNum(q.ans).split(".")[1]||"").length;if((tok.split(".")[1]||"").length>adp&&Math.abs(v-q.raw)<0.5*Math.pow(10,-adp)+1e-9)note='<p>Your math is right. Now round it, as the solution below shows.</p>';}
    fb.className="fb "+(ok?"ok":"no");fb.hidden=false;
    fb.innerHTML='<p class="verdict">'+(ok?"Correct.":"Not quite.")+' Answer: '+tidyNum(q.ans)+' '+esc(q.unit)+'</p>'+note+'<div class="sol">'+q.rat+'</div>';
    chk.hidden=true;rst.hidden=false;
  }
  function check(){var t=inp.value;if(parseNum(t,q.unit)===null){fb.className="fb";fb.hidden=false;fb.innerHTML="<p>This answer is in <strong>"+esc(q.unit)+"</strong>. Type just the number, such as 2 or 0.5. No commas, and no other unit.</p>";inp.setAttribute("aria-invalid","true");fb.focus();return;}inp.removeAttribute("aria-invalid");
    S.ans[q.id]={sel:[t],ok:Math.abs(parseNum(t,q.unit)-q.ans)<1e-6};save();show(t);if(onChange)onChange();fb.focus();}
  chk.addEventListener("click",check);
  inp.addEventListener("keydown",function(e){if(e.key==="Enter"){e.preventDefault();check();}});
  rst.addEventListener("click",function(){delete S.ans[q.id];save();inp.disabled=false;inp.value="";fb.hidden=true;chk.hidden=false;rst.hidden=true;if(onChange)onChange();inp.focus();});
  if(S.ans[q.id])show(S.ans[q.id].sel[0]);
  return card;
}

/* ---------- Plug It In: the chapter formula with your own numbers ---------- */
var MASS={mcg:1,mg:1000,g:1000000};
function keysHtml(parts,res,start){
  return '<div class="keys" role="img" aria-label="Calculator keys'+(start?', carrying on from '+esc(start)+' on the screen':'')+': '+esc(parts.join(" "))+' equals '+esc(res)+'">'+(start?'<span class="scr">Screen: '+esc(start)+'</span>':'')+parts.map(function(p){return '<kbd'+(/^[÷×−+]$/.test(p)?' class="op"':'')+'>'+esc(p)+'</kbd>';}).join("")+'<span class="eq"><kbd class="op">=</kbd><span class="res">'+esc(res)+'</span></span></div>';
}
function initPlug(root){
  var f=root.querySelector("#plug");if(!f)return;
  var out=f.querySelector(".out");
  function g(id){return f.querySelector("#"+id);}
  function calc(){
    var d=parseNum(g("pD").value),h=parseNum(g("pH").value),q=parseNum(g("pQ").value);
    var du=g("pDu").value,hu=g("pHu").value,form=g("pF").value;
    if(d===null||h===null||q===null){out.innerHTML='<p class="flag">Type all three numbers first, with no commas, spaces or units.</p>';return;}
    if(!(d>0)||!(h>0)||!(q>0)){out.innerHTML='<p class="flag">Every number must be more than zero. Read the order and the label again.</p>';return;}
    if(du!==hu){
      if(MASS[du]&&MASS[hu]){
        var big=MASS[du]>MASS[hu],fac=big?MASS[du]/MASS[hu]:MASS[hu]/MASS[du],nv=big?d*fac:d/fac;
        out.innerHTML='<p class="flag"><strong>Stop. The units do not match.</strong> The order is in '+esc(du)+' and the label is in '+esc(hu)+'.</p>'+
          '<p>Change D to the label’s unit:</p>'+keysHtml([tidyNum(d),big?"×":"÷",tidyNum(fac)],tidyNum(nv)+" "+hu)+
          '<p>Now type <strong>'+tidyNum(nv)+'</strong> as the dose ordered, pick <strong>'+esc(hu)+'</strong>, and plug it in again.</p>';
      }else{
        out.innerHTML='<p class="flag"><strong>Stop. The units do not match.</strong> '+esc(du)+' cannot be changed into '+esc(hu)+'. Read the order and the label again. If they still do not match, ask pharmacy.</p>';
      }
      return;
    }
    var r=d/h*q,rs=tidyNum(r),one=r<1+1e-6;
    var h2=keysHtml([tidyNum(d),"÷",tidyNum(h),"×",tidyNum(q)],rs);
    h2+='<p><strong>Amount to give: '+rs+' '+esc(form)+(one?"":"s")+'</strong></p>';
    var flags=[];
    var halves=Math.abs(r*2-Math.round(r*2))<1e-6,whole=Math.abs(r-Math.round(r))<1e-6;
    if(!halves)flags.push("You cannot give "+rs+" of a "+form+". Do not round it to make it fit. Recheck the order, the label and your units. If the answer is still "+rs+", do not give it. Call pharmacy or the prescriber.");
    else if(!whole&&form==="capsule")flags.push("A capsule cannot be split. Do not give it. Recheck, then call pharmacy or the prescriber.");
    else if(!whole)flags.push("Half a tablet is only safe if the tablet is scored. Never split an extended-release or coated tablet.");
    if(r>3+1e-6)flags.push("More than 3 "+form+"s for one dose is a red flag: Stop. Recheck. Ask pharmacy if they have another strength.");
    if(flags.length)h2+=flags.map(function(t){return '<p class="flag">'+esc(t)+'</p>';}).join("");
    else h2+='<p class="fine">This is a normal amount. Now do the rest of the survival checks in 4.4.</p>';
    out.innerHTML=h2;
  }
  f.addEventListener("submit",function(e){e.preventDefault();calc();});
  g("pClear").addEventListener("click",function(){["pD","pH"].forEach(function(i){g(i).value="";});g("pQ").value="1";out.innerHTML="";g("pD").focus();});
}


/* ---------- Round It: this book's rounding rules on your own number ---------- */
function screen(x){var v=parseFloat(x.toPrecision(12)),s6=Math.round(v*1e6)/1e6;if(Math.abs(v-s6)<1e-9)return plain(s6);return (Math.floor(v*1e4+1e-7)/1e4).toFixed(4)+"…";}
function plain(x){var v=parseFloat(x.toPrecision(12));if(v!==0&&Math.abs(v)<1e-6)return v.toFixed(15).replace(/0+$/,"");return String(v);}
function initRound(root){
  var f=root.querySelector("#roundit");if(!f)return;
  var out=f.querySelector(".out"),nIn=f.querySelector("#rN"),kIn=f.querySelector("#rK");
  var RULE={liquid:{u:"mL"},pump:{u:"mL/h",dp:0,t:"An IV pump rate: keep a whole number. Adult fluid rates are usually set in whole mL/h."},drops:{u:"drops/min",dp:0,t:"A gravity drip rate: keep a whole number. You cannot count part of a drop."},kg:{u:"kg",dp:1,t:"A weight changed from pounds: keep one decimal place."}};
  function run(){
    var s=nIn.value.trim().replace(/^\./,"0."),k=kIn.value;
    if(/^\d+(\.\d*)?$/.test(s)&&!(parseFloat(s)>0)){out.innerHTML='<p class="flag">The number must be more than zero.</p>';return;}if(!/^\d+(\.\d*)?$/.test(s)){out.innerHTML='<p class="flag">Type a number first, with no commas, spaces or units.</p>';return;}
    if(k==="tabs"){out.innerHTML='<p class="flag"><strong>Tablets and capsules are not rounded.</strong> Give whole tablets, or halves of scored tablets. If your answer is not a whole tablet or half of a scored tablet, do not give it. Recheck your math. If it is right, ask pharmacy or the prescriber.</p>';return;}
    var v=parseFloat(s),r=RULE[k],dp=r.dp,t=r.t;
    if(k==="liquid"){if(v<1){dp=2;t="A liquid dose under 1 mL: keep two decimal places. A 1 mL syringe is marked in hundredths.";}else{dp=1;t="A liquid dose of 1 mL or more: keep one decimal place. A 3 mL syringe is marked in tenths.";}}
    var dec=(s.split(".")[1]||"");
    var h='<p>'+t+'</p>';
    if(dec.length<=dp){out.innerHTML=h+'<p class="fine"><strong>Nothing to round.</strong> Write '+plain(v)+' '+r.u+'.</p>';return;}
    var next=+dec.charAt(dp),res=Number(Math.round(Number(s+"e"+dp))+"e-"+dp);
    h+='<p>The next digit is <strong>'+next+'</strong>. That is '+(next>=5?'5 or more, so round up.':'4 or less, so do not change the last digit you keep.')+'</p>';
    if(!(res>0)){out.innerHTML=h+'<p class="flag"><strong>Stop.</strong> '+esc(s)+' rounds to 0 '+r.u+'. That cannot be measured or set. Recheck your math.</p>';return;}
    h+='<p class="fine"><strong>'+esc(s)+' rounds to '+plain(res)+' '+r.u+'</strong></p>';
    out.innerHTML=h;
  }
  f.addEventListener("submit",function(e){e.preventDefault();run();});
  f.querySelector("#rClear").addEventListener("click",function(){nIn.value="";out.innerHTML="";nIn.focus();});
}

/* ---------- Convert It ---------- */
function initConvert(root){
  var f=root.querySelector("#convert");if(!f)return;
  var out=f.querySelector(".out"),nIn=f.querySelector("#cN"),aIn=f.querySelector("#cFrom"),bIn=f.querySelector("#cTo");
  var MASSL=["mcg","mg","g","kg"],VOLL=["mL","L"];
  function ladder(d,a,b,L){
    var i=L.indexOf(a),j=L.indexOf(b),cur=d,h="",down=i>j;
    while(i!==j){var nx=down?cur*1000:cur/1000,nu=L[down?i-1:i+1];h+=keysHtml([plain(cur),down?"×":"÷","1000"],plain(nx)+" "+nu);cur=nx;i+=down?-1:1;}
    var stepsN=Math.abs(L.indexOf(a)-L.indexOf(b));
    h+='<p>'+(down?'You went to a smaller unit, so the number got bigger.':'You went to a bigger unit, so the number got smaller.')+(stepsN>1?' That was '+stepsN+' steps of 1000.':'')+'</p>';
    return h+'<p class="fine"><strong>'+plain(d)+' '+a+' = '+plain(cur)+' '+b+'</strong></p>';
  }
  function run(){
    var d=parseNum(nIn.value),a=aIn.value,b=bIn.value;
    if(d===null){out.innerHTML='<p class="flag">Type a number first, with no commas, spaces or units.</p>';return;}
    if(!(d>0)){out.innerHTML='<p class="flag">The number must be more than zero.</p>';return;}
    if(a===b){out.innerHTML='<p class="fine">Same unit. Nothing to change.</p>';return;}
    var am=MASSL.indexOf(a)>-1,bm=MASSL.indexOf(b)>-1,av=VOLL.indexOf(a)>-1,bv=VOLL.indexOf(b)>-1,h="";
    if(am&&bm){out.innerHTML=ladder(d,a,b,MASSL);return;}
    if(av&&bv){out.innerHTML=ladder(d,a,b,VOLL);return;}
    if(a==="h"&&b==="min"){out.innerHTML=keysHtml([plain(d),"×","60"],plain(d*60)+" min")+'<p class="fine"><strong>'+plain(d)+' h = '+plain(d*60)+' min</strong></p>';return;}
    if(a==="min"&&b==="h"){out.innerHTML=keysHtml([plain(d),"÷","60"],plain(d/60)+" h")+'<p class="fine"><strong>'+plain(d)+' min = '+plain(d/60)+' h</strong></p><p>Do not round a time you are going to use in another step.</p>';return;}
    if((a==="lb"&&b==="kg")||(a==="kg"&&b==="lb")){
      var toKg=a==="lb",raw=toKg?d/2.2:d*2.2,r1=Math.round(raw*10+1e-9)/10,shown=plain(Math.round(raw*1e4)/1e4);
      h=keysHtml([plain(d),toKg?"÷":"×","2.2"],screen(raw)+" "+b);
      if(Math.abs(raw-r1)>1e-9)h+='<p>Round to one decimal place.</p>';
      h+='<p>'+(toKg?'The kg number is always smaller than the lb number. It is a little less than half.':'The lb number is always bigger than the kg number. It is a little more than double.')+'</p>';
      out.innerHTML=h+'<p class="fine"><strong>'+plain(d)+' '+a+' = '+plain(r1)+' '+b+'</strong></p>';return;
    }
    if((a==="lb"&&bm)||(b==="lb"&&am)){out.innerHTML='<p class="flag">Do this in two steps. Change '+(a==="lb"?'lb to kg first, then kg to '+b:a+' to kg first, then kg to lb')+'.</p>';return;}
    h='<p class="flag"><strong>Stop.</strong> You cannot change '+esc(a)+' into '+esc(b)+'. They measure different things.</p>';
    if((am&&bv)||(av&&bm))h+='<p>To get from a dose (like mg) to a volume (like mL), you need the strength on the label. That is the job of the formula in Chapters 4 and 5.</p>';
    out.innerHTML=h;
  }
  f.addEventListener("submit",function(e){e.preventDefault();run();});
  f.querySelector("#cClear").addEventListener("click",function(){nIn.value="";out.innerHTML="";nIn.focus();});
}

/* ---------- Find the Numbers: pick D, H and Q out of an order and a label ---------- */
function initFind(root){
  var f=root.querySelector("#findit");if(!f||!D.find)return;
  var items=D.find,idx=0,out=f.querySelector(".out"),cards=f.querySelector(".fi-cards"),count=f.querySelector(".fi-count");
  function g(id){return f.querySelector("#"+id);}
  function draw(){
    var it=items[idx];
    cards.innerHTML='<div class="sm-pair"><div class="sm-card"><span class="who">The order says</span><span class="what">'+esc(it.order)+'</span></div><div class="sm-card"><span class="who">The label says</span><span class="what">'+it.label.map(esc).join("<br>")+'</span></div></div>';
    g("fDu").textContent=it.Du;g("fHu").textContent=it.Hu;g("fQu").textContent=it.Qu;
    ["fD","fH","fQ"].forEach(function(i){g(i).value="";});out.innerHTML="";
    count.textContent="Set "+(idx+1)+" of "+items.length;
  }
  function near(a,b){return Math.abs(a-b)<=1e-9*Math.max(1,Math.abs(a),Math.abs(b));}
  f.addEventListener("submit",function(e){e.preventDefault();
    var it=items[idx],d=parseNum(g("fD").value),h=parseNum(g("fH").value),q=parseNum(g("fQ").value);
    if(d===null||h===null||q===null){out.innerHTML='<p class="flag">Type all three numbers first, with no commas, spaces or units.</p>';return;}
    var html="";
    html+=near(d,it.D)?'<p class="fine"><strong>D is correct.</strong> D = '+plain(it.D)+' '+esc(it.Du)+'.</p>':'<p class="flag"><strong>D is not right.</strong> D = '+plain(it.D)+' '+esc(it.Du)+'. '+esc(it.whyD)+'</p>';
    var exact=near(h,it.H)&&near(q,it.Q),same=h>0&&q>0&&near(h/q,it.H/it.Q);
    if(exact)html+='<p class="fine"><strong>H and Q are correct.</strong> H = '+plain(it.H)+' '+esc(it.Hu)+', Q = '+plain(it.Q)+' '+esc(it.Qu)+'.</p>';
    else if(same)html+='<p class="fine"><strong>H and Q work.</strong> '+plain(h)+' '+esc(it.Hu)+' in '+plain(q)+' '+esc(it.Qu)+' is the same strength. The strength printed on the label is H = '+plain(it.H)+' '+esc(it.Hu)+', Q = '+plain(it.Q)+' '+esc(it.Qu)+'.</p>';
    else html+='<p class="flag"><strong>H and Q are not right.</strong> H = '+plain(it.H)+' '+esc(it.Hu)+', Q = '+plain(it.Q)+' '+esc(it.Qu)+'. '+esc(it.whyHQ)+'</p>';
    if(it.note)html+='<p>'+esc(it.note)+'</p>';
    out.innerHTML=html;
  });
  g("fNext").addEventListener("click",function(){idx=(idx+1)%items.length;draw();g("fD").focus();});
  draw();
}


/* ---------- Plug It In for liquids: D ÷ H × Q in mL, rounded once at the end ---------- */
function initPlugMl(root){
  var f=root.querySelector("#plugml");if(!f)return;
  var out=f.querySelector(".out"),kind=f.getAttribute("data-kind"),ref=f.getAttribute("data-checks");
  function g(id){return f.querySelector("#"+id);}
  function calc(){
    var d=parseNum(g("mD").value),h=parseNum(g("mH").value),q=parseNum(g("mQ").value),du=g("mDu").value,hu=g("mHu").value;
    if(d===null||h===null||q===null){out.innerHTML='<p class="flag">Type all three numbers first, with no commas, spaces or units.</p>';return;}
    if(!(d>0)||!(h>0)||!(q>0)){out.innerHTML='<p class="flag">Every number must be more than zero. Read the order and the label again.</p>';return;}
    if(du!==hu){
      if(MASS[du]&&MASS[hu]){
        var big=MASS[du]>MASS[hu],fac=big?MASS[du]/MASS[hu]:MASS[hu]/MASS[du],nv=big?d*fac:d/fac;
        out.innerHTML='<p class="flag"><strong>Stop. The units do not match.</strong> The order is in '+esc(du)+' and the label is in '+esc(hu)+'.</p><p>Change D to the label’s unit:</p>'+keysHtml([plain(d),big?"×":"÷",plain(fac)],plain(nv)+" "+hu)+'<p>Now type <strong>'+plain(nv)+'</strong> as the dose ordered, pick <strong>'+esc(hu)+'</strong>, and plug it in again.</p>';
      }else out.innerHTML='<p class="flag"><strong>Stop. The units do not match.</strong> '+esc(du)+' cannot be changed into '+esc(hu)+'. Read the order and the label again. If they still do not match, ask pharmacy.</p>';
      return;
    }
    var raw=d/h*q,rs=plain(raw),dp=raw<1-1e-12?2:1,dec=(rs.split(".")[1]||"");
    var res=Number(Math.round(Number(rs+"e"+dp))+"e-"+dp),long=dec.length>4;
    var html=keysHtml([plain(d),"÷",plain(h),"×",plain(q)],screen(raw));
    if(dec.length>dp){var next=+dec.charAt(dp);
      html+='<p>'+(dp===1?'The dose is 1 mL or more, so keep one decimal place.':'The dose is under 1 mL, so keep two decimal places.')+' The next digit is <strong>'+next+'</strong>. That is '+(next>=5?'5 or more, so round up.':'4 or less, so do not change the last digit you keep.')+'</p>';}
    if(!(res>0)){out.innerHTML=html+'<p class="flag"><strong>Stop.</strong> This amount is too small to measure. Recheck the order, the label and your units.</p>';return;}
    html+='<p><strong>Amount to give: '+plain(res)+' mL</strong></p>';
    html+='<p>'+(d>h?'D is bigger than H, so the answer must be more than '+plain(q)+' mL. It is.':(d<h?'D is smaller than H, so the answer must be less than '+plain(q)+' mL. It is.':'D is the same as H, so the answer is Q.'))+'</p>';
    var flags=[],notes=[];
    var rt=g("mR")?g("mR").value:"";
    if(kind==="oral"||rt==="po"){
      if(res>30)flags.push("More than 30 mL of an oral liquid for one dose is a red flag: Stop. Recheck. Ask.");
      notes.push(res<1?"Measure it with a 1 mL oral syringe.":(res<=10?"Measure it with an oral syringe marked in mL.":"Measure it with an oral syringe or a medicine cup marked in mL."));
    }else{
      if(rt==="subcut"&&res>1)flags.push("More than 1 mL for one subcut injection is a red flag: Stop. Recheck. Ask. Follow your agency’s policy.");
      if(rt==="im"&&res>3)flags.push("More than 3 mL in one IM site is a red flag: Stop. Recheck. Ask. The dose may need two sites. Follow your agency’s policy.");
      if(kind==="inj"&&res>10)flags.push("More than 10 mL for one injection is unusual. If it needs more than one vial or ampoule, that is a red flag: Stop. Recheck. Ask.");
      notes.push(res<1?"Use a 1 mL syringe.":(res<=3?"Use a 3 mL syringe.":(res<=5?"Use a 5 mL syringe.":(res<=10?"Use a 10 mL syringe.":"Use a syringe that holds the whole dose."))));
      if(kind==="recon")notes.push("H and Q must come from the final strength after mixing.");
    }
    html+=flags.map(function(t){return '<p class="flag">'+esc(t)+'</p>';}).join("");
    html+='<p class="fine">'+notes.map(esc).join(" ")+' Now do the survival checks in '+esc(ref)+'.</p>';
    out.innerHTML=html;
  }
  f.addEventListener("submit",function(e){e.preventDefault();calc();});
  g("mClear").addEventListener("click",function(){["mD","mH","mQ"].forEach(function(i){g(i).value="";});out.innerHTML="";g("mD").focus();});
}


/* ---------- Dose It: weight × dose per kg, with lb to kg and per-day orders ---------- */
function kgFrom(w,u,parts){
  if(u!=="lb")return w;
  var raw=w/2.2,kg=Math.round(raw*10+1e-9)/10,sh=Math.round(raw*1e4)/1e4;
  parts.push('<p>The weight is in pounds. Change it to kg first.</p>'+keysHtml([plain(w),"÷","2.2"],screen(raw)+" kg")+(Math.abs(raw-kg)>1e-9?'<p>Record the weight to one decimal place: <strong>'+plain(kg)+' kg</strong></p>':''));
  return kg;
}
function initDose(root){
  var f=root.querySelector("#doseit");if(!f)return;
  var out=f.querySelector(".out");function g(id){return f.querySelector("#"+id);}
  function sync(){g("wNrow").hidden=g("wPer").value!=="day";}
  g("wPer").addEventListener("change",sync);sync();
  f.addEventListener("submit",function(e){e.preventDefault();
    var w=parseNum(g("wW").value),d=parseNum(g("wD").value),u=g("wDu").value,day=g("wPer").value==="day",n=day?parseNum(g("wN").value):1;
    if(w===null||d===null||(day&&n===null)){out.innerHTML='<p class="flag">Type every number first, with no commas, spaces or units.</p>';return;}
    if(!(w>0)||!(d>0)||!(n>0)){out.innerHTML='<p class="flag">Every number must be more than zero.</p>';return;}
    if(day&&Math.abs(n-Math.round(n))>1e-9){out.innerHTML='<p class="flag">The number of doses in a day must be a whole number.</p>';return;}
    var parts=[],kg=kgFrom(w,g("wWu").value,parts),total=kg*d;
    parts.push(keysHtml([plain(kg),"×",plain(d)],plain(total)+" "+u));
    if(day){var each=total/n,sh=Math.round(each*1e4)/1e4;
      parts.push('<p>That is the dose for the whole day. Divide it by the number of doses.</p>'+keysHtml([plain(total),"÷",plain(n)],screen(each)+" "+u));
      parts.push('<p class="fine"><strong>Each dose: '+screen(each)+' '+esc(u)+'</strong> ('+plain(total)+' '+esc(u)+' in the whole day)</p>');
    }else parts.push('<p class="fine"><strong>Dose: '+plain(total)+' '+esc(u)+'</strong></p>');
    parts.push('<p>Going on to D ÷ H × Q? Use this full number as D. Round once, at the end.</p>');
    out.innerHTML=parts.join("");
  });
  g("wClear").addEventListener("click",function(){["wW","wD","wN"].forEach(function(i){g(i).value="";});out.innerHTML="";g("wW").focus();});
}

/* ---------- Range It: is the ordered dose inside the safe range for this weight? ---------- */
function initRange(root){
  var f=root.querySelector("#rangeit");if(!f)return;
  var out=f.querySelector(".out");function g(id){return f.querySelector("#"+id);}
  function sync(){g("gNrow").hidden=g("gPer").value!=="day";}
  g("gPer").addEventListener("change",sync);sync();
  f.addEventListener("submit",function(e){e.preventDefault();
    var w=parseNum(g("gW").value),lo=parseNum(g("gLo").value),hi=parseNum(g("gHi").value),o=parseNum(g("gO").value),u=g("gU").value,day=g("gPer").value==="day",n=day?parseNum(g("gN").value):1;
    var mxT=g("gMax").value.trim(),mx=mxT===""?null:parseNum(mxT);
    if(w===null||lo===null||hi===null||o===null||(day&&n===null)||(mxT!==""&&mx===null)){out.innerHTML='<p class="flag">Type every number first, with no commas, spaces or units. The maximum can be left empty.</p>';return;}
    if(!(w>0)||!(lo>0)||!(hi>0)||!(o>0)||!(n>0)||(mx!==null&&!(mx>0))){out.innerHTML='<p class="flag">Every number must be more than zero.</p>';return;}
    if(lo>hi){out.innerHTML='<p class="flag">The low end of the range is bigger than the high end. Read the reference again.</p>';return;}
    var parts=[],kg=kgFrom(w,g("gWu").value,parts),L=kg*lo,H=kg*hi,per=day?"day":"dose";
    parts.push('<p>Lowest safe amount for one '+per+':</p>'+keysHtml([plain(kg),"×",plain(lo)],plain(L)+" "+u));
    parts.push('<p>Highest safe amount for one '+per+':</p>'+keysHtml([plain(kg),"×",plain(hi)],plain(H)+" "+u));
    var cmp=o;
    if(day){cmp=o*n;parts.push('<p>The range is for the whole day, so work out the order for the whole day.</p>'+keysHtml([plain(o),"×",plain(n)],plain(cmp)+" "+u));}
    var tol=1e-9*Math.max(1,H),label='The order is '+plain(cmp)+' '+esc(u)+' for one '+per+'. The safe range is '+plain(L)+' to '+plain(H)+' '+esc(u)+'.';
    if(mx!==null&&cmp>mx+tol)parts.push('<p class="flag"><strong>Not safe: over the maximum.</strong> '+label+' The reference says never more than '+plain(mx)+' '+esc(u)+' for one '+per+'. Do not give it. Contact the prescriber.</p>');
    else if(cmp>H+tol)parts.push('<p class="flag"><strong>Not safe: too high.</strong> '+label+' Do not give it. Recheck the weight and your math, then contact the prescriber.</p>');
    else if(cmp<L-tol)parts.push('<p class="flag"><strong>Below the range.</strong> '+label+' A dose that is too low may not work. Recheck the weight and your math, then check with the prescriber before you give it.</p>');
    else parts.push('<p class="fine"><strong>Inside the range.</strong> '+label+(mx!==null?' It is not over the maximum of '+plain(mx)+' '+esc(u)+'.':'')+' Now do the survival checks in 9.4.</p>');
    out.innerHTML=parts.join("");
  });
  g("gClear").addEventListener("click",function(){["gW","gLo","gHi","gO","gN","gMax"].forEach(function(i){g(i).value="";});out.innerHTML="";g("gW").focus();});
}


/* ---------- Rate It: mL ÷ hours, or mL ÷ minutes × 60 ---------- */
function half(x,dp){var k=Math.pow(10,dp);return Math.round(x*k+1e-9)/k;}
function shown(x){return screen(x);}
function initRate(root){
  var f=root.querySelector("#rateit");if(!f)return;
  var out=f.querySelector(".out");function g(id){return f.querySelector("#"+id);}
  f.addEventListener("submit",function(e){e.preventDefault();
    var v=parseNum(g("iV").value),t=parseNum(g("iT").value),vu=g("iVu").value,tu=g("iTu").value;
    if(v===null||t===null){out.innerHTML='<p class="flag">Type both numbers first, with no commas, spaces or units.</p>';return;}
    if(!(v>0)||!(t>0)){out.innerHTML='<p class="flag">Both numbers must be more than zero.</p>';return;}
    var h="",ml=v;
    if(vu==="L"){ml=v*1000;h+='<p>The volume is in litres. Change it to mL first.</p>'+keysHtml([plain(v),"×","1000"],plain(ml)+" mL");}
    var raw=tu==="h"?ml/t:ml/t*60,r=half(raw,0);
    h+=tu==="h"?keysHtml([plain(ml),"÷",plain(t)],shown(raw)):('<p>The time is in minutes, so multiply by 60 at the end.</p>'+keysHtml([plain(ml),"÷",plain(t),"×","60"],shown(raw)));
    if(Math.abs(raw-r)>1e-9){var nd=+((raw.toFixed(6)).split(".")[1].charAt(0));h+='<p>A pump rate is a whole number. The next digit is <strong>'+nd+'</strong>. That is '+(nd>=5?'5 or more, so round up.':'4 or less, so do not change the last digit you keep.')+'</p>';}
    if(r>999){out.innerHTML=h+'<p class="flag"><strong>Stop. '+plain(r)+' mL/h is more than 999 mL/h.</strong> Recheck the volume, the time and the units. Ask.</p>';return;}if(!(r>0)){out.innerHTML=h+'<p class="flag"><strong>Stop.</strong> This rounds to 0 mL/h, which cannot be set. Recheck the volume and the time.</p>';return;}h+='<p class="fine"><strong>Rate: '+plain(r)+' mL/h</strong>. Volume to be infused: '+plain(ml)+' mL.</p>';
    var hh=tu==="h"?t:t/60;
    h+='<p>'+(hh>1+1e-9?'The time is more than 1 hour, so the rate should be smaller than the volume. It is.':(hh<1-1e-9?'The time is less than 1 hour, so the rate should be bigger than the volume. It is.':'The time is 1 hour, so the rate is the same as the volume.'))+'</p>';
    out.innerHTML=h;
  });
  g("iClear").addEventListener("click",function(){g("iV").value="";g("iT").value="";out.innerHTML="";g("iV").focus();});
}

/* ---------- Drip It: mL × drop factor ÷ minutes ---------- */
function initDrip(root){
  var f=root.querySelector("#dripit");if(!f)return;
  var out=f.querySelector(".out");function g(id){return f.querySelector("#"+id);}
  f.addEventListener("submit",function(e){e.preventDefault();
    var v=parseNum(g("dV").value),t=parseNum(g("dT").value),tu=g("dTu").value,df=+g("dF").value;
    if(v===null||t===null){out.innerHTML='<p class="flag">Type both numbers first, with no commas, spaces or units.</p>';return;}
    if(!(v>0)||!(t>0)){out.innerHTML='<p class="flag">Both numbers must be more than zero.</p>';return;}
    var h="",min=t;
    if(tu==="h"){min=t*60;h+='<p>The time is in hours. Change it to minutes first.</p>'+keysHtml([plain(t),"×","60"],plain(min)+" min");}
    var raw=v*df/min,r=half(raw,0);
    h+=keysHtml([plain(v),"×",plain(df),"÷",plain(min)],shown(raw));
    if(Math.abs(raw-r)>1e-9){var nd=+((raw.toFixed(6)).split(".")[1].charAt(0));h+='<p>A drip rate is a whole number. The next digit is <strong>'+nd+'</strong>. That is '+(nd>=5?'5 or more, so round up.':'4 or less, so do not change the last digit you keep.')+'</p>';}
    if(r<1){out.innerHTML=h+'<p class="flag"><strong>Stop.</strong> This is less than one drop a minute. Recheck the volume, the time and the drop factor.</p>';return;}
    h+='<p class="fine"><strong>Rate: '+plain(r)+' drop'+(r===1?'':'s')+'/min</strong>. '+(r<8?'That is about one drop every '+plain(half(60/r,0))+' seconds.':'That is about '+plain(half(r/4,0))+' drops in 15 seconds.')+'</p>';
    if(df===60)h+='<p>With 60-drop tubing, drops a minute is the same number as mL an hour.</p>';
    if(r>60)h+='<p class="flag">More than one drop a second is hard to count. Recheck the drop factor and the time. Is the math right? Then ask two questions. Is this the right tubing? Is a pump needed?</p>';
    out.innerHTML=h;
  });
  g("dClear").addEventListener("click",function(){g("dV").value="";g("dT").value="";out.innerHTML="";g("dV").focus();});
}

/* ---------- Time It: mL ÷ mL/h, hours and minutes, finish time ---------- */
function initTime(root){
  var f=root.querySelector("#timeit");if(!f)return;
  var out=f.querySelector(".out");function g(id){return f.querySelector("#"+id);}
  function two(n){return (n<10?"0":"")+n;}
  f.addEventListener("submit",function(e){e.preventDefault();
    var v=parseNum(g("tV").value),r=parseNum(g("tR").value),st=g("tS").value.trim().replace(":","");
    if(v===null||r===null){out.innerHTML='<p class="flag">Type the volume and the rate first, with no commas, spaces or units.</p>';return;}
    if(!(v>0)||!(r>0)){out.innerHTML='<p class="flag">Both numbers must be more than zero.</p>';return;}
    if(st!==""&&(!/^\d{4}$/.test(st)||+st.slice(0,2)>23||+st.slice(2)>59)){out.innerHTML='<p class="flag">Type the start time on the 24-hour clock, with four digits, such as 0800 or 2130. Or leave it empty.</p>';return;}
    var hrs=v/r,whole=Math.floor(hrs+1e-9),mins=half((hrs-whole)*60,0);
    
    var h=keysHtml([plain(v),"÷",plain(r)],shown(hrs)+" h");
    if(Math.abs(hrs-whole)>1e-9){
      if(whole===0)h+='<p>That is less than 1 hour. Change it into minutes.</p>'+keysHtml(["×","60"],shown(hrs*60)+" min",shown(hrs));
      else h+='<p>Write down the whole hours: <strong>'+whole+'</strong>. Take them off, then change what is left into minutes.</p>'+keysHtml(["−",String(whole)],shown(hrs-whole),shown(hrs))+keysHtml(["×","60"],shown((hrs-whole)*60)+" min",shown(hrs-whole));
      if(Math.abs((hrs-whole)*60-mins)>1e-6)h+='<p>Round the minutes to a whole number.</p>';
    }
    if(mins===60){whole+=1;mins=0;h+='<p>60 minutes is 1 more hour.</p>';}h+='<p class="fine"><strong>Time: '+(whole?whole+' hour'+(whole===1?'':'s'):'')+(whole&&mins?' and ':'')+(mins||!whole?mins+' minute'+(mins===1?'':'s'):'')+'</strong></p>';
    if(st!==""){var tot=(+st.slice(0,2))*60+(+st.slice(2))+whole*60+mins,days=Math.floor(tot/1440),rest=tot%1440;
      h+='<p class="fine"><strong>Finish time: '+two(Math.floor(rest/60))+two(rest%60)+'</strong>'+(days===1?' the next day':(days>1?', '+days+' days later':''))+'. It started at '+esc(st)+'.</p>';}
    out.innerHTML=h;
  });
  g("tClear").addEventListener("click",function(){["tV","tR","tS"].forEach(function(i){g(i).value="";});out.innerHTML="";g("tV").focus();});
}


/* ---------- Scale It: the chapter's example correction scale ---------- */
function initScale(root){
  var f=root.querySelector("#scaleit");if(!f||!D.scale)return;
  var out=f.querySelector(".out");function g(id){return f.querySelector("#"+id);}
  f.addEventListener("submit",function(e){e.preventDefault();
    var bg=parseNum(g("sG").value),mt=g("sM").value.trim(),meal=mt===""?null:parseNum(mt);
    if(bg===null||(mt!==""&&meal===null)){out.innerHTML='<p class="flag">Type the blood glucose first, with no commas, spaces or units. The mealtime dose can be left empty.</p>';return;}
    bg=Math.round(bg*10)/10;if(!(bg>0)||bg>50){out.innerHTML='<p class="flag">That is not a blood glucose reading in mmol/L. Check the number and the unit.</p>';return;}
    if(bg<D.scale.low){out.innerHTML='<p class="flag"><strong>Stop. '+bg.toFixed(1)+' mmol/L is below '+D.scale.low.toFixed(1)+' mmol/L.</strong> This is hypoglycemia. Give no correction or mealtime insulin. Follow your agency’s hypoglycemia protocol and tell the prescriber.</p>';return;}
    var row=null;D.scale.rows.forEach(function(r){if(row===null&&(r.max===null||bg<=r.max+1e-9))row=r;});
    var h='<p>Find the row: <strong>'+bg.toFixed(1)+' mmol/L</strong> is in the row “'+esc(row.label)+'”.</p><p class="fine"><strong>Correction insulin: '+row.units+' unit'+(row.units===1?'':'s')+'</strong></p>';
    if(row.call)h+='<p class="flag">This row also says to call the prescriber.</p>';
    if(meal!==null){h+='<p>Add the mealtime dose. This is only done when both doses are the same insulin.</p>'+keysHtml([plain(meal),"+",String(row.units)],plain(meal+row.units)+" units")+'<p class="fine"><strong>Total to give: '+plain(meal+row.units)+' units</strong>, in an insulin syringe or pen.</p>';}
    h+='<p>This is the example scale from this chapter. A real scale comes from the order.</p>';
    out.innerHTML=h;
  });
  g("sClear").addEventListener("click",function(){g("sG").value="";g("sM").value="";out.innerHTML="";g("sG").focus();});
}

/* ---------- Infuse It: dose ÷ drug in bag × mL in bag, or the weight version ---------- */
function initInfuse(root){
  var f=root.querySelector("#infuseit");if(!f)return;
  var out=f.querySelector(".out"),mode=f.getAttribute("data-mode"),ref=f.getAttribute("data-checks");
  function g(id){return f.querySelector("#"+id);}
  function roundLine(raw,r){if(Math.abs(raw-r)<1e-9)return "";var nd=+((raw.toFixed(6)).split(".")[1].charAt(0));return '<p>A pump rate is a whole number. The next digit is <strong>'+nd+'</strong>. That is '+(nd>=5?'5 or more, so round up.':'4 or less, so do not change the last digit you keep.')+'</p>';}
  f.addEventListener("submit",function(e){e.preventDefault();
    var d=parseNum(g("nD").value),b=parseNum(g("nB").value),v=parseNum(g("nV").value),bu=g("nBu").value,parts=[];
    if(mode==="titr"){
      var w=parseNum(g("nW").value);
      if(w===null||d===null||b===null||v===null){out.innerHTML='<p class="flag">Type every number first, with no commas, spaces or units.</p>';return;}
      if(!(w>0)||!(d>0)||!(b>0)||!(v>0)){out.innerHTML='<p class="flag">Every number must be more than zero.</p>';return;}
      var kg=kgFrom(w,g("nWu").value,parts),mcg=b*MASS[bu],conc=mcg/v;
      parts.push('<p>First, the concentration in mcg/mL.</p>');
      if(bu!=="mcg")parts.push(keysHtml([plain(b),"×",plain(MASS[bu])],plain(mcg)+" mcg in the bag"));
      parts.push(keysHtml([plain(mcg),"÷",plain(v)],shown(conc)+" mcg/mL"));
      var raw=kg*d*60/conc,r=half(raw,0);
      parts.push('<p>Now the weight formula.</p>'+keysHtml([plain(kg),"×",plain(d),"×","60","÷",shown(conc)],shown(raw))+roundLine(raw,r));
      if(!(r>0)){out.innerHTML=parts.join("")+'<p class="flag"><strong>Stop.</strong> This rate is too small to set. Recheck the order, the bag and the weight.</p>';return;}
      if(r>999){out.innerHTML=parts.join("")+'<p class="flag"><strong>Stop. '+plain(r)+' mL/h is more than 999 mL/h.</strong> That is faster than most pumps run. Recheck the units on the order and the bag. Ask.</p>';return;}parts.push('<p class="fine"><strong>Rate: '+plain(r)+' mL/h</strong></p>');
      parts.push('<p>Check it backwards. The pump rate should give you the dose again:</p>'+keysHtml([plain(r),"×",shown(conc),"÷","60","÷",plain(kg)],shown(r*conc/60/kg)+" mcg/kg/min")+(Math.abs(raw-r)>1e-9?'<p>That is close to the '+plain(d)+' mcg/kg/min that was ordered. Rounding the rate moves it a little.</p>':'<p>That matches the order.</p>'));
      parts.push('<p>Now do the survival checks in '+esc(ref)+'.</p>');
      out.innerHTML=parts.join("");return;
    }
    var du=g("nDu").value,min=g("nPer").value==="min";
    if(d===null||b===null||v===null){out.innerHTML='<p class="flag">Type every number first, with no commas, spaces or units.</p>';return;}
    if(!(d>0)||!(b>0)||!(v>0)){out.innerHTML='<p class="flag">Every number must be more than zero.</p>';return;}
    var d2=d,bigU=false,fac=1;
    if(du!==bu){
      if(MASS[du]&&MASS[bu]){bigU=MASS[du]>MASS[bu];fac=bigU?MASS[du]/MASS[bu]:MASS[bu]/MASS[du];d2=bigU?d*fac:d/fac;
        parts.push('<p>The order is in '+esc(du)+' and the bag is in '+esc(bu)+'. Change D to the bag’s unit.</p>'+keysHtml([plain(d),bigU?"×":"÷",plain(fac)],plain(d2)+" "+bu));
      }else{out.innerHTML='<p class="flag"><strong>Stop. The units do not match.</strong> '+esc(du)+' cannot be changed into '+esc(bu)+'. Read the order and the bag again.</p>';return;}
    }
    var raw2=d2/b*v*(min?60:1),r2=half(raw2,0);
    if(min)parts.push('<p>The dose is for each minute, so multiply by 60 at the end.</p>');
    parts.push(keysHtml([plain(d2),"÷",plain(b),"×",plain(v)].concat(min?["×","60"]:[]),shown(raw2))+roundLine(raw2,r2));
    if(!(r2>0)){out.innerHTML=parts.join("")+'<p class="flag"><strong>Stop.</strong> This rate is too small to set. Recheck the order and the bag.</p>';return;}
    if(r2>999){out.innerHTML=parts.join("")+'<p class="flag"><strong>Stop. '+plain(r2)+' mL/h is more than 999 mL/h.</strong> That is faster than most pumps run. Recheck the units on the order and the bag. Ask.</p>';return;}parts.push('<p class="fine"><strong>Rate: '+plain(r2)+' mL/h</strong></p>');
    var back=r2/v*b;
    parts.push('<p>Check it backwards. The pump rate should give you the dose again:</p>'+keysHtml([plain(r2),"÷",plain(v),"×",plain(b)],shown(back)+" "+bu+" each hour")+(min?keysHtml(["÷","60"],shown(back/60)+" "+bu+" each minute",shown(back)):"")+(du!==bu?keysHtml([bigU?"÷":"×",plain(fac)],shown(bigU?(min?back/60:back)/fac:(min?back/60:back)*fac)+" "+du+" each "+(min?"minute":"hour"),shown(min?back/60:back)):"")+(Math.abs(raw2-r2)>1e-9?'<p>Rounding the rate moves it a little.</p>':''));
    parts.push('<p>Now do the survival checks in '+esc(ref)+'.</p>');
    out.innerHTML=parts.join("");
  });
  g("nClear").addEventListener("click",function(){["nW","nD","nB","nV"].forEach(function(i){if(g(i))g(i).value="";});out.innerHTML="";(g("nW")||g("nD")).focus();});
}


/* ---------- Balance It: add intake, add output, subtract ---------- */
function initBalance(root){
  var f=root.querySelector("#balanceit");if(!f)return;
  var out=f.querySelector(".out");function g(id){return f.querySelector("#"+id);}
  function list(t){var a=t.trim().split(/[\s+]+/).filter(function(x){return x!=="";}),n=[];for(var i=0;i<a.length;i++){var v=/,/.test(a[i])?null:parseNum(a[i]);if(v===null||v<0)return null;n.push(v);}return n;}
  function sum(a){return a.reduce(function(x,y){return x+y;},0);}
  function row(a,total){var parts=[];a.forEach(function(v,i){if(i)parts.push("+");parts.push(plain(v));});return a.length>1?keysHtml(parts,plain(total)+" mL"):'<p>'+plain(total)+' mL</p>';}
  f.addEventListener("submit",function(e){e.preventDefault();
    var I=list(g("bI").value),O=list(g("bO").value);
    if(I===null||O===null||!I.length||!O.length){out.innerHTML='<p class="flag">Type the amounts in mL, with a space between each one. No commas and no units.</p>';return;}
    var ti=sum(I),to=sum(O),bal=ti-to;
    var h='<p>Total intake:</p>'+row(I,ti)+'<p>Total output:</p>'+row(O,to)+'<p>Balance:</p>'+keysHtml([plain(ti),"−",plain(to)],(bal<0?"−":"")+plain(Math.abs(bal))+" mL");
    if(Math.abs(bal)<1e-9)h+='<p class="fine"><strong>Balance: 0 mL.</strong> Intake and output are the same.</p>';
    else if(bal>0)h+='<p class="fine"><strong>Balance: +'+plain(bal)+' mL.</strong> A positive balance. More went in than came out.</p>';
    else h+='<p class="fine"><strong>Balance: −'+plain(-bal)+' mL.</strong> A negative balance. More came out than went in.</p>';
    h+='<p>Now do the survival checks in 14.5.</p>';
    out.innerHTML=h;
  });
  g("bClear").addEventListener("click",function(){g("bI").value="";g("bO").value="";out.innerHTML="";g("bI").focus();});
}

/* ---------- page renderers ---------- */
function renderHome(box){
  var first=P[1]?P[1].id:"home",nq=D.questions.length,nt=D.terms.length;
  var h='<div class="osn-open">'+'<p class="osn-kicker">'+esc(M.book)+'</p><h1 class="osn-h1">'+esc(chLabel)+'</h1>'+
    '<p class="osn-by">'+[M.author,M.org,M.version,M.licence].filter(Boolean).map(esc).join(" · ")+'</p>'+
    '<p class="osn-x-row"><a class="osn-x-btn primary" href="#'+esc(first)+'">Start reading →</a>'+
    (M.tool&&byId[M.tool.id]?'<a class="osn-x-btn" href="#'+esc(M.tool.id)+'">'+esc(M.tool.label)+' tool</a>':'')+
    (byId.practice?'<a class="osn-x-btn" href="#practice">Practice questions</a>':'')+
    (M.sheet&&!byId.summary?'<a class="osn-x-btn" href="'+esc(M.sheet)+'">Formula sheet</a>':'')+
    (byId.summary?'<a class="osn-x-btn" href="#summary">Survival card</a>':'')+(M.gloss?'<a class="osn-x-btn" href="'+esc(M.gloss)+'">Glossary</a>':'')+'</p>';
  (M.intro||[]).forEach(function(t){h+='<p class="osn-lead">'+esc(t)+'</p>';});
  
  if(M.outcomes)h+='<div class="osn-outcomes">'+M.outcomes+'</div>';
  h+='<details class="osn-howto"><summary>How to use this chapter</summary><ul class="osn-how">'+
    (M.how?M.how.map(function(t){return '<li>'+t+'</li>';}).join(""):(
    '<li>Read the pages in order. Each one is short.</li>'+
    '<li>Keep your calculator beside you. Press the keys as you read each example.</li>'+
    (M.tool?'<li>Practise with the <strong>'+esc(M.tool.label)+'</strong> tool.</li>':'')+
    '<li>Do Practice Set 1 when you finish reading. Save the other practice pages for another day. There are '+nq+' questions in all, and each one shows the full solution after you answer.</li>'+
    (nt?'<li>Study the '+nt+' key terms as flashcards.</li>':'')))+
    '<li>Your progress and answers are saved in this browser on this device only.</li></ul></details>';
  h+='<h2 class="osn-h2">In this chapter</h2><ul class="osn-toc">'+P.filter(function(p){return p.id!=="home";}).map(function(p){return '<li><a href="#'+esc(p.id)+'">'+esc(p.title)+'</a></li>';}).join("")+'</ul></div>';
  box.innerHTML=h;
}
function renderTerms(box){
  var terms=D.terms.slice().sort(function(a,b){return a.t.localeCompare(b.t);});
  box.innerHTML='<h2>Key Terms</h2><p>Use the flashcards to test yourself. Select a card (or press Enter or Space) to flip it. Mark terms you are still learning to review them on their own.</p>';
  var filt=el("div",{class:"fc-filter",role:"group","aria-label":"Which cards to show"});
  var bAll=el("button",{type:"button",class:"btn alt","aria-pressed":"true"},"All");var bL=el("button",{type:"button",class:"btn alt","aria-pressed":"false"},"Still learning");
  filt.appendChild(bAll);filt.appendChild(bL);box.appendChild(filt);
  var card=el("button",{type:"button",class:"flash","aria-live":"polite"});box.appendChild(card);
  var count=el("p",{class:"fc-count"});box.appendChild(count);
  var nav=el("div",{class:"fc-nav"});var prev=el("button",{type:"button",class:"btn alt"},"← Previous");var mark=el("button",{type:"button",class:"btn alt"},"");var got=el("button",{type:"button",class:"btn alt"},"Got it");var next=el("button",{type:"button",class:"btn"},"Next →");
  [prev,mark,got,next].forEach(function(b){nav.appendChild(b);});box.appendChild(nav);
  var only=false,idx=0,flipped=false;
  function list(){return only?terms.filter(function(t){return S.learn[t.t];}):terms;}
  function draw(){var L=list();if(!L.length){card.innerHTML='<span class="def">No cards marked “Still learning” yet.</span>';count.textContent="";mark.hidden=got.hidden=true;return;}
    mark.hidden=got.hidden=false;if(idx>=L.length)idx=0;var t=L[idx];
    card.innerHTML=flipped?'<span class="side-lbl">Definition</span><span class="def">'+esc(t.d)+'</span>':'<span class="side-lbl">Term</span><span class="term">'+esc(t.t)+'</span>';
    card.setAttribute("aria-label",(flipped?"Definition: "+t.d:"Term: "+t.t)+". Select to flip.");
    count.textContent="Card "+(idx+1)+" of "+L.length+(S.learn[t.t]?" · marked still learning":"");
    mark.textContent=S.learn[t.t]?"Unmark":"Still learning";}
  card.addEventListener("click",function(){flipped=!flipped;draw();});
  next.addEventListener("click",function(){idx=(idx+1)%Math.max(1,list().length);flipped=false;draw();});
  prev.addEventListener("click",function(){var n=Math.max(1,list().length);idx=(idx-1+n)%n;flipped=false;draw();});
  mark.addEventListener("click",function(){var t=list()[idx];if(!t)return;if(S.learn[t.t])delete S.learn[t.t];else S.learn[t.t]=1;save();draw();});
  got.addEventListener("click",function(){var t=list()[idx];if(t&&S.learn[t.t]){delete S.learn[t.t];save();}idx=(idx+1)%Math.max(1,list().length);flipped=false;draw();});
  function setF(v){only=v;idx=0;flipped=false;bAll.setAttribute("aria-pressed",v?"false":"true");bL.setAttribute("aria-pressed",v?"true":"false");draw();}
  bAll.addEventListener("click",function(){setF(false);});bL.addEventListener("click",function(){setF(true);});
  draw();
  box.appendChild(el("h3",null,"Glossary"));var dl=el("dl",{class:"gloss"});
  terms.forEach(function(t){dl.appendChild(el("dt",null,esc(t.t)));dl.appendChild(el("dd",null,esc(t.d)));});box.appendChild(dl);
}
function renderQuestions(box,p){
  box.innerHTML="<h2>"+esc(p.title)+"</h2>";
  var line=el("p",{class:"scoreline"});
  function upd(){var done=p.qids.filter(function(id){return S.ans[id];}).length;line.textContent="Score: "+score(p)+" of "+p.qids.length+" correct ("+done+" answered)";buildToc(p.id);meter();}
  box.appendChild(line);
  var body=el("div");body.innerHTML=p.html||"";box.appendChild(body);
  p.qids.forEach(function(id){var q=QS[id];if(!q)return;if(q.lead)box.appendChild(el("div",{class:"sm-lead"},q.lead));box.appendChild(q.type==="num"?renderNum(q,upd):renderQ(q,upd));});
  upd();
  var after=P[p.i+1];if(after&&(after.kind==="questions"||after.id==="after"))return;   /* more practice in this chapter: the pager leads on */
  var nx=el("p",{class:"osn-x-row"},(M.next?'<a class="osn-x-btn primary" href="'+esc(M.next.href)+'">'+esc(M.next.label)+' →</a>':'')+'<a class="osn-x-btn" href="'+esc(M.toc)+'">All chapters</a>');
  box.appendChild(nx);
}
function renderAbout(box){
  box.innerHTML='<h2>About This Book</h2>'+
  '<p><strong>'+esc(M.book)+'</strong> is an open textbook of medication math for practical nursing and registered nursing students in Canada. It has two goals. You survive your training. Your patients survive because you check every calculation.</p>'+
  '<p>The book assumes you always have a calculator. Most chapters teach one formula. Every chapter shows which keys to press and ends with safety checks. Every chapter is written from scratch.</p>'+
  '<h3>Author</h3><p>'+esc(M.author)+', Professor of Nursing. '+esc(M.org)+', <a href="https://opensourcenursing.ca">opensourcenursing.ca</a>.</p>'+
  '<h3>This chapter</h3><p>'+esc(chLabel)+'. '+esc(M.version)+'.</p>'+
  (M.notes?'<h3>About the examples</h3>'+M.notes:'')+
  (M.making||'')+
  '<h3>Licence</h3><p>This work is licensed under a <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)</a> licence. You may share and adapt it for non-commercial purposes, with attribution, under the same licence.</p>'+
  '<h3>Accessibility</h3><p>This chapter is designed to meet the Accessibility for Ontarians with Disabilities Act (AODA) and WCAG 2.1 Level AA: semantic headings and landmarks, keyboard operation of every control, visible focus, text alternatives, and colour contrast that meets AA in light and dark themes. If you find a barrier, please email <a href="mailto:andrew@opensourcenursing.ca">andrew@opensourcenursing.ca</a>.</p>'+
  '<h3>How to cite this book (APA 7)</h3><p class="refs" style="padding-left:2.2em;text-indent:-2.2em">Lee, A. (2026). <em>Survival math: A Canadian open text</em>. Open Source Nursing. https://opensourcenursing.ca/Survival_Math/</p>'+
  '<h3>Disclaimer</h3><p>This text supports nursing education. The drugs, doses and strengths in the examples are for practice only. The practice tools are learning tools and must not be used for patient care. Nothing here replaces clinical judgment, agency policy, the product label in your hand, or the orders of the most responsible provider.</p>'+
  '<h3>Contact &amp; errata</h3><p><a href="mailto:andrew@opensourcenursing.ca">andrew@opensourcenursing.ca</a></p>'+
  (M.refs?'<h3>References</h3>'+M.refs:'');
}

/* ---------- router ---------- */
var pageBox=document.getElementById("page"),pager=document.getElementById("pager"),mainEl=document.getElementById("main");
var pendingMark="",booted=false;
function go(){
  var id=decodeURIComponent((location.hash||"#home").slice(1));var p=byId[id];
  if(!p){var t=document.getElementById(id);if(t&&pageBox.contains(t)){t.scrollIntoView();return;}p=byId.home;}
  pageBox.innerHTML="";
  var crumb=el("p",{class:"crumb"},esc(chLabel)+" · "+esc(group(p)));
  var box=el("div");
  if(p.kind==="home")renderHome(box);
  else if(p.kind==="terms")renderTerms(box);
  else if(p.kind==="questions")renderQuestions(box,p);
  else if(p.kind==="about")renderAbout(box);
  else box.innerHTML=p.html;
  if(p.kind!=="home")pageBox.appendChild(crumb);
  pageBox.appendChild(box);
  initPlug(box);initPlugMl(box);initDose(box);initRange(box);initRate(box);initDrip(box);initTime(box);initScale(box);initInfuse(box);initBalance(box);initRound(box);initConvert(box);initFind(box);
  S.read[p.id]=1;save();
  var prev=P[p.i-1],next=P[p.i+1];pager.innerHTML=(prev?'<a href="#'+prev.id+'" rel="prev"><small>Previous</small>'+esc(prev.title)+'</a>':'<span></span>')+(next?'<a href="#'+next.id+'" rel="next"><small>Next</small>'+esc(next.title)+'</a>':'');
  buildToc(p.id);meter();closeMenu();syncDark();
  document.title=(p.kind==="home"?chLabel:p.title+" · "+chLabel)+" · "+M.book;
  if(pendingMark){highlight(pageBox,pendingMark);var m=pageBox.querySelector("mark");if(m)m.scrollIntoView({block:"center"});pendingMark="";}
  else window.scrollTo(0,0);
  var hd=pageBox.querySelector("h1,h2");if(!booted)booted=true;else if(hd){hd.setAttribute("tabindex","-1");hd.focus({preventScroll:true});}else mainEl.focus({preventScroll:true});
}
window.addEventListener("hashchange",go);
var skipA=document.querySelector("a.skip");if(skipA)skipA.addEventListener("click",function(e){e.preventDefault();mainEl.focus();mainEl.scrollIntoView();});

/* ---------- search ---------- */
var IDX=P.map(function(p){var txt=strip(p.html);
  if(p.qids)txt+=" "+p.qids.map(function(id){var q=QS[id];return q?strip(q.lead)+" "+strip(q.stem)+" "+(q.opts||[]).map(strip).join(" ")+" "+strip(q.rat):"";}).join(" ");
  if(p.kind==="terms")txt+=" "+D.terms.map(function(t){return t.t+" "+t.d;}).join(" ");
  return {p:p,t:txt};});
var qIn=document.getElementById("q"),res=document.getElementById("results");
function rxEsc(s){return s.replace(/[.*+?^${}()|[\]\\]/g,"\\$&");}
qIn.addEventListener("input",function(){
  var v=qIn.value.trim(),rc=document.getElementById("resCount");res.innerHTML="";if(rc)rc.textContent="";if(v.length<2)return;
  var rx=new RegExp(rxEsc(v),"i"),n=0;
  IDX.forEach(function(it){var m=it.t.search(rx);if(m<0)return;n++;
    var s=Math.max(0,m-40),snip=it.t.slice(s,m+v.length+60);
    var li=el("li");var a=el("a",{href:"#"+it.p.id});
    a.innerHTML="<strong>"+esc(it.p.title)+"</strong>"+(s>0?"…":"")+esc(snip).replace(new RegExp(rxEsc(esc(v)),"ig"),function(x){return "<mark>"+x+"</mark>";})+"…";
    a.addEventListener("click",function(e){pendingMark=v;if(location.hash==="#"+it.p.id){e.preventDefault();go();}});
    li.appendChild(a);res.appendChild(li);});
  if(rc)rc.textContent=n?n+(n>1?" pages match.":" page matches."):"No matches.";
});
function highlight(root,term){
  var rx=new RegExp(rxEsc(term),"ig"),rt=new RegExp(rxEsc(term),"i");var walker=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(n){if(n.parentNode&&n.parentNode.closest("svg"))return NodeFilter.FILTER_REJECT;return n.parentNode&&/^(SCRIPT|STYLE|MARK|INPUT|BUTTON)$/.test(n.parentNode.nodeName)?NodeFilter.FILTER_REJECT:(rt.test(n.nodeValue)?NodeFilter.FILTER_ACCEPT:NodeFilter.FILTER_SKIP);}});
  var nodes=[];while(walker.nextNode())nodes.push(walker.currentNode);
  nodes.forEach(function(n){rx.lastIndex=0;var f=document.createDocumentFragment(),last=0,m,s=n.nodeValue;
    while((m=rx.exec(s))){f.appendChild(document.createTextNode(s.slice(last,m.index)));var mk=document.createElement("mark");mk.textContent=m[0];f.appendChild(mk);last=m.index+m[0].length;}
    f.appendChild(document.createTextNode(s.slice(last)));n.parentNode.replaceChild(f,n);});
}

/* Figures: "Enlarge figure" makes a figure wider than a small screen so its labels are easy to read; scroll sideways to see it all. */
document.addEventListener("click",function(e){
  var t=e.target.closest?e.target.closest(".sm-figzoom, .sm-fig .sm-svg"):null;if(!t)return;
  var f=t.closest(".sm-fig"),b=f.querySelector(".sm-figzoom");if(!b||getComputedStyle(b).display==="none")return;
  var on=f.classList.toggle("zoom");b.textContent=on?"Shrink figure":"Enlarge figure";if(on)f.setAttribute("tabindex","0");else f.removeAttribute("tabindex");
});

applyTheme();
go();
})();

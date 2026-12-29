/* The scripts of the chapters, one after the other (_tools/shared_code.py). One that fails does not stop the next. */
var OSN_PAGE = JSON.parse(document.getElementById("osn-page").textContent);
/*#*/
if(OSN_PAGE.not.indexOf("") < 0) try{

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
function signed(q){return (q.neg?(q.ans<0?"−":"+"):"")+wr(tidyNum(Math.abs(q.ans)));}   /* a fluid balance shows its sign */
function renderNum(q,onChange){
  function num(t){var m=q.neg&&String(t||"").trim().match(/^[-−–]\s*(.*)$/),v=parseNum(m?m[1]:t,q.unit);return m&&v!==null?-v:v;}
  var card=el("div",{class:"qcard",id:"q-"+q.id});
  var lg=el("p",{id:"lg-"+q.id,style:"font-weight:700;margin:0 0 .6rem"});lg.innerHTML=qLegend(q);card.appendChild(lg);
  var row=el("div",{class:"numrow"});
  var lab=el("label",{for:"in-"+q.id},"Your answer to Q"+q.n+":");
  var inp=el("input",{type:"text",inputmode:q.neg?"text":"decimal",autocomplete:"off",id:"in-"+q.id,"aria-describedby":"lg-"+q.id+" u-"+q.id});
  var unit=el("span",{class:"unit",id:"u-"+q.id},esc(q.unit));
  row.appendChild(lab);row.appendChild(inp);row.appendChild(unit);card.appendChild(row);
  var act=el("div",{class:"qactions"});var chk=el("button",{type:"button",class:"btn"},"Check answer");var rst=el("button",{type:"button",class:"btn alt"},"Try again");rst.hidden=true;
  act.appendChild(chk);act.appendChild(rst);card.appendChild(act);
  var fb=el("div",{class:"fb",tabindex:"-1"});fb.hidden=true;card.appendChild(fb);
  function show(text){
    var v=num(text),ok=v!==null&&Math.abs(v-q.ans)<1e-6;
    inp.value=text;inp.disabled=true;
    var note="",tok=(text.trim().replace(/^(\d*),(\d{1,2})(?!\d)/,"$1.$2").match(/^[\d.]+/)||[""])[0];
    if(ok&&/^\./.test(tok))note='<p>One fix: write <strong>'+tidyNum(q.ans)+'</strong>, not <strong>'+esc(tok)+'</strong>. Always put a zero in front of the decimal point.</p>';
    else if(ok&&/\..*0$/.test(tok))note='<p>One fix: write <strong>'+tidyNum(q.ans)+'</strong>, not <strong>'+esc(tok)+'</strong>. Never leave a zero at the end after a decimal point.</p>';
    else if(!ok&&v!==null&&q.raw!=null){var adp=(tidyNum(q.ans).split(".")[1]||"").length;if((tok.split(".")[1]||"").length>adp&&Math.abs(v-q.raw)<0.5*Math.pow(10,-adp)+1e-9)note='<p>Your math is right. Now round it, as the solution below shows.</p>';}
    if(!ok&&!note&&v){var why=slipOf(q,v,(tok.split(".")[1]||"").length);if(why)note='<p><strong>What probably went wrong:</strong> '+why+'</p>';}
    fb.className="fb "+(ok?"ok":"no");fb.hidden=false;
    fb.innerHTML='<p class="verdict">'+(ok?"Correct.":"Not quite.")+' Answer: '+signed(q)+' '+esc(q.unit)+'</p>'+note+'<div class="sol">'+q.rat+'</div>';
    chk.hidden=true;rst.hidden=false;
  }
  function check(){var t=inp.value;if(num(t)===null){fb.className="fb";fb.hidden=false;fb.innerHTML="<p>This answer is in <strong>"+esc(q.unit)+"</strong>. Type just the number, such as 2 or 0.5. No commas, and no other unit.</p>";inp.setAttribute("aria-invalid","true");fb.focus();return;}inp.removeAttribute("aria-invalid");
    S.ans[q.id]={sel:[t],ok:Math.abs(num(t)-q.ans)<1e-6};save();show(t);if(onChange)onChange();fb.focus();}
  chk.addEventListener("click",check);
  inp.addEventListener("keydown",function(e){if(e.key==="Enter"){e.preventDefault();check();}});
  rst.addEventListener("click",function(){delete S.ans[q.id];save();inp.disabled=false;inp.value="";fb.hidden=true;chk.hidden=false;rst.hidden=true;if(onChange)onChange();inp.focus();});
  if(S.ans[q.id])show(S.ans[q.id].sel[0]);
  return card;
}

/* ---------- Plug It In: the chapter formula with your own numbers ---------- */
var MASS={mcg:1,mg:1000,g:1000000};
function keysHtml(parts,res,start){
  return '<div class="keys" role="img" aria-label="Calculator keys'+(start?', carrying on from '+esc(start)+' on the screen':'')+': '+esc(parts.join(" "))+' equals '+esc(res)+'">'+(start?'<span class="scr">Screen: '+esc(start)+'</span>':'')+parts.map(function(p){return '<kbd'+(/^[÷×−+=]$/.test(p)?' class="op"':'')+'>'+esc(p)+'</kbd>';}).join("")+'<span class="eq"><kbd class="op">=</kbd><span class="res">'+esc(res)+'</span></span></div>';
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
  var RULE={liquid:{u:"mL"},pump:{u:"mL/h",dp:0,t:"An IV pump rate: keep a whole number. Adult fluid rates are usually set in whole mL/h."},drops:{u:"drops/min",dp:0,t:"A gravity drip rate: keep a whole number. You cannot count part of a drop."},kg:{u:"kg",dp:1,t:"A weight changed from pounds: keep one decimal place."},milk:{u:"mL",dp:0,t:"A baby’s feed by tube: keep a whole number. Units differ, so follow your unit’s rule."},min:{u:"minutes",dp:0,t:"Minutes of infusion time: keep a whole number. A clock does not show part of a minute."}};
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
    var vt=g("mV")?g("mV").value.trim():"",vh=vt===""?null:parseNum(vt);if(vt!==""&&!(vh>0)){out.innerHTML='<p class="flag">Type the amount in one vial as a number, with no commas, spaces or units. Or leave it empty.</p>';return;}
    var raw=d/h*q,rs=plain(raw),dp=raw<1-1e-12?2:1,dec=(rs.split(".")[1]||"");
    var res=Number(Math.round(Number(rs+"e"+dp))+"e-"+dp),long=dec.length>4;
    var html=keysHtml([plain(d),"÷",plain(h),"×",plain(q)],screen(raw));
    if(dec.length>dp){var next=+dec.charAt(dp);
      html+='<p>'+(dp===1?'The dose is 1 mL or more, so keep one decimal place.':'The dose is under 1 mL, so keep two decimal places.')+' The next digit is <strong>'+next+'</strong>. That is '+(next>=5?'5 or more, so round up.':'4 or less, so do not change the last digit you keep.')+'</p>';}
    if(!(res>0)){out.innerHTML=html+'<p class="flag"><strong>Stop.</strong> This amount is too small to measure. Recheck the order, the label and your units.</p>';return;}
    html+='<p><strong>Amount to give: '+plain(res)+' mL</strong></p>';
    html+='<p>'+(d>h?'D is bigger than H, so the answer must be more than '+plain(q)+' mL. It is.':(d<h?'D is smaller than H, so the answer must be less than '+plain(q)+' mL. It is.':'D is the same as H, so the answer is Q.'))+'</p>';
    var flags=[],notes=[];
    if(vh!==null){var pv=clean(d/vh),nv2=Math.ceil(pv-1e-9);
      html+="<p>How many vials? Dose ÷ amount in one vial:</p>"+keysHtml([plain(d),"÷",plain(vh)],screen(pv))+"<p><strong>"+(nv2>1?"Mix "+plain(nv2)+" vials.</strong>"+(pv<nv2-1e-9?" You cannot open part of a vial, so always round up.":"")+" Mix each one by itself.":"One vial is enough.</strong>")+"</p>";
      if(nv2>1)flags.push("A dose that needs more than one vial is a red flag: Stop. Recheck. Ask. With powder vials it is often right.");}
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
  g("mClear").addEventListener("click",function(){["mD","mH","mQ","mV"].forEach(function(i){if(g(i))g(i).value="";});out.innerHTML="";g("mD").focus();});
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
    if(meal!==null){var tot=clean(meal+row.units);h+='<p>Add the mealtime dose. This is only done when both doses are the same insulin.</p>'+keysHtml([plain(meal),"+",String(row.units)],plain(tot)+" units")+(tot>25?'<p class="flag"><strong>'+plain(tot)+' units is a large mealtime dose. Stop. Recheck. Ask.</strong> Read the mealtime dose on the order again. A slipped decimal point can make a dose ten times too big.</p>':
      tot%1?'<p class="flag"><strong>'+plain(tot)+' is not a whole number of units.</strong> Read the mealtime dose on the order again. If that is what it says, ask.</p>':'<p class="fine"><strong>Total to give: '+plain(tot)+' unit'+(tot===1?'':'s')+'</strong>, in an insulin syringe or pen.</p>');}
    h+='<p>This is the example scale from this chapter. A real scale comes from the order.</p>';
    out.innerHTML=h;
  });
  g("sClear").addEventListener("click",function(){g("sG").value="";g("sM").value="";out.innerHTML="";g("sG").focus();});
}

/* ---------- Infuse It: dose ÷ drug in bag × mL in bag, or the weight version ---------- */
function initMeal(root){
  var f=root.querySelector("#mealit");if(!f)return;
  var out=f.querySelector(".out"),ids=["mC","mR","mG","mT","mF"];function g(id){return f.querySelector("#"+id);}
  function flag(t){return '<p class="flag">'+t+'</p>';}
  function un(x){return plain(x)+" unit"+(Math.abs(x-1)<1e-9?"":"s");}
  function ut(x){return shown(x)+" unit"+(Math.abs(x-1)<1e-9?"":"s");}
  function whole(x){return Math.abs(x-Math.round(x))<1e-6;}
  f.addEventListener("submit",function(e){e.preventDefault();
    var v=ids.map(function(i){return /^\s*-/.test(g(i).value)?-1:parseNum(g(i).value);}),c=v[0],r=v[1],bg=v[2],t=v[3],k=v[4];
    if(v.some(function(x){return x===null;})){out.innerHTML=flag("Type all five numbers, with no commas, spaces or units.");return;}
    if(c<0){out.innerHTML=flag("Carbohydrate cannot be less than 0.");return;}
    if(!(r>0)||!(k>0)){out.innerHTML=flag("The ratio and the correction factor must be more than 0. Check the order.");return;}
    if(!(bg>0)||bg>50||t<4||t>15){out.innerHTML=flag("That is not a blood glucose or a target in mmol/L. Check the number and the unit.");return;}
    bg=Math.round(bg*10)/10;
    if(bg<4){out.innerHTML=flag("<strong>Stop. "+bg.toFixed(1)+" mmol/L is below 4.0 mmol/L.</strong> This is hypoglycemia. Do not give mealtime or correction insulin now. Follow your agency’s hypoglycemia protocol and tell the prescriber.");return;}
    var food=c/r,up=clean(bg-t),cor=up>1e-9?up/k:0,sum=clean(food+cor);
    var h="<p><b>For the food:</b></p>"+keysHtml([plain(c),"÷",plain(r)],ut(food));
    if(cor)h+="<p><b>For the high blood glucose:</b></p>"+keysHtml([plain(bg),"−",plain(t),"=","÷",plain(k)],ut(cor));
    else h+="<p><b>No correction.</b> "+bg.toFixed(1)+" mmol/L is not above the target of "+plain(t)+"."+(up<-1e-9?" Some orders tell you to take units off the food dose. Follow the order.":"")+"</p>";
    if(cor)h+="<p><b>Add them:</b></p>"+keysHtml([shown(food),"+",shown(cor)],ut(sum));
    if(cor)h+="<p><b>Check it backwards:</b> "+shown(cor)+" × "+plain(k)+" = "+plain(clean(up))+", and "+plain(bg)+" − "+plain(clean(up))+" = "+plain(t)+". That is the target.</p>";
    if(sum<1e-9)h+="<p><strong>No insulin to give for this meal.</strong></p>";
    else if(sum>25)h+=flag("<strong>"+shown(sum)+" units is a large mealtime dose. Stop. Recheck. Ask.</strong> Read the grams and the ratio again. A slipped decimal point can make a dose ten times too big.");
    else if(whole(sum))h+='<p class="fine"><strong>Total to give: '+un(Math.round(sum))+'</strong>, in an insulin syringe or pen.</p>';
    else h+=flag("<strong>"+shown(sum)+" is not a whole number of units.</strong> The order or your agency’s policy says how to round. Do not choose for yourself.");
    var hi=0;if(D.scale)D.scale.rows.forEach(function(x,n){if(x.call&&!hi&&n)hi=D.scale.rows[n-1].max;});
    if(hi&&bg>hi)h+=flag("<strong>"+bg.toFixed(1)+" mmol/L is very high.</strong> Follow the order and your agency’s policy, and tell the prescriber.");
    h+="<p>Is the patient really going to eat? Was rapid-acting insulin given in the last few hours? If you are not sure, ask before you give it.</p>";
    out.innerHTML=h;
  });
  g("mClear").addEventListener("click",function(){ids.forEach(function(i){g(i).value="";});out.innerHTML="";g("mC").focus();});
}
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
/* ---------- Endless Practice: the page picks a drug, a label and a number, and works out the answer ---------- */
var STEP={"mg>mcg":["×",1000],"mcg>mg":["÷",1000],"g>mg":["×",1000],"mg>g":["÷",1000],"L>mL":["×",1000],"mL>L":["÷",1000]};
function clean(x){return parseFloat(x.toPrecision(12));}
function change(v,a,b){var s=STEP[a+">"+b];return clean(s[0]==="×"?v*s[1]:v/s[1]);}
/* numbers as this book writes them: a narrow gap from 10 000 up, and a gap before the unit */
function wr(x){var t=typeof x==="string"?x:plain(x);return /^\d{5,}$/.test(t)?t.replace(/\B(?=(\d{3})+$)/g,"\u00a0"):t;}
function nu(x,u){return wr(x)+"\u00a0"+u;}
function digitLine(raw,dp){var nd=+(raw.toFixed(6).split(".")[1].charAt(dp));return "The next digit is "+nd+". That is "+(nd>=5?"5 or more, so round up.":"4 or less, so do not change the last digit you keep.");}
function roundMl(raw){var dp=raw<1-1e-12?2:1,a=half(raw,dp);return {ans:a,txt:Math.abs(raw-a)<1e-9?"":"<p><b>Round:</b> "+(dp===1?"The dose is 1 mL or more, so keep one decimal place. ":"The dose is under 1 mL, so keep two decimal places. ")+digitLine(raw,dp)+"</p>"};}
function roundPump(raw){var a=half(raw,0);return {ans:a,txt:Math.abs(raw-a)<1e-9?"":"<p><b>Round:</b> A pump rate is a whole number. "+digitLine(raw,0)+"</p>"};}
function matchUnits(d,du,hu){return du===hu?"":"<p><b>Match the units:</b> the order is in "+du+" and the label is in "+hu+".</p>"+keysHtml([plain(d),STEP[du+">"+hu][0],String(STEP[du+">"+hu][1])],plain(change(d,du,hu))+" "+hu);}
function sizeLine(d,h,q,u){var one=nu(q,u);return "<p><b>Check:</b> "+(Math.abs(d-h)<1e-9?"D and H are the same, so the answer is "+one+".":d>h?"D is bigger than H, so the answer is more than "+one+". It is.":"D is smaller than H, so the answer is less than "+one+". It is.")+"</p>";}
/* A common slip leaves its own number behind. q.slips: [the number it gives, what the student did], the most likely one first */
function slipOf(q,v,dp){
  var a=q.slips||[];for(var i=0;i<a.length;i++){var s=a[i][0];if(Math.abs(s-v)<1e-9||Math.abs(half(s,dp)-v)<1e-9&&Math.abs(s-v)<.11*s)return a[i][1];}
  if(q.ans>0)for(var p=10;p<=1000;p*=10)if(Math.abs(v-q.ans*p)<1e-9*p||Math.abs(v*p-q.ans)<1e-9*p)return "The digits are right, but the decimal point is in the wrong place. Your answer is "+nu(p,"times")+" too "+(v>q.ans?"big":"small")+".";
  return "";
}
/* the slips that fit D ÷ H × Q: d is in the unit of the order (du), d2 in the unit of the label */
function slipsDHQ(d,d2,h,q,du,hu,t){
  t=t||1;var a=[];
  if(du!==hu){a.push([d/h*q*t,"You did not match the units. The order is in "+du+" and the label is in "+hu+". Change D first."]);
    var w=STEP[du+">"+hu];a.push([(w[0]==="×"?d/w[1]:d*w[1])/h*q*t,"You changed the units the wrong way. To go from "+du+" to "+hu+", "+(w[0]==="×"?"multiply":"divide")+" by "+w[1]+"."]);}
  if(t!==1)a.push([d2/h*q,"You left out × 60. The order is for each minute, and the pump needs mL for each hour."]);
  if(q!==1)a.push([d2/h*t,"You left out Q. After D ÷ H, multiply by "+plain(q)+"."]);
  a.push([h/d2*q*t,"You typed H ÷ D. Start with D, the dose on the order."]);
  return a;
}
/* Estimate first: is the answer less than Q, the same as Q, or more than Q? */
function estOf(d,h,hu,q,u){return {side:Math.abs(d-h)<1e-9?0:d>h?1:-1,one:nu(q,u),d:nu(d,hu),h:nu(h,hu)};}
function estimate(E){
  var box=el("div",{class:"est",role:"group","aria-label":"Estimate first"}),say=el("p",{class:"est-say","aria-live":"polite"});
  box.appendChild(el("p",{},"<strong>Estimate first.</strong> Will the answer be less than "+E.one+", the same, or more?"));
  var row=el("div",{class:"qactions"}),bs=[[-1,"Less"],[0,"The same"],[1,"More"]].map(function(c){
    var b=el("button",{type:"button",class:"btn alt","aria-pressed":"false"},c[1]);
    b.addEventListener("click",function(){
      var ok=c[0]===E.side;bs.forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false");});
      say.innerHTML=ok?"<strong>Yes.</strong> D is "+E.d+" and H is "+E.h+". Now work it out, and see if it matches.":"<strong>Look again.</strong> D is "+E.d+" and H is "+E.h+". Is D smaller than H, the same, or bigger?";
    });row.appendChild(b);return b;});
  box.appendChild(row);box.appendChild(say);return box;
}
function drillItem(G,k,i,j){
  var L=G[k][i],o={k:k},r,raw,d,h="";
  function glue(s){return s.replace(/(\d) (?=[A-Za-z])/g,"$1\u00a0");}   /* a number stays with its unit */
  function oh(order,label,say){return "Order: <strong>"+glue(order)+"</strong>. "+(say||"Label")+": <strong>"+glue(label)+"</strong>. ";}
  if(k==="conv"){
    var v=L[0][j],a=L[1],b=L[2];o.unit=b;
    if(a==="lb"){raw=v/2.2;o.ans=half(raw,1);o.raw=raw;o.slips=[[v*2.2,"You multiplied. A weight in kg is a smaller number than in lb, so divide by 2.2."]];o.stem="A patient weighs <strong>"+nu(v,"lb")+"</strong>. What is the weight in kg?";
      o.rat="<p><b>Plug:</b> 1 kg is 2.2 lb, so divide.</p>"+keysHtml([plain(v),"÷","2.2"],screen(raw))+(Math.abs(raw-o.ans)<1e-9?"":"<p><b>Round:</b> Record a weight to one decimal place. "+digitLine(raw,1)+"</p>")+"<p><b>Check:</b> the number of kg is a little less than half the number of lb. It is.</p>";}
    else{var s=STEP[a+">"+b];o.ans=change(v,a,b);o.slips=[[s[0]==="×"?v/1000:v*1000,s[0]==="×"?"You divided. "+b+" is the smaller unit, so you need more of them. Multiply.":"You multiplied. "+b+" is the bigger unit, so you need fewer of them. Divide."]];o.stem="Change <strong>"+nu(v,a)+"</strong> to "+b+".";
      o.rat="<p><b>Plug:</b> "+(s[0]==="×"?b+" is the smaller unit, so you need more of them. Multiply.":b+" is the bigger unit, so you need fewer of them. Divide.")+"</p>"+keysHtml([plain(v),s[0],"1000"],plain(o.ans))+"<p><b>Check:</b> the number got "+(s[0]==="×"?"bigger":"smaller")+". It should.</p>";}
    return o;
  }
  if(k==="tab"||k==="liq"||k==="inj"){
    d=L[2][j];var du=L[3],H=L[4],hu=L[5],Q=L[6],d2=du===hu?d:change(d,du,hu),tab=k==="tab",u=tab?L[7]:"mL";
    raw=clean(d2/H*Q);o.stem=oh(L[0].replace("{D}",nu(d,du)),L[1])+"How many "+(tab?u+"s":"mL")+" will you give?";
    o.unit=tab?u+"(s)":"mL";r=tab?{ans:raw,txt:""}:roundMl(raw);o.ans=r.ans;if(!tab)o.raw=raw;o.est=estOf(d2,H,hu,Q,tab?u:"mL");o.slips=slipsDHQ(d,d2,H,Q,du,hu);
    o.rat=matchUnits(d,du,hu)+"<p><b>Plug:</b> D ÷ H × Q</p>"+keysHtml([plain(d2),"÷",plain(H),"×",plain(Q)],screen(raw))+r.txt+sizeLine(d2,H,Q,tab?u:"mL")+
      (tab&&raw%1?"<p>The label says scored, so you may split it.</p>":"")+(tab&&raw===3&&u!=="puff"?"<p>Three is the most this book allows without asking. Read the order and the label again.</p>":"");
    return o;
  }
  if(k==="wt"){
    var kg=G.kg[j],per=L[2],n=L[3];d=clean(kg*per/n);raw=clean(d/L[4]*L[5]);r=roundMl(raw);o.ans=r.ans;o.raw=raw;o.unit="mL";o.est=estOf(d,L[4],"mg",L[5],"mL");
    o.slips=(n>1?[[kg*per/L[4]*L[5],"That is the whole day in one dose. The order says "+n+" divided doses. Divide by "+n+"."],[kg*per,"That is the mg for the whole day. Divide by "+n+" for one dose, then use D ÷ H × Q to get mL."]]:[]).concat([[d,"That is the dose in mg. One more step: D ÷ H × Q to get mL."]],slipsDHQ(d,d,L[4],L[5],"mg","mg"));
    o.stem="A child weighs <strong>"+nu(kg,"kg")+"</strong>. "+oh(L[0],L[1])+"How many mL will you give for one dose?";
    o.rat="<p><b>The dose first:</b> weight × dose for each kg"+(n>1?" ÷ doses in a day":"")+"</p>"+keysHtml([plain(kg),"×",plain(per)].concat(n>1?["÷",String(n)]:[]),plain(d)+" mg")+
      "<p><b>Then the mL:</b> D ÷ H × Q. Do not round the mg.</p>"+keysHtml([plain(d),"÷",plain(L[4]),"×",plain(L[5])],screen(raw))+r.txt+sizeLine(d,L[4],L[5],"mL");
    return o;
  }
  if(k==="range"){
    var w1=G.kg[j],low=L[4]==="lowest",p1=low?L[1]:L[2],p2=low?L[2]:L[1],day=L[3]==="day",other=clean(w1*p2);o.ans=clean(w1*p1);o.unit="mg";
    o.slips=[[other,"That is the "+(low?"highest":"lowest")+" safe "+(day?"total for the day":"dose")+". The question asks for the "+L[4]+": use "+p1+" mg."],[p1/w1,"You typed the mg first and divided. Multiply: weight × mg for each kg."],[w1/p1,"You divided. Multiply: weight × mg for each kg."]];
    o.stem="A child weighs <strong>"+nu(w1,"kg")+"</strong>. Reference: <strong>"+L[0]+": "+L[1]+" to "+nu(L[2],day?"mg/kg/day, in divided doses":"mg/kg for each dose")+"</strong>. What is the "+L[4]+" safe amount in mg "+(day?"for the whole day":"for one dose")+"?";
    o.rat="<p><b>Plug:</b> weight × the "+L[4]+" mg for each kg</p>"+keysHtml([plain(w1),"×",plain(p1)],plain(o.ans)+" mg")+"<p><b>Check:</b> the other end is "+plain(w1)+" × "+p2+" = "+nu(other,"mg")+". The "+L[4]+" is "+(low?"smaller":"bigger")+". It should be. A safe "+(day?"total for the day":"dose")+" is between the two.</p>";
    return o;
  }
  if(k==="meal"){
    var fd=clean(L[0]/L[1]),up=clean(L[2]-L[3]),cr=clean(up/L[4]);o.ans=clean(fd+cr);o.unit="units";
    o.slips=[[fd,"That is only the insulin for the food. Add the insulin for the high blood glucose."],[cr,"That is only the insulin for the high blood glucose. Add the insulin for the food."],[fd+L[2]/L[4],"You left out the target. Subtract the target from the blood glucose first."],[fd+L[2]-L[3]/L[4],"Press = after you subtract the target. If you do not, the calculator divides first."],[L[0]/L[1]+up,"You did not divide by the correction factor."]].filter(function(s){return Math.abs(s[0]-o.ans)>1e-9;});
    o.stem="Order: <strong>insulin lispro subcut with meals: 1 unit for each "+nu(L[1],"g")+" of carbohydrate, plus correction to a target of "+nu(L[3],"mmol/L")+" with a correction factor of "+nu(L[4],"mmol/L")+" for each unit</strong>. The meal has <strong>"+nu(L[0],"g")+"</strong> of carbohydrate. The blood glucose is <strong>"+nu(L[2],"mmol/L")+"</strong>. How many units will you give?";
    o.rat="<p><b>For the food:</b> grams ÷ ratio</p>"+keysHtml([plain(L[0]),"÷",plain(L[1])],plain(fd))+"<p><b>For the high blood glucose:</b> (blood glucose − target) ÷ correction factor</p>"+keysHtml([plain(L[2]),"−",plain(L[3]),"=","÷",plain(L[4])],plain(cr))+"<p><b>Add them:</b></p>"+keysHtml([plain(fd),"+",plain(cr)],plain(o.ans)+" units")+
      "<p><b>Check:</b> backwards: "+plain(cr)+" × "+plain(L[4])+" = "+plain(up)+", and "+plain(L[2])+" − "+plain(up)+" = "+plain(L[3])+". That is the target.</p>";
    return o;
  }
  if(k==="bal"){
    var tot=function(a){return a.reduce(function(s,x){return s+x[1];},0);},lst=function(a){return a.map(function(x){return x[0]+" <strong>"+nu(x[1],"mL")+"</strong>";}).join(", ");},add=function(a){var t=[];a.forEach(function(x){if(t.length)t.push("+");t.push(plain(x[1]));});return t;},I=tot(L[0]),O=tot(L[1]);
    o.ans=I-O;o.unit="mL";o.neg=true;o.slips=(O>I?[[O-I,"The number is right, but the sign is not. More came out than went in, so the balance is negative: −"+(O-I)+"."]]:[]).concat([[I+O,"You added. The balance is intake − output."],[I,"That is only the intake. Subtract the output."],[O,"That is only the output. The balance is intake − output."]]);
    L.forEach(function(a,z){if(a.length>1)a.forEach(function(x){o.slips.push([z?o.ans+x[1]:o.ans-x[1],"You left out the "+x[0]+", "+nu(x[1],"mL")+"."]);});});o.slips=o.slips.filter(function(s){return s[0]>0;});
    o.stem="In 12 hours a patient has this <strong>intake:</strong> "+lst(L[0])+". <strong>Output:</strong> "+lst(L[1])+". What is the fluid balance, in mL? If it is negative, type a minus sign first.";
    o.rat=(L[0].length>1?"<p><b>Intake:</b></p>"+keysHtml(add(L[0]),plain(I)):"<p><b>Intake:</b> "+nu(I,"mL")+"</p>")+(L[1].length>1?"<p><b>Output:</b></p>"+keysHtml(add(L[1]),plain(O)):"<p><b>Output:</b> "+nu(O,"mL")+"</p>")+"<p><b>Plug:</b> intake − output</p>"+keysHtml([plain(I),"−",plain(O)],plain(o.ans).replace("-","−")+" mL")+"<p><b>Check:</b> "+(I>O?"more went in than came out, so the balance is positive.":"more came out than went in, so the balance is negative.")+"</p>";
    return o;
  }
  if(k==="rate"){
    var m=L[2]==="min";raw=clean(L[0]/L[1]*(m?60:1));r=roundPump(raw);o.ans=r.ans;o.raw=raw;o.unit="mL/h";
    o.slips=(m?[[L[0]/L[1],"You left out × 60. That is the mL for each minute. The pump needs mL for each hour."]]:[[L[0]/L[1]*60,"The time is already in hours. Do not multiply by 60."],[L[0]/L[1]/60,"The time is already in hours. Do not change it to minutes."]]).concat([[L[1]/L[0]*(m?60:1),"You typed the time first. Start with the mL."],[L[0]*L[1],"You multiplied. Divide the mL by the time."]]);
    o.stem="Order: <strong>"+nu(L[0],"mL")+" IV over "+nu(L[1],m?"minutes":"hours")+"</strong>, on a pump. What rate will you set, in mL/h?";
    o.rat="<p><b>Plug:</b> "+(m?"mL ÷ minutes × 60. The time is in minutes, so multiply by 60.":"mL ÷ hours")+"</p>"+keysHtml([plain(L[0]),"÷",plain(L[1])].concat(m?["×","60"]:[]),screen(raw))+r.txt+
      "<p><b>Check:</b> "+(m&&L[1]<60?"the time is less than 1 hour, so the rate is bigger than the volume.":"the time is more than 1 hour, so the rate is smaller than the volume.")+" It is.</p>";
    return o;
  }
  if(k==="step"){
    var all=L[1]*60,lf=clean(L[0]-12.5),mn=clean(all-15);raw=clean(lf/mn*60);r=roundPump(raw);o.ans=r.ans;o.raw=raw;o.unit="mL/h";
    o.slips=[[L[0]/L[1],"You left out the slow start. Work out how much went in during the first 15 minutes, and subtract it."],[lf/L[1],"You subtracted the mL but not the 15 minutes. Less time is left too."],[L[0]/mn*60,"You subtracted the 15 minutes but not the 12.5 mL that went in."],[lf/mn,"You left out × 60. The pump needs mL for each hour."]];
    o.stem="Order: <strong>red blood cells, 1 unit IV over "+nu(L[1],"hours")+" in all. Run the first 15 minutes at "+nu(50,"mL/h")+"</strong>. The unit is <strong>"+nu(L[0],"mL")+"</strong>. After the first 15 minutes, what rate will you set, in mL/h?";
    o.rat="<p><b>The first 15 minutes:</b></p>"+keysHtml(["50","×","15","÷","60"],"12.5 mL")+"<p><b>What is left:</b></p>"+keysHtml([plain(L[0]),"−","12.5"],plain(lf)+" mL")+keysHtml([plain(all),"−","15"],plain(mn)+" minutes")+"<p><b>Plug:</b> mL left ÷ minutes left × 60</p>"+keysHtml([plain(lf),"÷",plain(mn),"×","60"],screen(raw))+r.txt+
      "<p><b>Check:</b> with one rate all the way, it would be about "+plain(half(L[0]/L[1],0))+" mL/h. The first part was slower, so the second part must be a little faster. It is.</p>";
    return o;
  }
  if(k==="back"){
    var rt=L[1][j],uu=L[5].split("/"),mm=uu[1]==="min",cv=uu[0]!==L[3],ph=clean(rt/L[4]*L[2]);o.ans=clean(ph/(mm?60:1)*(cv?1000:1));o.unit=L[5];
    o.slips=[[rt/L[2]*L[4]/(mm?60:1)*(cv?1000:1),"You typed H and Q the wrong way around. Go backwards: ÷ the mL in the bag, then × the drug in the bag."]].concat(mm?[[ph*(cv?1000:1),"That is the dose for each hour. The question asks for each minute. Divide by 60."]]:[],cv?[[ph/60,"That is in "+L[3]+". The question asks for "+uu[0]+". Multiply by 1000."]]:[]);
    o.stem="Bag: <strong>"+glue(L[0])+"</strong>. The pump is running at <strong>"+nu(rt,"mL/h")+"</strong>. What dose is the patient getting, in "+L[5]+"?";
    o.rat="<p><b>Plug:</b> go backwards. mL/h ÷ mL in the bag × drug in the bag</p>"+keysHtml([plain(rt),"÷",plain(L[4]),"×",plain(L[2])],plain(ph)+" "+L[3]+"/h")+(cv?"<p><b>Match the units:</b></p>"+keysHtml([plain(ph),"×","1000"],plain(clean(ph*1000))+" "+uu[0]+"/h"):"")+(mm?"<p><b>For each minute:</b></p>"+keysHtml([plain(clean(ph*(cv?1000:1))),"÷","60"],plain(o.ans)+" "+L[5]):"")+
      "<p><b>Check:</b> compare it with the order. It should be the same, or very close. If it is not: Stop. Recheck. Ask.</p>";
    return o;
  }
  if(k==="pca"){
    var per1=60/L[3],most=clean(per1*L[1]);o.unit=L[2];
    if(!j){
      o.ans=most;o.slips=[[per1,"That is how many doses. Multiply by the "+L[2]+" in each dose."],[L[3]*L[1],"You multiplied by the lockout. First find how many doses fit in 1 hour: 60 ÷ the lockout."],[60*L[1],"That is one dose every minute. The pump waits "+nu(L[3],"minutes")+" between doses."]];
      o.stem="Order: <strong>"+L[0]+" PCA, dose "+nu(L[1],L[2])+", lockout "+nu(L[3],"minutes")+"</strong>. From the dose and the lockout, what is the most the button can give in 1 hour, in "+L[2]+"?";
      o.rat="<p><b>Plug:</b> 60 ÷ lockout × dose</p>"+keysHtml(["60","÷",plain(L[3]),"×",plain(L[1])],plain(most)+" "+L[2])+"<p><b>Check:</b> "+plain(per1)+" doses fit in 1 hour. The limit on the order should be the same or lower. If it is higher, or missing, ask.</p>";
    }else{
      o.ans=clean(L[6]*L[1]);o.slips=[[L[5]*L[1],"You counted the tries. The patient gets nothing for a press during the lockout. Use the doses given."],[(L[5]-L[6])*L[1],"That is for the presses that gave nothing. Use the doses given."],[L[6],"That is how many doses. Multiply by the "+L[2]+" in each dose."]];
      o.stem="A patient has a <strong>"+L[0]+" PCA, "+nu(L[1],L[2])+" for each dose</strong>. In "+L[4]+" hours the pump shows <strong>"+L[5]+" tries and "+L[6]+" doses given</strong>. How much did the patient get, in "+L[2]+"?";
      o.rat="<p><b>Plug:</b> doses given × dose</p>"+keysHtml([plain(L[6]),"×",plain(L[1])],plain(o.ans)+" "+L[2])+"<p><b>Check:</b> the most in "+L[4]+" hours is "+L[4]+" × "+plain(most)+" = "+nu(clean(L[4]*most),L[2])+". Your answer must be less. It is.</p>";
    }
    o.slips=o.slips.filter(function(s){return Math.abs(s[0]-o.ans)>1e-9;});
    return o;
  }
  if(k==="given"){
    var gv=L[4][j];o.ans=clean(gv/L[3]*L[1]);o.unit=L[2];
    o.slips=[[gv/L[1]*L[3],"You typed H and Q the wrong way around. Go backwards: ÷ Q first, then × H."]].concat(L[3]===1?[]:[[gv*L[1],"You left out ÷ "+plain(L[3])+". The strength is for "+nu(L[3],"mL")+", not for 1 mL."],[gv/L[3],"You stopped too soon. Now multiply by the "+L[2]+" in the strength."]]).filter(function(s){return Math.abs(s[0]-o.ans)>1e-9;});
    o.stem="A patient was given <strong>"+nu(gv,"mL")+"</strong> of <strong>"+glue(L[0])+"</strong>. What dose did the patient get, in "+L[2]+"?";
    o.rat="<p><b>Plug:</b> go backwards. mL given ÷ Q × H</p>"+keysHtml([plain(gv),"÷",plain(L[3]),"×",plain(L[1])],plain(o.ans)+" "+L[2])+"<p><b>Check:</b> "+nu(gv,"mL")+" is "+(gv>L[3]?"more":"less")+" than "+nu(L[3],"mL")+", so the dose is "+(gv>L[3]?"more":"less")+" than "+nu(L[1],L[2])+". It is.</p>";
    return o;
  }
  if(k==="pre"){
    d=L[2][j>>1];var kp=clean(d/L[0]*L[1]),pu=clean(L[1]-kp),out=j%2;o.ans=out?pu:kp;o.unit="mL";
    o.slips=(out?[[kp,"That is what you keep. The question asks what you push out."],[L[0]-d,"That is the extra drug in mg. The question asks for mL."]]:[[pu,"That is what you push out. The question asks what you keep."],[L[0]/d*L[1],"You typed H ÷ D. Start with D, the dose on the order."]].concat(L[1]===1?[]:[[d/L[0],"You left out Q. After D ÷ H, multiply by "+plain(L[1])+"."]])).filter(function(s){return Math.abs(s[0]-o.ans)>1e-9;});
    o.stem="Order: <strong>enoxaparin "+nu(d,"mg")+" subcut</strong>. Label: <strong>prefilled syringe, "+nu(L[0],"mg")+"/"+nu(L[1],"mL")+"</strong>. "+(out?"How many mL will you push out before you give it?":"How many mL do you keep in the syringe?");
    o.rat="<p><b>Plug:</b> what to keep is D ÷ H × Q</p>"+keysHtml([plain(d),"÷",plain(L[0]),"×",plain(L[1])],plain(kp)+" mL")+(out?"<p><b>Push out:</b> the whole syringe − what you keep</p>"+keysHtml([plain(L[1]),"−",plain(kp)],plain(pu)+" mL"):"")+"<p><b>Check:</b> "+nu(kp,"mL")+" to keep and "+nu(pu,"mL")+" to push out add up to the whole syringe, "+nu(L[1],"mL")+".</p>";
    return o;
  }
  if(k==="waste"){
    d=L[4][j>>1];var gm=clean(d/L[1]),lm=clean(L[3]-gm),tot=clean(L[3]*L[1]),lw=clean(tot-d),byw=j%2;o.ans=byw?lw:lm;o.unit=byw?L[2]:"mL";
    o.slips=(byw?[[d,"That is what you give. The waste is what is left."],[lm,"That is the waste in mL. The question asks for "+L[2]+"."]]:[[gm,"That is what you give. Now take it away from the whole ampoule."],[lw,"That is the waste in "+L[2]+". The question asks for mL."]]).filter(function(s){return Math.abs(s[0]-o.ans)>1e-9;});
    o.stem="Order: <strong>"+L[0]+" "+nu(d,L[2])+" IV now</strong>. Label: <strong>"+L[0]+" "+glue(plain(L[1])+" "+L[2]+"/mL")+" · "+nu(L[3],"mL")+" ampoule</strong>. How much will you waste, in "+(byw?L[2]:"mL")+"?";
    o.rat=byw?"<p><b>Plug:</b> the whole ampoule</p>"+keysHtml([plain(L[1]),"×",plain(L[3])],plain(tot)+" "+L[2])+"<p>The waste is the whole ampoule − the dose:</p>"+keysHtml([plain(tot),"−",plain(d)],plain(lw)+" "+L[2])+"<p><b>Check:</b> "+nu(d,L[2])+" to give and "+nu(lw,L[2])+" to waste add up to "+nu(tot,L[2])+". Waste it with a witness.</p>"
      :"<p><b>Plug:</b> what to give is D ÷ H × Q</p>"+keysHtml([plain(d),"÷",plain(L[1]),"×","1"],plain(gm)+" mL")+"<p>The waste is the whole ampoule − what you give:</p>"+keysHtml([plain(L[3]),"−",plain(gm)],plain(lm)+" mL")+"<p><b>Check:</b> "+nu(gm,"mL")+" to give and "+nu(lm,"mL")+" to waste add up to "+nu(L[3],"mL")+". Waste it with a witness.</p>";
    return o;
  }
  if(k==="push"){
    var pm=clean(L[1]/L[2]),pq=clean(pm/4);o.ans=j?pq:pm;o.unit="mL";
    o.slips=(j?[[pm,"That is for a whole minute. A minute has four 15-second blocks, so divide by 4."],[pm/15,"You divided by 15. A minute has four 15-second blocks, so divide by 4."],[L[1]/4,"You left out the minutes. First find the mL for each minute."]]:[[pq,"That is for 15 seconds. The question asks for each minute."]].concat(Math.abs(L[2]/L[1]-pq)<1e-9?[]:[[L[2]/L[1],"You typed it the wrong way around. Start with the mL in the syringe."]])).filter(function(s){return Math.abs(s[0]-o.ans)>1e-9;});
    o.stem="The syringe holds <strong>"+nu(L[1],"mL")+" of "+L[0]+"</strong>. Your IV drug guide says to push all of it over <strong>"+nu(L[2],"minutes")+"</strong>. How many mL do you push "+(j?"every 15 seconds":"each minute")+"?";
    o.rat="<p><b>Plug:</b> mL in the syringe ÷ minutes</p>"+keysHtml([plain(L[1]),"÷",plain(L[2])],plain(pm)+" mL")+(j?"<p>A minute has four 15-second blocks:</p>"+keysHtml([plain(pm),"÷","4"],plain(pq)+" mL"):"")+"<p><b>Check:</b> "+(j?nu(L[2],"minutes")+" is "+4*L[2]+" blocks of 15 seconds. "+plain(pq)+" × "+4*L[2]:plain(pm)+" × "+plain(L[2]))+" = "+nu(L[1],"mL")+", the whole syringe.</p>";
    return o;
  }
  if(k==="days"){
    var dd=clean(L[1]*L[3]),tw=["","once","twice","three times","four times"][L[3]]+" a day",u9=L[2];raw=clean(L[4]/dd);o.ans=Math.floor(raw+1e-9);o.unit="days";var pt=raw-o.ans>1e-9;
    o.slips=(pt?[[raw,"Count only full days. Drop the part day."],[o.ans+1,"You rounded up. The last day would run short, so drop the part day."]]:[]).concat(
      L[3]>1?[[L[4]/L[1],"That is how many doses there are. The patient takes "+plain(L[3])+" doses a day."]]:[],
      L[3]>1&&L[1]!==L[3]?[[L[4]/L[3],"You left out the size of one dose, "+nu(L[1],u9)+"."]]:[],[[dd/L[4],"You typed it the wrong way around. Start with how much there is."],[L[4]*dd,"You multiplied. Divide how much there is by what one day needs."]]);
    o.stem="A patient takes <strong>"+nu(L[1],u9)+" of "+L[0].replace(/(\d) (?=mg)/,"$1\u00a0")+" "+tw+"</strong>. The "+L[5]+" holds <strong>"+nu(L[4],u9)+"</strong>. How many full days will it last?";
    o.rat=(L[3]>1?"<p><b>One day first:</b> one dose × doses in a day</p>"+keysHtml([plain(L[1]),"×",plain(L[3])],plain(dd)+" "+u9):"<p><b>One day first:</b> one dose a day is "+nu(dd,u9)+".</p>")+"<p><b>Plug:</b> how much there is ÷ what one day needs</p>"+keysHtml([plain(L[4]),"÷",plain(dd)],screen(raw))+(pt?"<p><b>Round:</b> Count only full days. Drop the part day.</p>":"")+
      "<p><b>Check:</b> "+o.ans+" × "+plain(dd)+" = "+nu(clean(o.ans*dd),u9)+". "+(pt?"What is left, "+(function(x){return nu(x,x===1?u9.replace(/s$/,""):u9);})(clean(L[4]-o.ans*dd))+", is not enough for one more day.":"That is all of it.")+"</p>";
    return o;
  }
  if(k==="limit"){
    var had=L[1],sum=had.reduce(function(a,x){return a+x[1];},0),lim=clean(L[0]*1000),ivf=had.some(function(x){return x[0]==="IV fluid";});o.ans=lim-sum;o.unit="mL";
    o.slips=[[sum,"That is what the patient has had. The question asks for what is left."],[lim+sum,"You added. Take the intake away from the limit."],[lim-sum+had[2][1],"You left out the "+had[2][0]+"."],[lim-sum+had[0][1],"You left out the "+had[0][0]+"."]];
    o.stem="A patient has a fluid restriction of <strong>"+nu(L[0],"L")+"</strong> a day"+(ivf?", by mouth and IV together":"")+". So far today: <strong>"+had.map(function(x){return x[0]+" "+nu(x[1],"mL");}).join(", ")+"</strong>. How many mL are left for the rest of the day?";
    o.rat="<p><b>Fix:</b> "+plain(L[0])+" L × 1000 = "+nu(lim,"mL")+"</p><p><b>Plug:</b> add the intake</p>"+keysHtml([plain(had[0][1]),"+",plain(had[1][1]),"+",plain(had[2][1])],plain(sum)+" mL")+"<p>Then take it away from the limit:</p>"+keysHtml([plain(lim),"−",plain(sum)],plain(o.ans)+" mL")+"<p><b>Check:</b> "+plain(o.ans)+" + "+plain(sum)+" = "+plain(lim)+".</p>";
    return o;
  }
  if(k==="vial"){
    var n1=L[2].length,big=j>=n1,cnt=big&&(j-n1)%2===0,du7=L[4],hu7=L[6],H7=L[5],hold=L[7],full=clean(hold/H7),fl=half(full,1),ab=Math.abs(full-fl)<1e-9?"":"about ";
    d=big?L[3][(j-n1)>>1]:L[2][j];var d7=du7===hu7?d:change(d,du7,hu7),part=clean(d7/hold),nv=Math.ceil(part-1e-9),gv=hold===1000&&hu7==="mg"?"<p><b>One vial:</b> "+nu(1,"g")+" is "+nu(1000,"mg")+".</p>":"";
    o.stem=oh(L[0].replace("{D}",nu(d,du7)),L[1],big?"Label on each vial":"")+(cnt?"How many vials do you need to mix for one dose?":"How many mL will you draw up"+(big?" in all, for one dose?":"?"));
    if(cnt){
      o.ans=nv;o.unit="vial(s)";o.slips=(part<nv-1e-9?[[part,"The math is right, but you cannot open part of a vial. Round up to a whole vial."],[nv-1,"You rounded down. "+nu(nv-1,nv===2?"vial":"vials")+" would not hold the whole dose. Always round up."]]:[]).concat([[d7/H7,"That is the mL to draw up. The question asks how many vials: dose ÷ the amount in one vial."],[hold/d7,"You typed it the wrong way around. Start with the dose."]],du7===hu7?[]:[[d/hold,"You did not match the units. The order is in "+du7+". Change it to "+hu7+" first."]]);
      o.rat=matchUnits(d,du7,hu7)+gv+"<p><b>Plug:</b> dose ÷ amount in one vial</p>"+keysHtml([plain(d7),"÷",plain(hold)],plain(part))+(part<nv-1e-9?"<p><b>Round:</b> You cannot open part of a vial. Always round up.</p>":"")+"<p><b>Check:</b> "+nu(nv-1,nv===2?"vial":"vials")+" would hold "+nu((nv-1)*hold,hu7)+", which is too little. "+nu(nv,"vials")+" hold "+nu(nv*hold,hu7)+". More than one vial is a red flag, so recheck the order too.</p>";
    }else{
      raw=clean(d7/H7);r=roundMl(raw);o.ans=r.ans;o.raw=raw;o.unit="mL";
      o.slips=[[d7/hold*L[8],"You used the diluent as Q. H and Q both come from the final strength, and Q is 1 mL."],[d7/hold,big?"That is how many vials. The question asks for mL. Use the final strength.":"You used the whole vial as H. Use the final strength: H is "+nu(H7,hu7)+" and Q is 1 mL."]].concat(big&&Math.abs(full-part)>1e-9?[[full,"That is only one vial. The dose needs "+nu(nv,"vials")+"."]]:[],slipsDHQ(d,d7,H7,1,du7,hu7));
      o.rat=matchUnits(d,du7,hu7)+(big?"<p><b>Vials:</b> "+plain(d7)+" ÷ "+plain(hold)+" = "+plain(part)+". Mix "+nv+", each with its own "+nu(L[8],"mL")+".</p>":"")+"<p><b>Plug:</b> D ÷ H × Q. H and Q come from the final strength.</p>"+keysHtml([plain(d7),"÷",plain(H7),"×","1"],screen(raw))+r.txt+
        "<p><b>Check:</b> "+(big?nu(nv,"mixed vials")+" hold "+ab+nu(clean(nv*fl),"mL")+". That is "+(half(raw,1)<nv*fl-1e-9?"more than you need.":"all of them."):"the whole mixed vial is "+ab+nu(fl,"mL")+". You need "+(d7<hold?"part":"all")+" of it.")+"</p>";
    }
    return o;
  }
  if(k==="pct"){
    var pc=L[1]===":",one=clean(pc?1000/L[2]:L[2]*10),vol=j?L[4][j-1]:1,gm=j&&L[3]==="g",why=pc?"1 g in "+nu(L[2],"mL"):nu(L[2],"g")+" in 100 mL",each=pc?["1000","÷",plain(L[2])]:[plain(L[2]),"×","10"];
    o.unit=gm?"g":"mg";o.ans=clean(gm?L[2]/100*vol:one*vol);
    o.slips=!j?(pc?[[L[2]/1000,"You typed it the wrong way around. It is 1000 ÷ the second number."],[1/L[2],"That is in g. 1 g is 1000 mg, so start with 1000."]]:[[L[2],"That is the percent. Multiply it by 10 to get the mg in each mL."],[L[2]/10,"You divided by 10. Multiply."],[L[2]*1000,"That is the mg in 100 mL. Divide by 100."]]):
      gm?[[L[2],"That is the grams in 100 mL. You have "+nu(vol,"mL")+"."],[L[2]*vol,"You left out ÷ 100. A percent is grams in 100 mL."],[L[2]/vol*100,"You typed it the wrong way around. It is percent ÷ 100 × mL."]]:
      [[one,"That is the mg in 1 mL. Now multiply by "+nu(vol,"mL")+"."]].concat(pc?[[L[2]/1000*vol,"You typed the ratio the wrong way around. It is 1000 ÷ the second number."]]:[[L[2]*vol,"You left out × 10. A percent is not mg in each mL."],[L[2]/100*vol,"That is in g. The question asks for mg."]]);
    o.slips=o.slips.filter(function(s){return Math.abs(s[0]-o.ans)>1e-9;});
    var dr=pc?"epinephrine":L[0].split(/ \d/)[0];
    o.stem="Label: <strong>"+glue(L[0])+"</strong>. "+(j?"How many "+o.unit+" of "+dr+" are in "+nu(vol,"mL")+"?":"How many mg of "+dr+" are in each mL?");
    o.rat="<p><b>Find:</b> "+(pc?"1:"+wr(L[2]):plain(L[2])+"%")+" means "+why+".</p>"+(gm?"<p><b>Plug:</b> percent ÷ 100 × mL</p>"+keysHtml([plain(L[2]),"÷","100","×",plain(vol)],plain(o.ans)+" g"):"<p><b>Plug:</b> "+(pc?"1000 ÷ second number = mg/mL":"percent × 10 = mg/mL")+"</p>"+keysHtml(each,plain(one)+" mg/mL")+(j?keysHtml([plain(one),"×",plain(vol)],plain(o.ans)+" mg"):""))+
      "<p><b>Check:</b> "+(gm?nu(vol,"mL")+" is "+(vol>100?"more":"less")+" than 100 mL, so it holds "+(vol>100?"more":"less")+" than "+nu(L[2],"g")+".":pc?(L[2]>1000?"the second number is bigger than 1000, so each mL holds less than 1 mg. It does.":"1:1000 is 1 mg/mL."):"the long way: "+nu(L[2],"g")+" is "+nu(L[2]*1000,"mg")+" in 100 mL. ÷ 100 is "+nu(one,"mg")+" in each mL.")+"</p>";
    return o;
  }
  if(k==="late"){
    var hr=L[0]/L[1],inn=hr*L[2],sh=L[0]-inn,tl=L[1]-L[2],be=L[3]-sh;
    if(!j){
      o.ans=be;o.unit="mL";o.slips=[[L[3],"That is what is left. Compare it with what should be left."],[sh,"That is what should be left. Subtract it from what is left."],[inn,"That is what should be in by now. The question asks how far behind it is."],[L[0]-L[3],"That is what went in. Compare it with what should be in by now."]].filter(function(s){return Math.abs(s[0]-be)>1e-9;}).filter(function(s,z,a){return a.every(function(x,y){return y>=z||Math.abs(x[0]-s[0])>1e-9;});});
      o.stem="Order: <strong>"+nu(L[0],"mL")+" IV over "+nu(L[1],"hours")+"</strong>, by gravity. After <strong>"+nu(L[2],"hours")+"</strong>, the bag has <strong>"+nu(L[3],"mL")+"</strong> left. How many mL behind is it?";
      o.rat="<p><b>Should be in by now:</b></p>"+keysHtml([plain(L[0]),"÷",plain(L[1]),"×",plain(L[2])],plain(inn)+" mL")+"<p><b>Should be left:</b></p>"+keysHtml([plain(L[0]),"−",plain(inn)],plain(sh)+" mL")+"<p><b>How far behind:</b></p>"+keysHtml([plain(L[3]),"−",plain(sh)],plain(be)+" mL")+"<p><b>Check:</b> more is left than there should be, so it is behind. Look at the patient, the IV site and the tubing first. Do not speed it up to catch up.</p>";
    }else{
      var ml=tl*60;raw=clean(L[3]*L[4]/ml);r=half(raw,0);o.ans=r;o.raw=raw;o.unit="drops/min";
      o.slips=[[L[0]*L[4]/ml,"You used the whole bag. Only "+nu(L[3],"mL")+" is left."],[L[3]*L[4]/(L[1]*60),"You used the whole time. The new order is over "+nu(tl,"hours")+"."],[L[3]*L[4]/tl,"You left the time in hours. Change it to minutes first: × 60."],[L[3]/tl,"That is mL/h, for a pump. By gravity you need drops/min, so use the drop factor."],[L[3]/ml,"You left out the drop factor, "+plain(L[4])+"."]];
      o.stem="A bag of "+nu(L[0],"mL")+" over "+nu(L[1],"hours")+" is running behind. The new order: <strong>give the "+nu(L[3],"mL")+" that is left over "+nu(tl,"hours")+"</strong>, by gravity. Tubing: <strong>"+nu(L[4],"drops/mL")+"</strong>. What is the new drip rate, in drops/min?";
      o.rat="<p><b>Minutes first:</b> "+tl+" × 60 = "+ml+" minutes</p><p><b>Plug:</b> mL left × drop factor ÷ minutes</p>"+keysHtml([plain(L[3]),"×",plain(L[4]),"÷",plain(ml)],screen(raw))+(Math.abs(raw-r)<1e-9?"":"<p><b>Round:</b> You cannot count part of a drop. "+digitLine(raw,0)+"</p>")+
        "<p><b>Check:</b> the first rate was about "+nu(half(hr*L[4]/60,0),"drops/min")+". More is left for each hour now, so the new rate must be faster. It is.</p>";
    }
    return o;
  }
  if(k==="feed"){
    var fe=24/L[2],day=clean(L[0]*L[1]),pump=L[2]===24;raw=clean(pump?day/24:day/fe);r=half(raw,0);o.ans=r;o.raw=raw;o.unit=pump?"mL/h":"mL";
    o.slips=[[day,"That is the milk for the whole day. "+(pump?"Divide by 24 to get mL/h.":"Divide it by the number of feeds.")]].concat(pump?[]:[[day/L[2],"You divided by "+plain(L[2])+". Every "+plain(L[2])+" hours is 24 ÷ "+plain(L[2])+" = "+plain(fe)+" feeds in a day."]],[[L[1]/(pump?24:fe),"You left out the weight. The order is for each kg."]]);
    o.stem="A baby weighs <strong>"+nu(L[0],"kg")+"</strong>. Order: <strong>breast milk "+nu(L[1],"mL/kg/day")+" by feeding "+(pump?"pump, over "+nu(24,"hours"):"tube, divided every "+nu(L[2],"hours"))+"</strong>. "+(pump?"What rate will you set, in mL/h?":"How many mL is each feed?");
    o.rat=(pump?"":"<p><b>Feeds in a day:</b> 24 ÷ "+plain(L[2])+" = "+plain(fe)+"</p>")+"<p><b>Plug:</b> kg × mL per kg ÷ "+(pump?"24 hours":"feeds in a day")+"</p>"+keysHtml([plain(L[0]),"×",plain(L[1]),"÷",plain(pump?24:fe)],screen(raw))+(Math.abs(raw-r)<1e-9?"":"<p><b>Round:</b> This book rounds a feed to a whole mL. "+digitLine(raw,0)+"</p>")+
      "<p><b>Check:</b> the whole day is "+plain(L[0])+" × "+plain(L[1])+" = "+nu(day,"mL")+". "+(pump?plain(r)+" × 24":plain(fe)+" feeds of "+nu(r,"mL"))+" is "+nu(clean(r*(pump?24:fe)),"mL")+(Math.abs(raw-r)<1e-9?". It is the same.":". It is close.")+"</p>";
    return o;
  }
  if(k==="time"){
    raw=L[0]/L[1];o.ans=raw;o.unit="hours";o.slips=[[L[1]/L[0],"You typed the rate first. Start with the mL."],[raw*60,"That is in minutes. The question asks for hours."],[L[0]*L[1],"You multiplied. Divide the mL by the mL/h."]];var w=Math.floor(raw+1e-9),mi=Math.round((raw-w)*60);
    o.stem="A bag has <strong>"+nu(L[0],"mL")+"</strong> in it. The pump is set to <strong>"+nu(L[1],"mL/h")+"</strong>. How many hours will the bag last?";
    o.rat="<p><b>Plug:</b> mL ÷ mL/h</p>"+keysHtml([plain(L[0]),"÷",plain(L[1])],plain(raw))+(mi?"<p>That is "+nu(w,w===1?"hour":"hours")+" and "+nu(mi,"minutes")+": "+plain(clean(raw-w))+" × 60 = "+mi+".</p>":"")+"<p><b>Check:</b> backwards: "+plain(raw)+" × "+plain(L[1])+" = "+plain(clean(raw*L[1]))+" mL.</p>";
    return o;
  }
  if(k==="drip"){
    var min=L[1]*60;raw=clean(L[0]*L[2]/min);r=half(raw,0);o.ans=r;o.raw=raw;o.unit="drops/min";
    o.slips=[[L[0]*L[2]/L[1],"You left the time in hours. Change it to minutes first: × 60."],[L[0]*L[2]/L[1]*60,"You typed × 60 at the end. The calculator then multiplies the answer by 60. Change the hours to minutes first."]].concat(L[2]===60?[]:[[L[0]/L[1],"That is mL/h, for a pump. By gravity you need drops/min, so use the drop factor."]],[[L[0]/min,"You left out the drop factor, "+plain(L[2])+"."]]);
    o.stem="Order: <strong>"+nu(L[0],"mL")+" IV over "+nu(L[1],L[1]===1?"hour":"hours")+"</strong>, by gravity. Tubing: <strong>"+nu(L[2],"drops/mL")+"</strong>. What is the drip rate, in drops/min?";
    o.rat="<p><b>Minutes first:</b> "+L[1]+" × 60 = "+min+" minutes</p><p><b>Plug:</b> mL × drop factor ÷ minutes</p>"+keysHtml([plain(L[0]),"×",plain(L[2]),"÷",plain(min)],screen(raw))+
      (Math.abs(raw-r)<1e-9?"":"<p><b>Round:</b> You cannot count part of a drop. "+digitLine(raw,0)+"</p>")+"<p><b>Check:</b> "+(L[2]===60?"with 60 drops/mL tubing, drops/min is the same number as mL/h.":"about "+plain(half(r/4,0))+" drops in 15 seconds. You can count that.")+"</p>";
    return o;
  }
  /* inf */
  d=L[2][j];var D2=L[3]===L[6]?d:change(d,L[3],L[6]),pm=L[4]==="min";raw=clean(D2/L[5]*L[7]*(pm?60:1));r=roundPump(raw);o.ans=r.ans;o.raw=raw;o.unit="mL/h";o.slips=slipsDHQ(d,D2,L[5],L[7],L[3],L[6],pm?60:1);
  o.stem=oh(L[0].replace("{D}",nu(d,L[3]+"/"+L[4])),L[1],"Bag")+"What rate will you set, in mL/h?";
  o.rat=matchUnits(d,L[3],L[6]).replace("the label is","the bag is")+"<p><b>Plug:</b> D ÷ H × Q"+(pm?" × 60. The order is for each minute, and the pump runs in mL/h.":"")+"</p>"+keysHtml([plain(D2),"÷",plain(L[5]),"×",plain(L[7])].concat(pm?["×","60"]:[]),screen(raw))+r.txt+
    "<p><b>Check:</b> one hour of the drug is "+nu(clean(D2*(pm?60:1)),L[6])+". The whole bag holds "+nu(L[5],L[6])+", so one hour is a small part of the bag.</p>";
  return o;
}
function drillCount(G,k,i){return k==="wt"||k==="range"?G.kg.length:k==="conv"?G[k][i][0].length:k==="back"?G[k][i][1].length:k==="pca"||k==="late"||k==="push"?2:k==="waste"?2*G[k][i][4].length:k==="pct"?1+G[k][i][4].length:k==="given"?G[k][i][4].length:k==="pre"?2*G[k][i][2].length:k==="vial"?G[k][i][2].length+2*G[k][i][3].length:/^(tab|liq|inj|inf)$/.test(k)?G[k][i][2].length:1;}
function initDrill(root){
  var f=root.querySelector("#drill"),G=D.drill;if(!f||!G)return;
  var hold=root.querySelector("#drillQ"),stats=root.querySelector("#drillStats"),sel=f.querySelector("#dkT"),est=f.querySelector("#dkE"),n=0,last="";
  est.checked=!S.noEst;est.addEventListener("change",function(){S.noEst=!est.checked;save();});
  if(!S.drill)S.drill={};
  function hist(k){return S.drill[k]||"";}   /* the last 10 first tries: 1 right, 0 wrong */
  function right(h){return h.replace(/0/g,"").length;}
  function any(a){return a[Math.floor(Math.random()*a.length)];}
  function pickTopic(){
    var ks=G.topics.map(function(t){return t.k;}),v=sel.value;if(v!=="mix"&&v!=="weak")return v;
    if(v==="weak"){var miss=[];ks.forEach(function(k){var h=hist(k),w=h.length-right(h);for(var x=0;x<w;x++)miss.push(k);});if(miss.length)return any(miss);}
    return any(ks);
  }
  function drawStats(){
    var rows=G.topics.filter(function(t){return hist(t.k);});if(!rows.length){stats.innerHTML="";return;}
    stats.innerHTML='<h3>How you are doing</h3><div class="tbl" role="region" tabindex="0" aria-label="How you are doing"><table><caption>Your last 10 questions of each kind, first try only</caption><thead><tr><th scope="col">Kind of math</th><th scope="col">Right</th><th scope="col">What to do next</th></tr></thead><tbody>'+
      rows.map(function(t){var h=hist(t.k),r=right(h);return '<tr><th scope="row">'+esc(t.t)+'</th><td>'+r+'&nbsp;of&nbsp;'+h.length+'</td><td>'+(h.length<5?"Do a few more.":r/h.length<.8?'Review <a class="xref" href="'+esc(t.ch)+'">Chapter '+t.n+'</a>, then try again.':r===h.length?"Strong. Keep it fresh.":"Good. Read the solution for each one you missed.")+'</td></tr>';}).join("")+
      '</tbody></table></div><p><button type="button" class="btn alt" id="drillClear">Clear these results</button></p>';
    stats.querySelector("#drillClear").addEventListener("click",function(){S.drill={};save();drawStats();sel.focus();});
  }
  function ask(){
    var k,i,j,key,t=0;do{k=pickTopic();i=Math.floor(Math.random()*G[k].length);j=Math.floor(Math.random()*drillCount(G,k,i));key=k+i+"-"+j;}while(key===last&&++t<20);last=key;
    var q=drillItem(G,k,i,j),first=true;q.id="drill";q.n=++n;q.type="num";q.tag=G.topics.filter(function(x){return x.k===k;})[0].t;
    delete S.ans.drill;hold.innerHTML="";
    var card=renderNum(q,function(){
      var a=S.ans.drill;delete S.ans.drill;save();if(!a||!first)return;first=false;
      S.drill[k]=(hist(k)+(a.ok?"1":"0")).slice(-10);save();drawStats();
      var nx=el("button",{type:"button",class:"btn"},"Next question");nx.addEventListener("click",ask);card.querySelector(".qactions").appendChild(nx);
    });
    var E=q.est&&est.checked?estimate(q.est):null;if(E)card.insertBefore(E,card.querySelector(".numrow"));
    hold.appendChild(card);(E?E.querySelector("button"):card.querySelector("input")).focus();
  }
  f.addEventListener("submit",function(e){e.preventDefault();ask();});
  drawStats();
}
/* ---------- After the Survival Test: the chapters to review, from the questions that are wrong now ---------- */
function initReport(root){
  var box=root.querySelector("#testReport");if(!box)return;
  var h="";
  [["Form A",1,30],["Form B",31,60]].forEach(function(F){
    var qs=D.questions.filter(function(q){return q.n>=F[1]&&q.n<=F[2];}),done=qs.filter(function(q){return S.ans[q.id];});if(!done.length)return;
    var bad=done.filter(function(q){return !S.ans[q.id].ok;}),left=qs.length-done.length,by={},order=[];
    bad.forEach(function(q){var k=q.rev;if(!by[k]){by[k]={q:[]};order.push(k);}by[k].q.push(q.n);});
    order.sort(function(a,b){return by[b].q.length-by[a].q.length||a-b;});
    h+='<h3>'+F[0]+': '+(done.length-bad.length)+' of '+done.length+' correct'+(left?', '+left+' still to do':'')+'</h3>';
    if(order.length)h+='<p>Review these chapters, in this order:</p><ol>'+order.map(function(k){return '<li><a class="xref" href="'+esc(D.chapters[k].f)+'">Chapter '+k+': '+esc(D.chapters[k].t)+'</a> (question'+(by[k].q.length>1?"s":"")+' '+by[k].q.join(", ")+')</li>';}).join("")+'</ol>';
    else h+='<p>'+(left?"Nothing to review so far. Finish the rest of the form.":"Every question is right. Well done.")+'</p>';
  });
  box.innerHTML=h?'<div class="report">'+h+'</div>':"";
}
/* ---------- a printed worksheet from the same questions: the sheet number is the seed, so a sheet can be made again ---------- */
function sheetItems(G,topic,count,seed){
  function rnd(){seed=(seed+0x6D2B79F5)|0;var t=Math.imul(seed^(seed>>>15),1|seed);t=(t+Math.imul(t^(t>>>7),61|t))^t;return ((t^(t>>>14))>>>0)/4294967296;}
  function mixUp(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(rnd()*(i+1)),x=a[i];a[i]=a[j];a[j]=x;}return a;}
  var piles={},ks=topic==="mix"?G.topics.map(function(t){return t.k;}):[topic],out=[];
  ks.forEach(function(k){   /* go once around every drug before using one again */
    var rows=mixUp(G[k].map(function(_,i){var a=[];for(var j=0;j<drillCount(G,k,i);j++)a.push([k,i,j]);return mixUp(a);})),p=[],more=true;
    for(var n=0;more;n++){more=false;rows.forEach(function(a){if(a[n]){p.push(a[n]);more=true;}});}
    piles[k]=p;
  });
  while(out.length<count){var round=mixUp(ks.slice()).filter(function(k){return piles[k].length;});if(!round.length)break;round.forEach(function(k){if(out.length<count)out.push(piles[k].shift());});}
  return mixUp(out);
}
function initSheet(root){
  var f=root.querySelector("#wsheet"),G=D.drill;if(!f||!G)return;
  var out=root.querySelector("#wsOut");function g(id){return f.querySelector("#"+id);}
  f.addEventListener("submit",function(e){e.preventDefault();
    var t=g("wsS").value.trim(),no=t===""?1000+Math.floor(Math.random()*9000):/^\d{4}$/.test(t)?+t:0;
    if(no<1000){out.innerHTML='<p class="flag">A sheet number has four digits, from 1000 to 9999. Leave it empty for a new sheet.</p>';return;}
    var k=g("wsT").value,want=+g("wsN").value,qs=sheetItems(G,k,want,no*7919+want).map(function(a){return drillItem(G,a[0],a[1],a[2]);});
    var name=k==="mix"?"A mix of everything":G.topics.filter(function(x){return x.k===k;})[0].t,id="Sheet "+no+" · "+name+" · "+qs.length+" questions";
    var foot='<p class="ws-foot">Survival Math: A Canadian Open Text · opensourcenursing.ca · CC BY-NC-SA 4.0. Every order and label is an example for practice. Do not use it for patient care.</p>';
    function unit(q){return q.unit.replace("(s)",q.ans<=1?"":"s");}
    var Q='<section class="ws ws-q"><h4>Survival Math worksheet</h4><p class="ws-id">'+esc(id)+'</p><p class="ws-name"><span>Name</span><span>Date</span></p><p>Find, Plug, Check. Match the units first. Round once, at the end: mL of 1 or more to one decimal place, mL under 1 to two, a weight in kg to one. Pump and drip rates to a whole number.</p><ol>'+
      qs.map(function(q){return '<li><p>'+q.stem+'</p><p class="ws-a">Answer: <span></span> '+esc(q.unit)+'</p></li>';}).join("")+'</ol>'+foot+'</section>';
    var A='<section class="ws ws-k"><h4>Answer key</h4><p class="ws-id">'+esc(id)+'</p><ol>'+qs.map(function(q){return '<li><p><strong>'+(q.neg?signed(q):wr(q.ans))+'\u00a0'+esc(unit(q))+'</strong></p>'+q.rat+'</li>';}).join("")+'</ol>'+foot+'</section>';
    out.innerHTML='<p class="fine" tabindex="-1"><strong>Your worksheet is ready.</strong> '+esc(id)+'.'+(qs.length<want?' That is every question of this kind.':'')+'</p><div class="qactions"><button type="button" class="btn" data-w="q">Print the questions</button><button type="button" class="btn alt" data-w="a">Print the answer key</button></div><details class="ws-see"><summary>See the questions</summary>'+Q+'</details><details class="ws-see"><summary>See the answer key</summary>'+A+'</details>';
    out.querySelectorAll("button").forEach(function(b){b.addEventListener("click",function(){
      var old=document.getElementById("sm-print");if(old)old.remove();
      document.body.appendChild(el("div",{id:"sm-print"},b.getAttribute("data-w")==="q"?Q:A));document.body.classList.add("sm-ws");
      window.addEventListener("afterprint",function(){var p=document.getElementById("sm-print");if(p)p.remove();document.body.classList.remove("sm-ws");},{once:true});
      window.print();
    });});
    out.querySelector(".fine").focus();
  });
}
window.SurvivalSlip=function(q,v){return slipOf(q,v,(String(v).split(".")[1]||"").length);};
window.SurvivalDrill=D.drill?{sheet:function(t,n,s){return sheetItems(D.drill,t,n,s);},item:function(k,i,j){return drillItem(D.drill,k,i,j);},slip:function(q,v){return slipOf(q,v,(String(v).split(".")[1]||"").length);}}:null;   /* check_drill.py reads every question through this */

function renderHome(box){
  var first=P[1]?P[1].id:"home",nq=D.questions.length,nt=D.terms.length;
  var h='<div class="osn-open">'+'<p class="osn-kicker">'+esc(M.book)+'</p><h1 class="osn-h1">'+esc(chLabel)+'</h1>'+
    '<p class="osn-by">'+[M.author,M.org,M.version,M.licence].filter(Boolean).map(esc).join(" · ")+'</p>'+
    (M.latest?'<p class="osn-date">Last updated: '+esc(M.latest)+'</p>':'')+
    '<p class="osn-x-row"><a class="osn-x-btn primary" href="#'+esc(first)+'">Start reading ›</a>'+
    (M.tool&&byId[M.tool.id]?'<a class="osn-x-btn" href="#'+esc(M.tool.id)+'">'+esc(M.tool.label)+' tool</a>':'')+
    (byId.practice?'<a class="osn-x-btn" href="#practice">Practice questions</a>':'')+
    (M.deck?'<a class="osn-x-btn" href="'+esc(M.deck)+'" download>Lecture slides (PowerPoint)</a>':'')+
    (M.sheet&&!byId.summary?'<a class="osn-x-btn" href="'+esc(M.sheet)+'">Formula sheet</a>':'')+
    (byId.summary?'<a class="osn-x-btn" href="#summary">Survival card</a>':'')+(M.gloss?'<a class="osn-x-btn" href="'+esc(M.gloss)+'">Glossary</a>':'')+'</p>';
  (M.intro||[]).forEach(function(t){h+='<p class="osn-lead">'+esc(t)+'</p>';});
  if(M.review)h+='<p class="osn-note"><strong>Clinical review:</strong> '+M.review.text+'</p>';
  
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
  var nav=el("div",{class:"fc-nav"});var prev=el("button",{type:"button",class:"btn alt"},"‹ Previous");var mark=el("button",{type:"button",class:"btn alt"},"");var got=el("button",{type:"button",class:"btn alt"},"Got it");var next=el("button",{type:"button",class:"btn"},"Next ›");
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
  var nx=el("p",{class:"osn-x-row"},(M.next?'<a class="osn-x-btn primary" href="'+esc(M.next.href)+'">'+esc(M.next.label)+' ›</a>':'')+'<a class="osn-x-btn" href="'+esc(M.toc)+'">All chapters</a>');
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
  '<h3>How to cite this chapter</h3><p class="refs" style="padding-left:2.2em;text-indent:-2.2em">'+(M.cite||'')+'</p>'+(M.ids||'')+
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
  /* the shared look script writes "Chapter A" for an appendix, so an appendix brings its own line above the title */
  if(/^Appendix/.test(M.label||"")&&p.kind!=="home"){var h0=box.querySelector("h1,h2");if(h0)h0.parentNode.insertBefore(el("p",{class:"bk-kicker"},esc(M.label+" · "+M.title)),h0);}
  pageBox.appendChild(box);
  initPlug(box);initPlugMl(box);initDose(box);initRange(box);initRate(box);initDrip(box);initTime(box);initScale(box);initMeal(box);initInfuse(box);initBalance(box);initRound(box);initConvert(box);initFind(box);initDrill(box);initSheet(box);initReport(box);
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
  var pat=rxEsc(term).replace(/\s+/g,"\\s+"),rx=new RegExp(pat,"ig"),rt=new RegExp(pat,"i");var walker=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(n){if(n.parentNode&&n.parentNode.closest("svg"))return NodeFilter.FILTER_REJECT;return n.parentNode&&/^(SCRIPT|STYLE|MARK|INPUT|BUTTON)$/.test(n.parentNode.nodeName)?NodeFilter.FILTER_REJECT:(rt.test(n.nodeValue)?NodeFilter.FILTER_ACCEPT:NodeFilter.FILTER_SKIP);}});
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

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-theme-sync*/
if(OSN_PAGE.not.indexOf("osn-theme-sync") < 0) try{

/* Site-wide theme (optimize_site.py). One Light, Dark or Auto choice for the whole site, kept in localStorage "osn-theme".
   Chapters keep their own Theme button and storage: this script presses that button until the chapter matches the
   site choice, then remembers any change the reader makes. Pages without their own theme code use the footer button. */
(function(){
  var KEY = "osn-theme", root = document.documentElement, ORDER = ["auto", "light", "dark"];
  function saved(){ try { var t = localStorage.getItem(KEY); return ORDER.indexOf(t) < 0 ? null : t; } catch(e){ return null; } }
  function save(t){ try { localStorage.setItem(KEY, t); } catch(e){} }
  function current(){ var a = root.getAttribute("data-theme"); return a === "light" || a === "dark" ? a : "auto"; }
  function apply(t){ if(t === "auto") root.removeAttribute("data-theme"); else root.setAttribute("data-theme", t); }
  /* any later change, from any theme button on the page, becomes the site-wide choice */
  function watch(){ new MutationObserver(function(){ if(!paper) save(current()); }).observe(root, {attributes: true, attributeFilter: ["data-theme"]}); }
  var want = saved(), chapter = !!document.getElementById("data"), paper = false, was;
  /* paper is white: print in the light colours, then go back to the reader's own */
  addEventListener("beforeprint", function(){ if(paper) return; was = current(); paper = true; apply("light"); });
  addEventListener("afterprint", function(){ if(!paper) return; apply(was); setTimeout(function(){ paper = false; }, 0); });
  var btn = document.getElementById("themeBtn") || document.getElementById("theme-btn") || document.getElementById("theme");
  if(chapter && (!btn || btn.hasAttribute("data-osn-theme"))){
    btn = null;
    var all = document.querySelectorAll("button");
    for(var k = 0; k < all.length && !btn; k++){ if(/^Theme\b/.test(all[k].textContent.trim())) btn = all[k]; }
  }
  if(chapter && (btn || document.querySelector("[data-th]"))){
    /* a chapter: wait until its own code has finished setting up, then use its controls,
       so its button label and its own storage stay right */
    var sync = function(){
      if(want && current() !== want){
        for(var i = 0; btn && i < 3 && current() !== want; i++) btn.click();
        var direct = document.querySelector('[data-th="' + want + '"]');
        if(direct && current() !== want) direct.click();
        if(current() !== want) apply(want);
      }
      watch();
    };
    if(document.readyState === "complete") setTimeout(sync, 0);
    else window.addEventListener("load", function(){ setTimeout(sync, 0); });
  } else {
    if(want) apply(want);
    if(btn){
      var label = function(){ var t = current(); btn.textContent = "Theme: " + t.charAt(0).toUpperCase() + t.slice(1); };
      label();
      btn.addEventListener("click", function(){ var t = ORDER[(ORDER.indexOf(current()) + 1) % 3]; apply(t); save(t); label(); });
    }
    watch();
  }
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-one-h1*/
if(OSN_PAGE.not.indexOf("osn-one-h1") < 0) try{

/* One main heading for screen readers on every page of a chapter (optimize_site.py). When the page on screen has
   no main heading of its own, a hidden one with the chapter title is used; when it has one, the hidden one is
   switched off, so a screen reader never hears two. */
(function(){
  var main = document.querySelector("main"); if(!main) return;
  var D; try { D = JSON.parse(document.getElementById("data").textContent); } catch(e){ return; }
  var M = D.meta || {}, h = null;
  for(var n = document.body.firstElementChild; n; n = n.nextElementSibling){ if(n.tagName === "H1" && n !== main){ h = n; break; } }
  if(!h){
    h = document.createElement("h1");
    h.textContent = (M.label || ("Chapter " + M.chapter)) + ": " + M.title;
    h.style.cssText = "position:absolute!important;width:1px!important;height:1px!important;padding:0!important;margin:-1px!important;overflow:hidden!important;clip:rect(0,0,0,0)!important;white-space:nowrap!important;border:0!important";
    main.parentNode.insertBefore(h, main);
  }
  var top = document.querySelector("header.osn-header");      /* inside a landmark, where every screen reader looks */
  if(top && !top.contains(h)) top.appendChild(h);
  Array.prototype.forEach.call(document.querySelectorAll("body>.topbar:not([role])"), function(e){ e.setAttribute("role", "region"); e.setAttribute("aria-label", "Chapter bar"); });
  function shown(e){ return !e.closest("[data-osn-hid]") && e.getClientRects().length > 0; }
  function sync(){
    /* a chapter title shown as a main heading outside the page area (for example in the chapter menu) is a label */
    Array.prototype.forEach.call(document.querySelectorAll("h1"), function(e){ if(e !== h && !main.contains(e) && !e.hasAttribute("role")) e.setAttribute("role", "none"); });
    var own = Array.prototype.some.call(main.querySelectorAll("h1"), shown);
    if(h.hidden !== own) h.hidden = own;
    levels(own);
    names();
    Array.prototype.forEach.call(document.querySelectorAll("nav h3,nav h4"), function(e){ e.setAttribute("aria-level", 2); });      /* labels in the chapter menu, which some chapters redraw */
  }
  /* Two boxes of one kind on a page: the second is announced as "Advanced 2". An empty corner cell of a table gets the hidden word "Item". */
  function names(){
    var seen = {};
    Array.prototype.forEach.call(main.querySelectorAll("aside[aria-label]"), function(e){
      var t = e.getAttribute("data-osn-label") || e.getAttribute("aria-label");
      seen[t] = (seen[t] || 0) + 1;
      if(seen[t] > 1){ e.setAttribute("data-osn-label", t); e.setAttribute("aria-label", t + " " + seen[t]); }
    });
    Array.prototype.forEach.call(main.querySelectorAll("th:empty"), function(e){
      var s = document.createElement("span"); s.textContent = "Item";
      s.style.cssText = "position:absolute!important;width:1px!important;height:1px!important;overflow:hidden!important;clip:rect(0,0,0,0)!important;white-space:nowrap!important";
      e.appendChild(s);
    });
  }
  /* Screen readers move through a page by heading level, so no level may be skipped: a box title (h4) straight under the
     page title (h1) is announced as level 2. The look does not change. */
  function levels(own){
    var open = [];
    Array.prototype.forEach.call(main.querySelectorAll("h1,h2,h3,h4,h5,h6"), function(e){
      if(!shown(e) || e.getAttribute("role") === "none") return;
      var n = +e.tagName.charAt(1);
      while(open.length && open[open.length - 1] >= n) open.pop();
      open.push(n);
      var at = n === 1 ? 1 : Math.max(2, open.length + (own ? 0 : 1));
      if(at === n) e.removeAttribute("aria-level"); else if(e.getAttribute("aria-level") !== String(at)) e.setAttribute("aria-level", at);
    });
  }
  new MutationObserver(sync).observe(main, {childList: true, subtree: true});
  window.addEventListener("hashchange", function(){ setTimeout(sync, 0); });
  sync();
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-place*/
if(OSN_PAGE.not.indexOf("osn-place") < 0) try{

/* Remembers the last page opened in each chapter, on this device only, for "Continue reading" on the homepage
   (optimize_site.py), and how much of it was read, for the chapter lists. Kept in localStorage "osn-places", newest first. */
(function(){
  var KEY = "osn-places", D = null;
  if(!/^http/.test(location.protocol)) return;
  function note(){
    var id = decodeURIComponent(location.hash.slice(1));
    if(!id || id === "home") return;   /* the opening page is not a place to come back to */
    try {
      D = D || JSON.parse(document.getElementById("data").textContent);
      var page = D.pages.filter(function(p){ return p.id === id; })[0];
      if(!page) return;
      var M = D.meta, side = document.getElementById("side");
      var n = /(\d+) of (\d+) pages/.exec(side ? side.textContent : "");
      var path = location.pathname.replace(/\.html$/, "");
      var box = document.createElement("div"); box.innerHTML = page.title || "";
      var all = JSON.parse(localStorage.getItem(KEY) || "[]").filter(function(x){ return x.u !== path; });
      all.unshift({ u: path, p: id, c: M.label || "Chapter " + M.chapter, t: M.title, h: box.textContent, n: n ? +n[1] : 0, of: n ? +n[2] : 0 });
      localStorage.setItem(KEY, JSON.stringify(all.slice(0, 100)));
    } catch(e){}
  }
  function soon(){ setTimeout(note, 60); }   /* after the chapter has drawn the page and counted it */
  window.addEventListener("hashchange", soon);
  window.addEventListener("pagehide", note);   /* the count may have gone up since */
  soon();
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-start*/
if(OSN_PAGE.not.indexOf("osn-start") < 0) try{

/* Keyboard: a chapter opened from its start begins at the top, so the first Tab reaches "Skip to content". After a page
   turn the focus is in the text. "Skip to content" goes to the text of the open page; its address, #main, used to be
   taken for an unknown page, which opened the front page of the chapter. Added by optimize_site.py. */
(function(){
  var main = document.querySelector("main"), D; if(!main) return;
  try { D = JSON.parse(document.getElementById("data").textContent); } catch(e){ return; }
  if(!location.hash){
    document.body.tabIndex = -1; document.body.style.outline = "none";
    document.body.focus({preventScroll: true}); document.body.blur();
    document.body.removeAttribute("tabindex"); document.body.style.outline = "";
  }
  function toText(){
    if(!main.hasAttribute("tabindex")) main.tabIndex = -1;
    main.style.outline = "none"; main.focus({preventScroll: true});
  }
  document.addEventListener("click", function(e){
    var a = e.target.closest && e.target.closest("a.skip-link,a.skip,a[href='#main'],a[href='#content']");
    if(!a || main.contains(a)) return;
    e.preventDefault(); e.stopPropagation();
    toText(); main.scrollIntoView({block: "start", behavior: "instant"});
  }, true);
  window.addEventListener("hashchange", function(){
    var id = location.hash.slice(1);
    if(!D.pages.some(function(p){ return p.id === id; })) return;
    setTimeout(function(){
      var a = document.activeElement;
      if(a && a !== document.body && (main.contains(a) || !/^(A|BUTTON)$/.test(a.tagName))) return;
      toText();
    }, 60);
  });
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-back*/
if(OSN_PAGE.not.indexOf("osn-back") < 0) try{

/* Back and Forward return to the line you were reading. The place is kept in the browser's own history for this tab,
   and nowhere else. A page opened from a link still starts at the top. Added by optimize_site.py. */
(function(){
  if(!window.history || !history.replaceState) return;
  var timer = 0, want = null, busy = 0, count = 0;      /* count never goes back, so an old timer cannot act on a newer page */
  function keep(){
    clearTimeout(timer); timer = 0;
    if(busy) return;
    var s = history.state && typeof history.state === "object" ? history.state : {}, y = Math.round(window.scrollY);
    if(s.osnY === y) return;
    var t = {}; for(var k in s) t[k] = s[k];
    t.osnY = y;
    try { history.replaceState(t, ""); } catch(e){}
  }
  function stop(){ busy = 0; }
  function go(y){
    var n = busy = ++count, tries = [0, 60, 180, 400, 800];
    tries.forEach(function(ms, i){
      setTimeout(function(){
        if(busy !== n) return;
        window.scrollTo({top: y, behavior: "instant"});
        if(i === tries.length - 1){ busy = 0; keep(); }
      }, ms);
    });
  }
  function read(s){ return s && typeof s.osnY === "number" && s.osnY > 0 ? s.osnY : null; }
  window.addEventListener("scroll", function(){ clearTimeout(timer); timer = setTimeout(keep, 150); }, {passive: true});
  document.addEventListener("click", keep, true);
  window.addEventListener("pagehide", keep);
  ["wheel", "touchstart", "keydown", "mousedown"].forEach(function(t){ window.addEventListener(t, stop, {passive: true, capture: true}); });
  window.addEventListener("popstate", function(e){ busy = 0; want = read(e.state); });
  window.addEventListener("hashchange", function(){ if(want !== null) go(want); want = null; });
  var first = read(history.state); if(first !== null) go(first);
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-over*/
if(OSN_PAGE.not.indexOf("osn-over") < 0) try{

/* Clears every answer on the open page, by pressing each question's own "Try again" (optimize_site.py). When a page is
   opened with two or more answers, the button is above the questions; while you work, it is below them. A page with
   its own reset button is left alone. */
(function(){
  "use strict";
  var main = document.querySelector("main"), top = false, busy = false;
  if(!main || !document.getElementById("data")) return;
  function seen(e){ return e.getClientRects().length > 0; }
  function cards(){ return [].filter.call(main.querySelectorAll(".bk-q"), seen); }
  /* "Try again" of each answered question. Many chapters show that button from the start, so look for the feedback too. */
  function again(){
    return cards().map(function(q){
      var fb = [].some.call(q.querySelectorAll("[class*=feedback],.fb,[class*=rationale],.rat,.verdict,[role=status]"), function(e){ return seen(e) && e.textContent.trim().length > 40; });
      return fb && [].filter.call(q.querySelectorAll("button"), function(b){ return /^\s*try (this )?again\s*$/i.test(b.textContent) && seen(b); })[0];
    }).filter(Boolean);
  }
  function own(){ return [].some.call(main.querySelectorAll("button"), function(b){ return !b.closest(".osn-over,.bk-q") && /^\s*(reset|clear|start) .*(page|case|questions|over)/i.test(b.textContent); }); }
  function draw(opened){
    if(busy) return;
    var old = main.querySelector(".osn-over"), c = cards(), n = again().length;
    if(opened) top = n > 1;
    if(n < 2 || c.length < 2 || own()){ if(old) old.remove(); return; }
    var key = (top ? "top" : "end") + n + "/" + c.length;
    if(old && old.getAttribute("data-key") === key) return;
    if(old) old.remove();
    var d = document.createElement("div"), s = document.createElement("span"), b = document.createElement("button");
    d.className = "osn-over"; d.setAttribute("data-key", key);
    s.textContent = "You have answered " + n + " of the " + c.length + " questions on this page.";
    b.type = "button"; b.textContent = "Clear them and start over"; b.addEventListener("click", over);
    d.append(s, b);
    if(top) c[0].parentNode.insertBefore(d, c[0]); else c[c.length - 1].after(d);
  }
  function over(){ if(!busy){ busy = true; clear(0, 0); } }
  function clear(n, quiet){      /* some chapters redraw the page after each click, so look again before stopping */
    for(var b; n < 200 && (b = again()[0]); n++){ b.click(); quiet = 0; }
    if(quiet < 3 && n < 200){ setTimeout(function(){ clear(n, quiet + 1); }, 60); return; }
    busy = false; top = false; draw(false);
    var f = cards()[0]; if(!f) return;
    f.style.scrollMarginTop = "90px"; f.tabIndex = -1; f.style.outline = "none";
    f.focus({preventScroll: true}); f.scrollIntoView({behavior: "instant"});
  }
  main.addEventListener("click", function(){ setTimeout(function(){ draw(false); }, 90); });
  function soon(){ setTimeout(function(){ draw(true); }, 60); }
  window.addEventListener("hashchange", soon);
  soon();
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-cite*/
if(OSN_PAGE.not.indexOf("osn-cite") < 0) try{

/* A Copy button under "How to cite this chapter" (optimize_site.py). The citation itself is meta.cite: _tools/chapter_record.py */
(function(){
  "use strict";
  var main = document.querySelector("main");
  if(!main) return;
  function draw(){
    if(!/^#about\b/.test(location.hash) || main.querySelector(".osn-cite")) return;
    var h = [].slice.call(main.querySelectorAll("h2,h3,h4")).filter(function(e){ return /\bcite\b/i.test(e.textContent); })[0], p = h && h.nextElementSibling;
    if(!p) return;
    if(!navigator.clipboard) return;
    var d = document.createElement("div"), b = document.createElement("button"), s = document.createElement("span");
    d.className = "osn-cite"; b.type = "button"; b.textContent = "Copy citation"; s.setAttribute("role", "status"); d.append(b, s); p.after(d);
    b.addEventListener("click", function(){
      var text = p.textContent.replace(/\s+/g, " ").trim(), html = p.innerHTML.replace(/ (style|class|target|rel)="[^"]*"/g, "");
      function ok(){ s.textContent = "Copied"; setTimeout(function(){ s.textContent = ""; }, 4000); }
      function plain(){ navigator.clipboard.writeText(text).then(ok, function(){ s.textContent = "Copying is blocked in this browser. Select the citation instead."; }); }
      try { navigator.clipboard.write([new ClipboardItem({"text/plain": new Blob([text], {type: "text/plain"}), "text/html": new Blob([html], {type: "text/html"})})]).then(ok, plain); }      /* keeps the italics in Word */
      catch(e){ plain(); }
    });
  }
  function soon(){ setTimeout(draw, 60); }
  window.addEventListener("hashchange", soon);
  main.addEventListener("click", function(e){ if(!e.target.closest(".osn-cite")) soon(); });
  soon();
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-report*/
if(OSN_PAGE.not.indexOf("osn-report") < 0) try{

/* Opens the reader's own email program with the book, chapter, page and address filled in (optimize_site.py).
   Words that are selected on the page are quoted. Nothing is sent until the reader sends it. */
(function(){
  var mail = document.querySelector('footer a[href^="mailto:andrew@"],[role=contentinfo] a[href^="mailto:andrew@"]'), data = document.getElementById("data"), D = null, picked = "";
  if(!mail || !data) return;
  var a = document.createElement("a");
  a.textContent = "Report a mistake on this page"; if(mail.className) a.className = mail.className; if(mail.getAttribute("style")) a.setAttribute("style", mail.getAttribute("style"));
  (mail.closest(".osn-foot-mail") || mail).before(a, " ");
  function fill(){
    D = D || JSON.parse(data.textContent);
    var id = decodeURIComponent(location.hash.slice(1)).split("~")[0], P = D.pages, page = P.filter(function(p){ return p.id === id; })[0] || P.filter(function(p){ return id.indexOf(p.id + "-") === 0; })[0] || P[0];
    var book = /Medical-Surgical/.test(location.pathname) ? "Med-Surg" : /Clinical_Nursing/.test(location.pathname) ? "Clinical Skills" : "Survival Math", n = String(D.meta.chapter || "").replace(/^(chapter|appendix)\s+/i, ""),
        where = book + (n ? (/^\d/.test(n) ? ", Ch. " : ", Appendix ") + n : "") + ", " + page.title;
    a.href = mail.getAttribute("href").split("?")[0] + "?subject=" + encodeURIComponent("Correction: " + where) + "&body=" + encodeURIComponent(
      "Page: " + where + "\r\nhttps://opensourcenursing.ca" + location.pathname.replace(/\.html$/, "") + "#" + page.id +
      "\r\n\r\nWhat it says now: " + (picked ? "\u201c" + picked + "\u201d" : "") + "\r\n\r\nWhat is wrong, and a source if you have one: \r\n");
  }
  document.addEventListener("selectionchange", function(){      /* choosing the link clears the selection, so remember it */
    var s = getSelection(), t = String(s).replace(/\s+/g, " ").trim();
    if(t && s.anchorNode && document.querySelector("main").contains(s.anchorNode)) picked = t.slice(0, 300);
  });
  window.addEventListener("hashchange", function(){ picked = ""; fill(); });
  a.addEventListener("pointerdown", fill); a.addEventListener("focus", fill); a.addEventListener("click", fill);
  fill();
  var log = document.querySelector('footer a[href="../errata"],[role=contentinfo] a[href="../errata"]');      /* the corrections page opens at this chapter's own */
  if(log) log.href = "../errata#" + (/Medical-Surgical/.test(location.pathname) ? "med" : /Clinical_Nursing/.test(location.pathname) ? "clinical" : "survival") + "-" + String(D.meta.chapter || "").replace(/^(chapter|appendix)\s+/i, "").toLowerCase();
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-outline*/
if(OSN_PAGE.not.indexOf("osn-outline") < 0) try{

/* "On this page" (optimize_site.py): only on a page with three headings or more that is longer than two screens, and only
   where the margin beside the text has room for it. The buttons leave the address alone, because it names the page. */
(function(){
  var main = document.querySelector("main"); if(!main) return;
  var st = document.createElement("style");
  st.textContent = ".osn-outline{position:fixed;z-index:5;overflow-y:auto;font-size:.875rem;line-height:1.35}.osn-outline[hidden]{display:none}" +
    ".osn-outline p{margin:0 0 .35rem;padding:0 0 0 .75rem;font-size:.8125rem;font-weight:700;color:var(--muted,#4A5566)}.osn-outline ul{list-style:none;margin:0;padding:0;border-left:1px solid var(--line,#D5DCE4)}.osn-outline li{margin:0;padding:0}" +
    ".osn-outline button{display:block;width:100%;min-height:0;margin:0 0 0 -1px;padding:.35rem .5rem .35rem .75rem;border:0;border-left:3px solid transparent;border-radius:0;background:none;color:var(--ink,#1B2430);font:inherit;text-align:left;cursor:pointer}" +
    ".osn-outline button:hover{text-decoration:underline;text-underline-offset:3px}.osn-outline button[aria-current]{border-left-color:#B3261E;font-weight:700}" +
    ".osn-outline button:focus-visible{outline:2px solid currentColor;outline-offset:-2px}@media print{.osn-outline{display:none!important}}";
  document.head.appendChild(st);
  var nav = document.createElement("nav"), H = [], key = "", wait, tick = 0;
  nav.className = "osn-outline"; nav.setAttribute("aria-label", "On this page"); nav.hidden = true;
  nav.innerHTML = '<p aria-hidden="true">On this page</p><ul></ul>'; main.insertAdjacentElement("afterend", nav);
  function top(){ var h = document.querySelector(".osn-header"); return h ? Math.max(0, h.getBoundingClientRect().bottom) : 0; }
  function draw(){
    H = [].filter.call(main.querySelectorAll(".bk-h2"), function(h){ return h.getClientRects().length && !h.closest(".bk-q,aside,figure,.osn-open"); });
    var first = main.querySelector(".bk-wrap") || main, right = H.length ? Math.max.apply(null, H.map(function(h){ return h.getBoundingClientRect().right; }).concat(first.getBoundingClientRect().right)) : 0, room = document.documentElement.clientWidth - right;
    if(H.length < 3 || room < 214 || main.getBoundingClientRect().height < innerHeight * 2){ nav.hidden = true; return; }
    var names = H.map(function(h){ return h.textContent.replace(/\s+/g, " ").trim(); });
    if(names.join("|") !== key){
      key = names.join("|");
      nav.lastChild.replaceChildren.apply(nav.lastChild, names.map(function(t, i){
        var li = document.createElement("li"), b = document.createElement("button"); b.type = "button"; b.textContent = t;
        b.addEventListener("click", function(){ var h = H[i]; if(!h) return; h.setAttribute("tabindex", "-1"); scrollTo({top: h.getBoundingClientRect().top + scrollY - top() - 20, behavior: "auto"}); h.focus({preventScroll: true}); });
        li.append(b); return li;
      }));
    }
    nav.hidden = false; nav.style.left = Math.round(right + 32) + "px"; nav.style.width = Math.min(240, Math.round(room - 48)) + "px";
    place();
  }
  function place(){
    tick = 0; if(nav.hidden) return;
    var t = top(), foot = document.querySelector("footer"), end = foot ? foot.getBoundingClientRect().top - 24 : innerHeight, now = -1;
    nav.style.maxHeight = Math.max(120, innerHeight - t - 56) + "px";
    nav.style.top = Math.min(t + 32, end - nav.offsetHeight) + "px";
    H.forEach(function(h, i){ if(h.getBoundingClientRect().top < t + 120) now = i; });
    if(innerHeight + scrollY >= document.documentElement.scrollHeight - 4) now = H.length - 1;
    [].forEach.call(nav.querySelectorAll("button"), function(b, i){ if(i === now) b.setAttribute("aria-current", "true"); else b.removeAttribute("aria-current"); });
  }
  function soon(){ clearTimeout(wait); wait = setTimeout(draw, 60); }
  new MutationObserver(soon).observe(main, {childList: true, subtree: true});
  addEventListener("resize", soon); addEventListener("load", soon);
  addEventListener("scroll", function(){ if(!tick) tick = requestAnimationFrame(place); }, {passive: true});
  soon();
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-pdf*/
if(OSN_PAGE.not.indexOf("osn-pdf") < 0) try{

/* The chapter as a PDF, beside "Start reading" (optimize_site.py). Clinical Skills has a file for each chapter. The other
   books open the unit or book PDF at the page where the chapter starts. */
(function(){
  var PDF = OSN_PAGE["osn-pdf.0"];
  function draw(){
    var row = document.querySelector("main .osn-x-row"), first = row && row.querySelector("a");
    if(!first || row.querySelector(".osn-pdf")) return;
    var a = document.createElement("a"); a.className = "osn-x-btn osn-pdf"; a.textContent = PDF.name; a.href = PDF.file;
    if(/^chapters\//.test(PDF.file)) a.setAttribute("download", ""); else { a.target = "_blank"; a.rel = "noopener"; }
    first.after(a);
    /* two or more files go together under one "Downloads" button */
    var files = [].filter.call(row.querySelectorAll("a.osn-x-btn"), function(x){ return /\.(pdf|pptx)(#|$)/.test(x.getAttribute("href")); });
    if(files.length < 2) return;
    var box = document.createElement("details"), s = document.createElement("summary"), list = document.createElement("span");
    box.className = "osn-dl"; s.className = "osn-x-btn"; s.textContent = "Downloads"; list.className = "osn-dl-list";
    files.forEach(function(x){ list.append(x); }); box.append(s, list); row.append(box);
    /* near the right edge of the screen, the list opens to the left */
    var side = function(){ list.style.left = list.style.right = ""; if(box.getBoundingClientRect().left + list.offsetWidth > document.documentElement.clientWidth - 8){ list.style.left = "auto"; list.style.right = "0"; } };
    side(); box.addEventListener("toggle", side); window.addEventListener("resize", side);
    box.addEventListener("keydown", function(e){ if(e.key === "Escape" && box.open){ box.open = false; s.focus(); } });
    document.addEventListener("click", function(e){ if(!box.contains(e.target)) box.open = false; });
  }
  draw(); window.addEventListener("hashchange", function(){ setTimeout(draw, 0); setTimeout(draw, 80); });
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-reach*/
if(OSN_PAGE.not.indexOf("osn-reach") < 0) try{

/* A table that scrolls sideways on a phone can be reached and scrolled with the keyboard (optimize_site.py) */
(function(){
  function reach(){
    [].forEach.call(document.querySelectorAll("main .tbl"), function(t){
      var c = t.querySelector("caption"), on = t.scrollWidth > t.clientWidth + 1;
      if(!t.osnReach && t.hasAttribute("tabindex")) return;      /* the chapter sees to it itself */
      if(on){ t.osnReach = 1; t.tabIndex = 0; t.setAttribute("role", "group"); t.setAttribute("aria-label", (c ? c.textContent.trim() : "Table") + ", scrolls sideways"); }
      else if(t.osnReach){ t.osnReach = 0; t.removeAttribute("tabindex"); t.removeAttribute("role"); t.removeAttribute("aria-label"); }
    });
  }
  function soon(){ setTimeout(reach, 80); }
  reach(); window.addEventListener("resize", reach); window.addEventListener("load", reach);
  window.addEventListener("hashchange", soon); document.addEventListener("click", soon);
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-lost*/
if(OSN_PAGE.not.indexOf("osn-lost") < 0) try{

/* An address the chapter does not have (an old bookmark, a mistyped link) opens the chapter's start page (optimize_site.py). */
(function(){
  function look(){
    var h = location.hash, now = document.querySelector("nav [aria-current],aside [aria-current],#side [aria-current]");
    if(h.length < 2 || h === "#home" || document.querySelector("main .osn-open")) return;
    /* the chapter marks "Start here" as the current page when it does not know an address; Chapter 28 marks nothing */
    if(now ? now.getAttribute("href") !== "#home" : document.getElementById("data").textContent.indexOf('"' + h.slice(1) + '"') >= 0) return;
    try{ if(document.getElementById(decodeURIComponent(h.slice(1)))) return; }catch(e){}
    history.replaceState(null, "", location.pathname + location.search + "#home");
    window.dispatchEvent(new Event("hashchange"));
  }
  look();
  window.addEventListener("hashchange", function(){ setTimeout(look, 0); });
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-figref*/
if(OSN_PAGE.not.indexOf("osn-figref") < 0) try{

/* "Table 5.4", "Figure 5.2", "Section 5.3" and "Chapter 12" in the text become links when they are on another page.
   The first mention on a page (or in one question) is enough. REFS is made by book_refs() in optimize_site.py from the
   captions and page titles: a number that the book does not have is never a link, so sections of laws stay plain text.
   On the References page only the number that opens a credit is ours; the others belong to the source. */
(function(){
  var REFS = OSN_PAGE["osn-figref.0"], main = document.querySelector("main"), want = null, KEY = "osn-figref";
  var RX = /\b(Figure|Table|[Ss]ection|Chapter)(s?)\s+((?:\d+|[AB])(?:\.\d+)?)((?:(?:,\s*(?:and\s+|or\s+)?|\s+(?:and|or|to)\s+|–)(?:\d+|[AB])(?:\.\d+)?(?![\w%.]*\w))*)/g;
  var SKIP = ".osn-other,a,button,label,summary,legend,nav,h1,h2,h3,h4,figcaption,caption,script,style,svg,textarea";
  function caption(k){ return [].filter.call(main.querySelectorAll("figcaption,caption"), function(c){ return c.textContent.replace(/\s+/g, " ").trim().split(" ").slice(0, 2).join(" ") === k; })[0]; }
  function link(kind, n, text, scope){
    var k = (kind === "Chapter" && n.indexOf(".") > 0 ? "Section" : kind.charAt(0).toUpperCase() + kind.slice(1)) + " " + n, u = REFS[k], fig = /^[FT]/.test(k);
    if(!u || u === "#" + location.hash.slice(1) || (fig && caption(k)) || scope.querySelector('a[data-ref="' + k + '"]')) return text;
    var a = document.createElement("a"); a.href = u; a.textContent = text; a.setAttribute("data-ref", k); return a;
  }
  function draw(){
    var w = document.createTreeWalker(main, 4), L = [], n, refs = /^#(references|about)$/.test(location.hash);
    while((n = w.nextNode())) if(/\b(Figure|Table|[Ss]ection|Chapter)s?\s+[\dAB]/.test(n.data) && !n.parentElement.closest(SKIP)) L.push(n);
    L.forEach(function(n){
      var x, at = 0, box = document.createElement("span"), scope = n.parentElement.closest(".bk-q") || main;
      if(refs && (n.data.search(/\S/) !== n.data.search(/\b(Figure|Table)\s/) || n.parentElement.closest("p,li,td,div").textContent.trim().indexOf(n.data.trim()) !== 0)) return;
      function add(t){ box.append(t); }
      RX.lastIndex = 0;
      while((x = RX.exec(n.data))){
        if(refs && at) break;
        add(n.data.slice(at, x.index)); at = x.index + x[0].length;
        /* one number: the whole "Table 5.4" is the link; "Sections 1.3 and 1.4": each number is */
        var seen = {querySelector: function(q){ return box.querySelector(q) || scope.querySelector(q); }};
        if(!x[2]){ add(link(x[1], x[3], x[0].slice(0, x[0].length - x[4].length), seen)); add(x[4]); continue; }
        add(x[1] + x[2] + " "); add(link(x[1], x[3], x[3], seen));
        x[4].split(/((?:\d+|[AB])(?:\.\d+)?)(?=,|\s|–|$)/).forEach(function(t, i){ if(t) add(i % 2 ? link(x[1], t, t, seen) : t); });
      }
      if(!box.querySelector("a")) return;
      add(n.data.slice(at)); n.replaceWith.apply(n, [].slice.call(box.childNodes));
    });
  }
  function go(k){
    var c = caption(k), b = c && (c.closest("figure,.tbl,table") || c); if(!b) return;
    if(!b.hasAttribute("tabindex")) b.tabIndex = -1;
    b.focus({preventScroll: true}); window.scrollTo({top: b.getBoundingClientRect().top + window.scrollY - 90, behavior: "instant"});
  }
  function show(k){ [0, 70, 200].forEach(function(ms){ setTimeout(go, ms, k); }); }
  function soon(){ setTimeout(draw, 0); setTimeout(draw, 90); }
  document.addEventListener("click", function(e){
    var a = e.target.closest && e.target.closest("a[data-ref]"), k = a && a.getAttribute("data-ref"); want = null; soon();
    if(!k || !/^[FT]/.test(k) || e.ctrlKey || e.metaKey || e.shiftKey) return;
    if(a.getAttribute("href").charAt(0) === "#") want = k; else try { sessionStorage.setItem(KEY, k); } catch(x){}      /* in another chapter */
  }, true);
  window.addEventListener("hashchange", function(){ var k = want; want = null; soon(); if(k) show(k); });
  try { want = sessionStorage.getItem(KEY); sessionStorage.removeItem(KEY); } catch(x){}
  if(want && !(history.state && history.state.osnY)) show(want);
  want = null; soon();
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-term-read*/
if(OSN_PAGE.not.indexOf("osn-term-read") < 0) try{

/* Under a flashcard: the page of the chapter that explains the term. It is the page where the term is in bold, or else
   the one that uses it most. No line for a term that the chapter's own pages do not use (optimize_site.py) */
(function(){
  var D = JSON.parse(document.getElementById("data").textContent), main = document.querySelector("main"), T = D.terms || [], P = null, found = {};
  if(!T.length || !main) return;
  /* On paper the Key terms page is the whole list, not one flashcard and its buttons */
  function paper(on){
    var old = main.querySelector(".osn-terms-paper"), h, dl;
    if(old) old.remove();
    document.documentElement.classList.remove("osn-terms-on");
    if(!on || location.hash !== "#terms") return;
    h = [].filter.call(main.querySelectorAll(".bk-title,h1"), function(e){ return e.getClientRects().length; })[0];
    if(!h) return;
    if(h.parentElement.matches("header")) h = h.parentElement;      /* chapter 27 */
    dl = document.createElement("dl"); dl.className = "osn-terms-paper";
    T.forEach(function(x){ var b = document.createElement("div"), t = document.createElement("dt"), d = document.createElement("dd"); t.innerHTML = x.t; d.innerHTML = x.d; b.append(t, d); dl.append(b); });
    h.after(dl); document.documentElement.classList.add("osn-terms-on");
  }
  addEventListener("beforeprint", function(){ paper(true); });
  addEventListener("afterprint", function(){ paper(false); });
  function low(s){ return s.toLowerCase().replace(/\u2019/g, "'").replace(/\s+/g, " ").trim(); }
  function text(h){ var t = document.createElement("template"); t.innerHTML = h; return t.content; }
  function where(i){
    if(i in found) return found[i];
    if(!P) P = D.pages.filter(function(p){ return /^(\w+\.\d+ |Introduction)/.test(p.title); }).map(function(p){ var c = text(p.html || p.body || p.content || "");
      return {p: p, t: low(c.textContent), b: [].map.call(c.querySelectorAll("strong,b,dfn"), function(e){ return low(e.textContent).replace(/[.:,]$/, ""); })}; });
    var t = low(text(T[i].t).textContent), all = [t, t.replace(/\s*\([^)]*\)/g, "").trim()].concat((t.match(/\([^)]{2,}\)/g) || []).map(function(x){ return x.slice(1, -1); })), best = null, most = 0;
    var bold = P.filter(function(x){ return x.b.some(function(b){ return all.indexOf(b) >= 0; }); })[0];
    if(!bold) P.forEach(function(x){ var n = 0; all.forEach(function(a){ var at = -1;
      while((at = x.t.indexOf(a, at + 1)) >= 0) if(!/[\w-]/.test(x.t.charAt(at - 1)) && !/^(?!e?s\b)[\w-]/.test(x.t.slice(at + a.length))) n++; }); if(n > most){ most = n; best = x; } });
    return found[i] = (bold || best || {p: null}).p;
  }
  function draw(){
    var card = [].filter.call(main.querySelectorAll(".bk-flash,#fc.card,.card:has(>#fc-card)"), function(e){ return e.getClientRects().length; })[0], old = main.querySelector(".osn-term-read"), hit = -1, at = 1e9, box, page, p, a;
    if(card){
      var s = low(card.textContent);
      T.forEach(function(x, i){ var d = low(text(x.d).textContent), t = low(text(x.t).textContent), k = d.length > 12 && s.indexOf(d) >= 0 ? -1 : s.indexOf(t);
        if(k < 0 && !(d.length > 12 && s.indexOf(d) >= 0)) return;
        if(k < at || (k === at && t.length > low(T[hit].t).length)){ at = k; hit = i; } });
    }
    page = hit >= 0 ? where(hit) : null;
    if(!page){ if(old) old.style.visibility = "hidden"; if(!card && old) old.remove(); return; }
    if(old && old.getAttribute("data-term") === String(hit)) return;
    p = old || document.createElement("p"); p.className = "osn-term-read"; p.style.visibility = ""; p.setAttribute("data-term", hit); p.textContent = "Read about it: ";
    a = document.createElement("a"); a.href = "#" + page.id; a.textContent = page.title; p.append(a);
    if(old) return;
    for(box = card; box.parentElement !== main && !box.parentElement.matches(".bk-wrap") && !box.parentElement.querySelector("dl,.bk-gloss,h1,h2,h3"); ) box = box.parentElement;
    /* below the Previous and Next buttons, so that a long title never moves them */
    for(var n = box.nextElementSibling, i = 0; n && i < 6 && !n.matches("dl,h2,h3,details") && !n.querySelector("dl,h2,h3"); n = n.nextElementSibling, i++)
      if(/^\W*(previous|next)/i.test(n.textContent) || (n.matches("button") && box.matches("button:not(.bk-flash)"))) box = n;
    box.after(p);
  }
  function list(){      /* chapter 28 shows every card at once: the link comes with the definition */
    [].forEach.call(main.querySelectorAll("#cards > .card > .d:not([hidden])"), function(d){
      if(d.querySelector("a")) return;
      var t = low(d.parentElement.querySelector(".t").textContent), i = T.map(function(x){ return low(text(x.t).textContent); }).indexOf(t), page = i >= 0 && where(i), s, a;
      if(!page) return;
      s = document.createElement("span"); s.style.cssText = "display:block;margin-top:.4rem"; a = document.createElement("a"); a.href = "#" + page.id; a.textContent = page.title;
      s.append("Read about it: ", a); d.append(s);
    });
  }
  function both(){ draw(); list(); }
  function soon(){ setTimeout(both, 0); setTimeout(both, 100); }
  ["click", "keyup"].forEach(function(e){ document.addEventListener(e, function(){ if(/term/.test(location.hash)) soon(); }); });
  window.addEventListener("hashchange", soon); soon();
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-found*/
if(OSN_PAGE.not.indexOf("osn-found") < 0) try{

/* The Search page adds ?find=word|other word to a chapter's address (optimize_site.py). This goes to the first place
   the words appear on that page and highlights them all. It changes nothing in the text itself. */
(function(){
  var m = /[?&]find=([^&]+)/.exec(location.search), main = document.querySelector("main");
  if(!m || !main || !document.createTreeWalker) return;
  var words = [], moved = false, lit = window.CSS && CSS.highlights && window.Highlight;
  try { words = decodeURIComponent(m[1].replace(/\+/g, " ")).split("|").filter(function(w){ return w.length > 1; }).slice(0, 12); } catch(e){ return; }
  if(!words.length) return;
  function plain(s){   /* one character out for each one in, so places in the text stay the same */
    return s.replace(/[\s\S]/g, function(c){ var d = c.normalize ? c.normalize("NFKD").charAt(0).toLowerCase() : c.toLowerCase(); return d.length === 1 ? d : c; });
  }
  function isWord(c){ return !!c && /[a-z0-9]/.test(c); }
  /* The text of each paragraph, heading, list item or cell as one piece, because PaCO<sub>2</sub> is two */
  function pieces(){
    var out = [], w = document.createTreeWalker(main, NodeFilter.SHOW_TEXT), n, last = null;
    var at = document.getElementById(location.hash.slice(1));   /* a heading inside a long page */
    var head = at && /^H[1-6]$/.test(at.tagName) ? at : [].filter.call(main.querySelectorAll("h1,h2"), function(h){ return h.offsetParent; })[0];
    while((n = w.nextNode())){
      var el = n.parentElement;
      if(head && head.compareDocumentPosition(n) & 2) continue;   /* above the heading */
      if(!el || el.closest("script,style,h1,.osn-kicker,[aria-hidden=true]") || !el.offsetParent) continue;
      var box = el.closest("p,li,td,th,h2,h3,h4,h5,dt,dd,figcaption,summary,button,div,section") || main;
      if(!last || last.box !== box) out.push(last = {box: box, text: "", nodes: []});
      last.nodes.push([last.text.length, n]); last.text += n.data;
    }
    return out;
  }
  function spot(piece, at, isEnd){
    for(var i = piece.nodes.length - 1; i > 0; i--) if(piece.nodes[i][0] < at || (!isEnd && piece.nodes[i][0] === at)) break;
    return [piece.nodes[i][1], at - piece.nodes[i][0]];
  }
  function look(){
    var out = [];
    pieces().forEach(function(piece){
      var hay = plain(piece.text);
      words.forEach(function(t){
        for(var i = hay.indexOf(t); i >= 0 && out.length < 400; i = hay.indexOf(t, i + t.length)){
          var end = i + t.length;
          if(isWord(t.charAt(0)) && isWord(hay.charAt(i - 1))) continue;
          if(t.length <= 4 && isWord(t.charAt(t.length - 1)) && isWord(hay.charAt(end)) && !(hay.charAt(end) === "s" && !isWord(hay.charAt(end + 1)))) continue;
          if(t === "ms" && hay.charAt(end) === ".") continue;
          var r = document.createRange(), s = spot(piece, i, false), e = spot(piece, end, true);
          r.setStart(s[0], s[1]); r.setEnd(e[0], e[1]); out.push(r);
        }
      });
    });
    return out.sort(function(x, y){ return x.compareBoundaryPoints(Range.START_TO_START, y); });
  }
  function show(){
    var found = look();
    if(!found.length) return;
    if(lit){
      var st = document.createElement("style");
      st.textContent = "::highlight(osn-found){background-color:#FFE08A;color:#1F2933}";
      document.head.appendChild(st);
      CSS.highlights.set("osn-found", new Highlight(...found));
    }
    if(moved) return;
    var y = found[0].getBoundingClientRect().top + window.pageYOffset - window.innerHeight * 0.3;
    if(y > 60) window.scrollTo(0, y);
  }
  ["wheel", "touchmove", "keydown"].forEach(function(e){ window.addEventListener(e, function(){ moved = true; }, {passive: true, once: true}); });
  function start(){ setTimeout(show, 350); }   /* after the page has set its text beside its figures */
  if(document.readyState === "complete") start(); else window.addEventListener("load", start);
  window.addEventListener("hashchange", function(){   /* another page of the chapter: the search is over */
    if(lit) CSS.highlights.delete("osn-found");
    try { history.replaceState(history.state, "", location.pathname + location.hash); } catch(e){}
  });
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-next-chapter*/
if(OSN_PAGE.not.indexOf("osn-next-chapter") < 0) try{

/* The last page of a chapter gets a link to the next chapter, beside "Previous" (optimize_site.py) */
(function(){
  var NEXT = OSN_PAGE["osn-next-chapter.0"];
  function add(){
    var pager = document.querySelector("main .pager") || document.querySelector(".pager");
    if(!pager || pager.querySelectorAll("a").length !== 1 || location.hash.slice(1) !== NEXT.last) return;
    var a = document.createElement("a"), s = document.createElement("small");
    a.className = "next"; a.rel = "next"; a.href = NEXT.file;
    s.textContent = "Next chapter \u2192"; a.appendChild(s); a.appendChild(document.createTextNode(NEXT.title));
    pager.appendChild(a);
  }
  function soon(){ setTimeout(add, 0); }   /* after the chapter has drawn the page */
  window.addEventListener("hashchange", soon);
  if(document.readyState === "complete") soon(); else window.addEventListener("load", soon);
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-other*/
if(OSN_PAGE.not.indexOf("osn-other") < 0) try{

/* At the end of the Summary page: the same topic in the other two books (_tools/other_books.json), and simulations that
   practise it (_tools/sim_reading.json, which also gives the simulator its "Read more" list) (optimize_site.py) */
(function(){
  var BOOKS = OSN_PAGE["osn-other.1"], SIMS = OSN_PAGE["osn-other.0"];
  function list(s, id, title, L){
    if(!L.length) return;
    var h = document.createElement("h2"), u = document.createElement("ul");
    h.id = id; h.textContent = title;
    L.forEach(function(x){ var i = document.createElement("li"), a = document.createElement("a"); a.href = x[0]; a.textContent = x[1]; i.append(a, " (" + x[2] + ")"); u.append(i); });
    s.append(h, u);
  }
  function draw(){
    var main = document.querySelector("main"), pager = main && main.querySelector(".pager"), s = document.createElement("section");
    var old = main.querySelector(".osn-other"), here = location.hash.slice(1) === "summary";
    if(old && !here) old.remove();      /* some chapters keep the end of the page when they change it */
    if(!pager || !here || old) return;
    s.className = "osn-other"; s.setAttribute("aria-label", "More on this topic");
    list(s, "osn-other-h", "In the other books", BOOKS); list(s, "osn-sims-h", "Practise in the EHR simulator", SIMS);
    pager.before(s);
  }
  function soon(){ setTimeout(draw, 0); setTimeout(draw, 80); }
  window.addEventListener("hashchange", soon); document.addEventListener("click", soon); soon();
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-names*/
if(OSN_PAGE.not.indexOf("osn-names") < 0) try{

/* Spoken names that match the words on screen (WCAG 2.5.3 Label in Name), added by optimize_site.py.
   Voice control users say what they see ("click Theme"), so a button or link whose hidden name
   (aria-label) leaves out its visible words cannot be reached that way. Such controls are named by their own
   words instead, including when a chapter changes a name later (a flipped flash card, a new theme, a score). */
(function(){
  "use strict";
  function words(s){ return String(s || "").toLowerCase().replace(/[^0-9a-z\u00c0-\u024f]+/g, " ").trim(); }
  function shows(c){ var cs = getComputedStyle(c); return cs.display !== "none" && cs.visibility !== "hidden"; }
  /* the words on screen, joined the way checkers join them */
  function seen(el){
    var t = "";
    (function walk(n){
      for(var c = n.firstChild; c; c = c.nextSibling){
        if(c.nodeType === 3) t += c.data;
        else if(c.nodeType === 1 && shows(c)) walk(c);
      }
    })(el);
    return t.replace(/\s+/g, " ").trim();
  }
  function hasText(n){ return /[0-9A-Za-z\u00c0-\u024f]/.test(n.textContent || ""); }
  /* put a space between pieces of text that sit side by side, so "Term" + "abscess" is read as two words */
  function spaceOut(el){
    for(var c = el.firstChild; c; c = c.nextSibling){
      var nx = c.nextSibling;
      if(c.nodeType === 1) spaceOut(c);
      if(!nx || (c.nodeType !== 1 && nx.nodeType !== 1)) continue;
      if(!(c.textContent || "").trim() || !(nx.textContent || "").trim()) continue;
      if(/\s$/.test(c.textContent) || /^\s/.test(nx.textContent)) continue;
      el.insertBefore(document.createTextNode(" "), nx);
    }
  }
  function fix(el){
    var label = el.getAttribute("aria-label");
    if(label === null) return;
    var v = seen(el);
    if(!v || words(label).indexOf(words(v)) >= 0) return;
    var header = el.closest("header, .osn-header");
    /* a short logo such as "ON" that repeats a link beside it: hide the copy from assistive technology */
    if(v.length <= 3 && header){
      var links = header.querySelectorAll("a[href]");
      for(var i = 0; i < links.length; i++){
        if(links[i] !== el && links[i].getAttribute("href") === el.getAttribute("href") && seen(links[i]).length > 3){
          el.removeAttribute("aria-label"); el.setAttribute("aria-hidden", "true"); el.setAttribute("tabindex", "-1");
          return;
        }
      }
      el.setAttribute("aria-label", v + ": " + label);
      return;
    }
    /* everything else is named by its own words: hidden words that are shown on screen are read out too */
    el.removeAttribute("aria-label");
    var hidden = el.querySelectorAll('[aria-hidden="true"]');
    for(var j = 0; j < hidden.length; j++){ if(hasText(hidden[j]) && shows(hidden[j])) hidden[j].removeAttribute("aria-hidden"); }
    spaceOut(el);
  }
  /* only controls whose name comes from their words: links, buttons and their look-alikes */
  var CONTROLS = 'a[href][aria-label], button[aria-label], summary[aria-label], [role="button"][aria-label], [role="link"][aria-label], [role="tab"][aria-label], [role="menuitem"][aria-label], [role="option"][aria-label]';
  function scan(root){
    if(root.nodeType !== 1) return;
    var list = root.querySelectorAll(CONTROLS);
    for(var i = 0; i < list.length; i++) fix(list[i]);
  }
  var queued = false;
  function soon(){ if(queued) return; queued = true; setTimeout(function(){ queued = false; scan(document.body); }, 0); }
  new MutationObserver(soon).observe(document.body, {subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: ["aria-label"]});
  if(document.readyState === "complete") scan(document.body); else window.addEventListener("load", function(){ scan(document.body); });
  scan(document.body);
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-side-menu*/
if(OSN_PAGE.not.indexOf("osn-side-menu") < 0) try{

/* One side menu for every chapter (optimize_site.py). Each chapter was built with its own menu markup; this names the
   parts so one style fits them all, and draws one progress bar from the chapter's own "1 of 19 pages read" line.
   The chapter's own line is only hidden from view, so its code and its screen-reader announcements still work. */
(function(){
  var side = document.getElementById("side"), q = document.getElementById("q"), toc = document.getElementById("toc");
  if(!side || !q || !toc) return;
  /* The same page stands under the same heading in every menu: Summary ends "Chapter", Key Terms begins "Study" */
  function sort(){
    var L = [].filter.call(toc.querySelectorAll("ul,ol"), function(u){ return !u.parentElement.closest("li"); }), c = L[0], s = L[1];
    function is(li, w){ var x = li && li.querySelector("a"); return !!x && x.getAttribute("href") === w; }
    if(!c || !s) return;
    if(is(s.firstElementChild, "#summary")) c.append(s.firstElementChild);
    if(is(c.lastElementChild, "#terms")) s.prepend(c.lastElementChild);
  }
  sort(); new MutationObserver(sort).observe(toc, {childList: true, subtree: true});
  /* The menu scrolls by itself: when another page opens, bring its line into view. Leave it alone at any other time, so it never moves under the reader's hand. */
  var last = "", soon = 0;
  function show(){
    var a = toc.querySelector("[aria-current]"), s = toc;
    if(!a || a.getAttribute("href") === last || !a.getClientRects().length) return;
    while(s && s !== document.body && !/auto|scroll/.test(getComputedStyle(s).overflowY)) s = s.parentElement;
    if(!s || s === document.body) return;
    var r = a.getBoundingClientRect(), b = s.getBoundingClientRect(), low = Math.min(b.bottom, innerHeight);
    if(b.right <= 0 || b.left >= innerWidth) return;   /* the menu of a phone, while it is closed */
    last = a.getAttribute("href");
    if(r.top < Math.max(b.top, 0) + 8 || r.bottom > low - 8) s.scrollTo({top: s.scrollTop + r.top - b.top - (low - b.top) / 2, behavior: "instant"});
  }
  function later(){ clearTimeout(soon); soon = setTimeout(show, 60); }
  new MutationObserver(later).observe(toc, {childList: true, subtree: true, attributes: true, attributeFilter: ["aria-current"]});
  new IntersectionObserver(later).observe(toc); addEventListener("load", later); later();
  /* On a phone the menu opens at the page being read. In a few chapters it opens above the text and the whole page scrolls. */
  document.addEventListener("click", function(e){
    if(!e.target.closest || !e.target.closest(".osn-header button,.menu-btn")) return;
    setTimeout(function(){
      last = ""; show();
      var on = document.activeElement, a = toc.querySelector("[aria-current]"), r = a && a.getClientRects().length && a.getBoundingClientRect();
      if(r && getComputedStyle(side).position === "static" && innerWidth < 900 && (r.top < 60 || r.bottom > innerHeight)) scrollBy({top: r.top - innerHeight / 2, behavior: "instant"});
      if(r && side.contains(on) && on !== a) a.focus({preventScroll: true});   /* chapters that move the keyboard into the menu: to the same line */
    }, 120);
  });
  var parts = [], kids = side.children, i, e;
  for(i = 0; i < kids.length; i++){
    e = kids[i];
    if(e === toc || e === q || e.contains(q) || e.tagName === "LABEL") break;
    if(!e.classList.contains("portal-nav-row")) parts.push(e);
  }
  /* one chapter keeps the book and chapter names together in a box */
  if(parts.length && parts[0].classList.contains("brand") && parts[0].children.length === 2)
    parts = [parts[0].children[0], parts[0].children[1]].concat(parts.slice(1));
  if(parts.length < 3) return;
  var olds = parts.slice(2);
  function read(){
    var t = olds.map(function(o){ return o.textContent; }).join(" ");
    return { p: /(\d+) of (\d+) pages/.exec(t), q: /(\d+) of (\d+) questions/.exec(t) };
  }
  var box = document.createElement("div");
  box.className = "osn-s-prog"; box.setAttribute("aria-hidden", "true");
  box.innerHTML = '<span class="osn-s-track"><i></i></span><span></span>';
  function draw(){
    var r = read(); if(!r.p) return false;
    box.querySelector("i").style.width = (100 * r.p[1] / r.p[2]) + "%";
    box.lastChild.textContent = r.p[0] + " read" + (r.q ? " \u00b7 " + r.q[1] + " of " + r.q[2] + " correct" : "");
    return true;
  }
  function start(){
    if(!draw()) return false;   /* no progress line yet, or wording this does not know: leave the menu as it was */
    parts[0].classList.add("osn-s-book"); parts[1].classList.add("osn-s-chap");
    olds.forEach(function(o){ o.classList.add("osn-s-old"); });
    q.parentNode === side ? side.insertBefore(box, olds[0]) : olds[0].parentNode.insertBefore(box, olds[0]);
    side.classList.add("osn-side");
    var mo = new MutationObserver(draw);
    olds.forEach(function(o){ mo.observe(o, {childList: true, characterData: true, subtree: true}); });
    return true;
  }
  if(!start()) window.addEventListener("load", function(){ setTimeout(start, 0); });
  /* A word that is not in this chapter may be in another: carry it over to the search of all three books */
  var more = document.createElement("a");
  more.className = "osn-s-all"; more.hidden = true;
  q.insertAdjacentElement("afterend", more);
  function offer(){
    var v = q.value.trim();
    more.hidden = v.length < 2;
    more.href = "../search?q=" + encodeURIComponent(v);
    more.textContent = "Search all three books for \u201c" + v + "\u201d";
  }
  q.addEventListener("input", offer);
  window.addEventListener("pageshow", offer);
  /* One preview for the results of every chapter: whole words from the page itself, with the search word marked.
     The chapter still finds the pages and opens them; only the words inside each result are written again. */
  var list = side.querySelector("#results,#searchResults,#sr"), data = document.getElementById("data"), D = null, texts = {};
  if(!list || !data) return;
  function plain(html){
    var d = new DOMParser().parseFromString(String(html || ""), "text/html");
    d.querySelectorAll("script,style,svg,.sr-only,.visually-hidden").forEach(function(e){ e.remove(); });
    d.querySelectorAll("p,li,h1,h2,h3,h4,td,th,tr,div,section,figcaption,caption,summary,dt,dd,br,button").forEach(function(e){ e.after("\u2028"); });
    d.querySelectorAll("span[class],b,strong").forEach(function(e){ if(e.nextSibling && /^[\p{L}\p{N}]/u.test(e.nextSibling.textContent) && /\p{L}{3}$/u.test(e.textContent)) e.after(" "); });
    return d.body.textContent.replace(/\s*\u2028[\s\u2028]*/g, "\u2028").replace(/[^\S\u2028]+/g, " ").replace(/ ([.,;:)])/g, "$1").replace(/^\u2028|\u2028$/g, "").trim();
  }
  function words(x){ return typeof x === "string" ? (x.length > 2 ? x + " " : "") : x && typeof x === "object" ? Object.values(x).map(words).join(" ") : ""; }
  function textOf(p){
    if(texts[p.id] === undefined){
      var t = plain(p.html);
      (p.qids || []).forEach(function(i){ var x = Array.isArray(D.questions) ? D.questions.filter(function(y){ return y.id === i; })[0] : D.questions[i]; if(x) t += " " + plain(x.stem) + " " + plain(words(x.opts)); });
      if(p.kind === "terms" || p.id === "terms") (D.terms || []).forEach(function(x){ t += " " + plain(x.t + ": " + x.d); });
      texts[p.id] = t.indexOf(p.osnT) === 0 ? t.slice(p.osnT.length).trim() : t;
    }
    return texts[p.id];
  }
  function place(t, w){      /* where the word starts, at the start of a word if it can be */
    var low = t.replace(/\u0130/g, "I").toLowerCase(), i = low.indexOf(w), first = i;
    while(i > 0 && /[\p{L}\p{N}]/u.test(t.charAt(i - 1))) i = low.indexOf(w, i + 1);
    return low.length !== t.length ? -1 : i < 0 ? first : i;
  }
  function again(){
    var v = q.value.trim().toLowerCase();
    if(v.length < 2) return;
    D = D || JSON.parse(data.textContent);
    D.pages.forEach(function(p){ if(p.osnT === undefined) p.osnT = plain(p.title); });
    list.querySelectorAll("a,button").forEach(function(a){
      if(a.osnFor === v && a.querySelector(".osn-r-t")) return;
      var id = (a.getAttribute("href") || "").replace(/^[^#]*#?/, "") || a.dataset.id || a.dataset.go, said = a.textContent.replace(/\s+/g, " ").trim(),
          p = D.pages.filter(function(x){ return x.id === id; })[0] || D.pages.filter(function(x){ return said.indexOf(x.osnT) === 0; }).sort(function(x, y){ return y.osnT.length - x.osnT.length; })[0];
      if(!p) return;
      var t = textOf(p), w = v, i = place(t, w);
      if(i < 0) v.split(/\s+/).filter(function(x){ return x.length > 2; }).some(function(x){ i = place(t, w = x); return i >= 0; });
      var name = document.createElement("b"); name.className = "osn-r-t"; name.textContent = p.osnT;
      a.textContent = ""; a.append(name); a.osnFor = v; a.classList.add("osn-r");
      if(i < 0){      /* say where it is without showing the answer */
        var why = (p.qids || []).some(function(n){ var x = D.questions.filter(function(y){ return y.id === n; })[0]; return x && place(plain(words(x.rat)), v) >= 0; });
        if(why){ var note = document.createElement("span"); note.className = "osn-r-s"; note.textContent = "In the explanation of an answer"; a.append(note); }
        return;
      }
      var s = i < 50 ? 0 : t.indexOf(" ", i - 50) + 1, e = Math.min(t.length, i + w.length + 80), line = t.lastIndexOf("\u2028", i - 1) + 1, stop = 0;
      if(s > i) s = i;
      if(line > s) s = line; stop = t.indexOf("\u2028", Math.max(i + w.length, s + 60));      /* a preview starts in the word's own paragraph or table cell */
      if(stop > 0 && stop < e) e = stop;
      while(e < t.length && !/\s/.test(t.charAt(e))) e++;
      var some = document.createElement("span"), m = document.createElement("mark"); some.className = "osn-r-s"; m.textContent = t.slice(i, i + w.length);
      some.append((s && s !== line ? "\u2026 " : "") + t.slice(s, i), m, t.slice(i + w.length, e).replace(/\u2028/g, " ") + (e < t.length && e !== stop ? " \u2026" : ""));
      a.append(some);
    });
  }
  new MutationObserver(again).observe(list, {childList: true, subtree: true});
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-book*/
if(OSN_PAGE.not.indexOf("osn-book") < 0) try{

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

}catch(e){ setTimeout(function(){ throw e; }); }

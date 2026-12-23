/* The "Find a topic" box on the index and the glossary. Built here, so a page with no scripts simply shows the whole list. */
(function(){
var host=document.querySelector("[data-find]");if(!host)return;
var gl=host.getAttribute("data-find")==="term",nav=document.querySelector(".ix-nav");
function norm(s){return s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"").replace(/[’']/g,"").replace(/[^a-z0-9.%÷×]+/g," ").trim();}
function has(t,q){return q.every(function(w){return (" "+t).indexOf(" "+w)>=0;});}
host.innerHTML='<label for="findq">'+(gl?"Find a term":"Find a topic or a drug")+'</label><input id="findq" type="search" autocomplete="off" autocapitalize="none" spellcheck="false" placeholder="'+(gl?"e.g. diluent, drop factor":"e.g. heparin, rounding")+'"><p id="findn" role="status"></p>';
var box=host.querySelector("input"),say=host.querySelector("p"),rows=[],m="";
if(gl)document.querySelectorAll("dl.gloss dt").forEach(function(dt){var dd=dt.nextElementSibling;rows.push({els:[dt,dd],t:norm(dt.textContent),w:norm(dd.textContent)});});
else document.querySelectorAll("ul.ix li").forEach(function(li){
  var r=li.querySelector(".ix-r"),t=li.textContent.slice(0,r?li.textContent.length-r.textContent.length:undefined).trim(),sub=li.classList.contains("ix-s");
  if(!sub)m=t;rows.push({els:[li],t:norm(sub?m+" "+t:t),w:norm((li.getAttribute("data-w")||"")+" "+(li.getAttribute("data-also")||"")),sub:sub,head:!r});
});
function run(){
  var q=norm(box.value).split(" ").filter(Boolean).map(function(w){return w.length>4?w.replace(/s$/,""):w;}),on=q.length>0,n=0,by=function(f){return rows.map(function(r){return on?has(f(r),q):true;});},hit=by(function(r){return r.t;});
  if(on&&!gl)hit=by(function(r){return r.t+" "+r.w;});
  else if(on&&hit.indexOf(true)<0)hit=by(function(r){return r.t+" "+r.w;});
  if(!gl)rows.forEach(function(r,i){if(r.sub&&hit[i])for(var k=i-1;k>=0;k--)if(!rows[k].sub){hit[k]=true;break;}});   /* a sub-entry needs the line above it */
  rows.forEach(function(r,i){r.els.forEach(function(e){e.hidden=!hit[i];});if(hit[i]&&!r.head)n++;});
  document.querySelectorAll(".ix-l").forEach(function(s){s.hidden=!s.querySelector("li:not([hidden])");});
  if(nav)nav.hidden=on;
  say.textContent=!on?"":n?n+(n===1?" match":" matches"):"Nothing found. Try a shorter word"+(gl?", or look in the index.":", or the drug’s generic name.");
}
var wait;box.addEventListener("input",function(){clearTimeout(wait);wait=setTimeout(run,120);});
box.addEventListener("keydown",function(e){if(e.key==="Escape"){box.value="";run();}});
if(box.value)run();
window.addEventListener("pageshow",function(){if(box.value)run();});
})();

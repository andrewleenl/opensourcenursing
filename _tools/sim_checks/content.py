"""What the simulations themselves say, for every patient: nothing in the chart is dated after the shift starts, no line or result shares an id
with another, a filled-in background alone earns nothing and sets off no reply, words that have nothing to do with the patient earn nothing,
a typed dose is read as a number, a student who charts nothing earns nothing, every order a reply can add has a label that scans, and nothing was ordered or given by IV before the patient had arrived or had an IV."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from simlib import serve, launch, files_and_ids
from playwright.sync_api import sync_playwright
FILES,ONLY=files_and_ids(); B=serve(); bad=0
PLAIN={'en':'Hello, this is the student nurse on the unit. I clearly heard the other nurse through the door, and there are three reasons to answer. Everyone considered it already ordered; thank you.',
       'fr':'Bonjour, ici la personne étudiante de l’unité. Trois collègues sont maintenant arrivées et la porte est ouverte. Merci beaucoup.'}
DATES='''()=>{const out=[];for(const id in SCN){const s=SCN[id],st=s.unit.shiftStart;for(const p of Object.values(s.patients)){
  const late=(w,t)=>{if(typeof t==='number'&&t>st)out.push(`${id} ${p.id}: ${w} is dated ${hm(t)}, after the shift starts (${hm(st)})`)};
  for(const k of ['orders','results','reports','vitals','notes','io','glucose','weights','prn']) for(const x of p[k]||[]){late(k+' '+(x.id||x.test||''),x.t);if(x.reassess)late(k+' reassessment',x.reassess.t)}
  for(const l of p.lda||[]){late('line '+l.type,l.inserted);late('line '+l.type,l.last?.t);if(l.last&&l.inserted>l.last.t)out.push(`${id} ${p.id}: ${l.type} was checked before it was put in`)}
  for(const k in p.mar||{})late('dose '+k,p.mar[k].t);
  for(const k of ['orders','results','lda','notes']){const i=(p[k]||[]).map(x=>x.id).filter(Boolean);i.filter((x,n)=>i.indexOf(x)!==n).forEach(x=>out.push(`${id} ${p.id}: ${k} id ${x} is used twice`))}}}return out}'''
ARRIVE='''()=>{const out=[];for(const id in SCN){const s=SCN[id],u=(s.units||[]).find(k=>UNITS[k]);if(!u)continue;
  ACT.openUnit({dataset:{u}});ui.name='T';ACT.startScenario({dataset:{id}});
  for(const q of S.assigned){const p=S.pts[q],gt=p.orders.find(o=>o.type==='gcd')?.t??-1e9,at=Math.min(gt,...p.vitals.map(v=>v.t),...p.lda.map(l=>l.inserted),...p.results.map(r=>r.t));
    for(const o of p.orders)if(gt>Y(10)&&o.t<at)out.push(`${id} ${q}: order ${o.id} is dated ${hm(o.t)}, before the patient arrived (${hm(at)})`);
    const iv=p.lda.filter(l=>/IV|port|arter/i.test(l.type)).map(l=>l.inserted);
    for(const [k,d] of Object.entries(p.mar)){const o=p.orders.find(x=>x.id===k.split('@')[0]);if(o&&d.given&&/^IV/.test(o.med.route)&&!iv.some(t=>t<=d.t))out.push(`${id} ${q}: ${o.med.name} was given IV at ${hm(d.t)}, before there was an IV`)}}
  S=null;localStorage.clear()}return out}'''
VSORDER=r'''()=>{const out=[];for(const id in SCN)for(const p of Object.values(SCN[id].patients)){
  const o=p.orders.filter(o=>o.status!=='dc'&&/vital signs|signes vitaux/i.test(o.text||'')).map(o=>o.text); if(!o.length)continue;
  const want=new Set(o.flatMap(t=>[...[...t.matchAll(/q\s?(\d+)\s?(h|min)/g)].map(m=>+m[1]*(m[2]==='h'?60:1)),.../every shift|q shift|chaque quart|par quart/i.test(t)?['shift',480]:[],.../QID/.test(t)?[240]:[],.../only as needed|seulement au besoin/i.test(t)?['prn']:[]]));
  if(want.size&&!want.has(p.vsFreq||240))out.push(`${id} ${p.id}: the worklist asks for vital signs at ${p.vsFreq||240}, the order says “${o[0].slice(0,90)}”`)}return out}'''
DIETS=r'''()=>{const out=[];for(const id in SCN){const s=SCN[id];for(const p of Object.values(s.patients)){
  for(const k of ['diet','activity'])if(!p[k]&&!p.orders.some(o=>o.type===k&&o.status!=='dc'))out.push(`${id} ${p.id}: nothing to show for ${k} on the summary`);
  for(const r of (s.replies||{})[p.id]||[]){let os=[];try{os=typeof r.orders==='function'?r.orders(600):r.orders||[]}catch(e){}
    const dc=new Set(os.flatMap(o=>o.dc||[]));if(os.some(o=>o.type==='diet'))for(const o of p.orders.filter(o=>o.type==='diet'&&o.status!=='dc'&&!dc.has(o.id)))out.push(`${id} ${p.id}: the new diet order in ${r.key} leaves “${o.text.slice(0,60)}” active`)}}}return out}'''
NOTES=r'''()=>{const out=[];for(const id in SCN)for(const p of Object.values(SCN[id].patients))for(const n of p.notes||[]){const shown=noteBody(n);for(const v of Object.values(n.body||{}))if(v&&!shown.includes(esc(v)))out.push(`${id} ${p.id}: the ${n.type} note of ${hm(n.t)} is not shown in full`)}return out}'''
FILL=r'''()=>{const out=[];for(const id in SCN){const s=SCN[id];ACT.openUnit({dataset:{u:s.units.find(k=>UNITS[k])}});ui.name='T';ACT.startScenario({dataset:{id}});S.clock.running=false;
  for(const q of S.assigned){openChart(q,'flow');ui.modal=null;const p=P(q),n=p.vitals.length;if(!$('#vTemp'))continue;if($('#vO2').value||$('#vAvpu').value)out.push(`${id} ${q}: the vital signs form opens with a value already chosen`);
    ACT.pullMonitor();ACT.saveVitals();if(p.vitals.length!==n+1)out.push(`${id} ${q}: vital signs filled from the monitor cannot be filed`);closeModal()}S=null;localStorage.clear()}return out}'''
STOCK=r'''()=>{const out=[];const num=s=>parseFloat(String(s).replace(/[\s,\u00a0](?=\d{3})/g,''));const seen=new Set();
for(const id in SCN)for(const p of Object.values(SCN[id].patients))for(const o of p.orders||[]){const m=o.med;if(!m||!m.stock)continue;
 const d=String(m.dose).match(/^([\d.,\u00a0]+)(?:\s*[–-]\s*([\d.,\u00a0]+))?\s*(mg|mcg|g)\b/),s=String(m.stock).match(/([\d.,\u00a0]+)\s*(mg|mcg|g)\b(?!\/)[^,]*?(tablet|capsule|suppositor|caplet)/i);
 if(!d||!s)continue;const u={g:1e6,mg:1e3,mcg:1};const st=num(s[1])*u[s[2]];
 for(const x of [d[1],d[2]].filter(Boolean)){const q=num(x)*u[d[3]]/st;const solid=/capsule|enteric|extended|suppositor|do not (crush|split)|EC\b|SR\b|XL\b|ER\b/i.test(m.stock+m.name);const ok=Number.isInteger(+q.toFixed(4))||(!solid&&Number.isInteger(+(q*2).toFixed(4)));const k=id+m.name+x;if(!ok&&!seen.has(k)){seen.add(k);out.push(`${id}/${p.id}: ${m.name} ${m.dose} from ${m.stock} = ${q.toFixed(2)}, which no tablet or half makes`)}}}
return out}'''
SPELL=r'''()=>{const m={};for(const id in SCN)for(const p of Object.values(SCN[id].patients))for(const o of p.orders||[])if(o.med){const k=o.med.name.toLowerCase();(m[k]=m[k]||{})[o.med.name]=((m[k]||{})[o.med.name]||'')+' '+id}
 return Object.values(m).filter(v=>Object.keys(v).length>1).map(v=>'one drug, two spellings: '+JSON.stringify(v))}'''
FLAGS=r'''()=>{const out=[];for(const id in SCN)for(const p of Object.values(SCN[id].patients))for(const r of p.results||[]){const ref=String(r.ref||'').replace(/,/g,''),v=parseFloat(String(r.value).replace(/[,\s\u00a0](?=\d{3})/g,'').replace(',','.')),m=ref.replace(/(\d),(\d)/g,'$1.$2').match(/^([\d.]+)\s*–\s*([\d.]+)(?!.*target)/);
  if(isNaN(v)||!m)continue;const e=v<+m[1]?'L':v>+m[2]?'H':'';if((r.flag||'')!==e&&!(e&&r.flag==='C'))out.push(`${id} ${p.id}: ${r.test} ${r.value} (${r.ref}) is flagged "${r.flag||''}", not "${e}"`)}return out}'''
COPIED=r'''()=>{const out=[];for(const id in SCN){const s=SCN[id];ACT.openUnit({dataset:{u:s.units.find(k=>UNITS[k])}});ui.name='T';ACT.startScenario({dataset:{id}});for(const p of Object.values(S.pts)){const w=p.orders.filter(o=>o.type==='written').map(o=>o.t),m=p.orders.filter(o=>o.type==='med').map(o=>o.t);
  if(w.length&&m.length&&Math.max(...m)<Math.min(...w))out.push(`${id} ${p.id}: the MAR was transcribed ${hm(Math.max(...m))}, before the order sheet was written ${hm(Math.min(...w))}`)}S=null;localStorage.clear()}return out}'''
FREE='''(plain)=>{const out=[];for(const id in SCN){const s=SCN[id],u=(s.units||[]).find(k=>UNITS[k]);if(!u)continue;
  localStorage.clear();S=null;clearDrafts();ui.view='start';ACT.openUnit({dataset:{u}});ui.name='Test Student';ACT.startScenario({dataset:{id}});
  const rows=()=>s.debrief.filter(d=>S.pts[d.pid]).map(d=>{let v;try{v=d.fn(S.pts[d.pid],S)}catch(e){out.push(id+': '+d.label+' fails: '+e.message)}return v===true});
  const a=rows(),t=now();
  for(const pid of S.assigned){const p=S.pts[pid],sb={S:plain,B:sbarBg(p),A:plain,R:plain},said=sbarSaid(p,sb);
    for(const r of REPLIES[pid]||[]) if(r.when(S,p,t,said,'')) out.push(`${id} ${pid}: reply ${r.key} comes without a reason`);
    p.messages.push({id:'z',t,from:'student',to:'',by:S.student,sbar:sb,said});p.education.push({t,topic:plain,learner:'',method:'',response:''});
    p.notes.push({id:'z',t,written:t,by:S.student,student:true,type:'Narrative',body:{text:plain}})}
  const b=rows();s.debrief.filter(d=>S.pts[d.pid]).forEach((d,i)=>{if(b[i]&&!a[i]&&!/firstSbarAfter/.test(d.fn+''))out.push(`${id} ${d.pid}: “${d.label}” is earned by words that say nothing`)});
}return out}'''
DOSE='''()=>[["5mL",5,1],["5.0 mL",5,1],["5,0 mL",5,1],["0.5 mL",5,0],[".5 mL",.5,1],["15 mL",5,0],["1/2 tab",1,0],["1 tab (40 mg)",1,1],["8u",8,1],["5,000 units",5000,1],["",5,0]].filter(([a,n,w])=>amtIs(a,n)!==!!w).map(x=>'“'+x[0]+'” is not read as it should be')'''
REST='''()=>{const out=[];for(const id in SCN){const s=SCN[id],u=(s.units||[]).find(k=>UNITS[k]);if(!u)continue;
  localStorage.clear();S=null;clearDrafts();ui.view='start';ACT.openUnit({dataset:{u}});ui.name='Test Student';ACT.startScenario({dataset:{id}});
  const codes=new Set(Object.values(medRoom()).map(m=>m.code));
  for(const pid of S.assigned){const p=S.pts[pid],have=new Set(p.orders.map(o=>o.id)),all=(REPLIES[pid]||[]).flatMap(r=>r.orders(now()+3).map(o=>[r.key,o])),later=new Set(all.map(x=>x[1].id));
    for(const [k,o] of all){if(have.has(o.id))out.push(`${id}: order ${o.id} in reply ${k} uses an id that is taken`);if(o.med&&!codes.has(o.med.code))out.push(`${id}: ${o.med.name} in reply ${k} has no label`);
      for(const x of [o.replaces,...(o.dc||[])].filter(Boolean))if(!have.has(x)&&!later.has(x))out.push(`${id}: order ${o.id} changes ${x}, which does not exist`)}
    for(const k of p.nursingActions||[])if(!NURSING_ACTIONS[k])out.push(`${id} ${pid}: intervention ${k} does not exist`)}
  for(const d of s.debrief){const f=d.fn+'',m=[...f.matchAll(/(!?)did\\(p, '(\\w+)'/g)];if(!m.length||f.includes('||'))continue;
    for(const [,no,k] of m)if(!(s.patients[d.pid].nursingActions||[]).includes(k)&&!COMMON_ACTIONS.includes(k))out.push(`${id} ${d.pid}: “${d.label}” asks for ${k}, which is not on that patient’s list`)}
  S.clock.running=false;const end=Math.max(...s.events.map(e=>e.at),s.unit.shiftStart)+45;for(let t=s.unit.shiftStart;t<=end;t++){S.clock.base=t;tick()}
  debriefAll().filter(r=>r.r).forEach(r=>out.push(`${id} ${r.pid}: “${r.label}” is earned by charting nothing`));
}return out}'''
with sync_playwright() as p:
    b=launch(p)
    for F in FILES:
        pg=b.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e))); pg.goto(B+F); pg.wait_for_selector('#app *')
        out=pg.evaluate(DATES)+pg.evaluate(ARRIVE)+pg.evaluate(VSORDER)+pg.evaluate(DIETS)+pg.evaluate(NOTES)+pg.evaluate(FILL)+pg.evaluate(COPIED)+pg.evaluate(FLAGS)+pg.evaluate(STOCK)+pg.evaluate(SPELL)+pg.evaluate(DOSE)+pg.evaluate(FREE,PLAIN['fr' if 'fr' in F else 'en'])+pg.evaluate(REST)+er; bad+=len(out)
        print('%s: %s'%(F,'0 faults' if not out else '%d faults\n  '%len(out)+'\n  '.join(out))); pg.close()
    b.close()
sys.exit(1 if bad else 0)

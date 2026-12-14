'use strict';
const $ = id => document.getElementById(id);
let data, base = 15, scale = 1, current, frame;
const fmt = x => Number(x).toPrecision(5).replace(/\.?0+$/, m => m.includes('.') ? '' : m);
const noteKey = () => `fusion-preflight-note:${current.id}`;
function point(row, w) {
  const q = w / row.va + (1-w) / row.vb;
  const b = w*row.ma/row.va + (1-w)*row.mb/row.vb;
  const c = w*row.ma**2/row.va + (1-w)*row.mb**2/row.vb;
  const v = w*row.va+(1-w)*row.vb;
  return {integral:.5*(w*Math.log(row.va)+(1-w)*Math.log(row.vb)+Math.log(q)+c-b*b/q),printed:.5*(Math.log(v)-w*Math.log(row.va)-(1-w)*Math.log(row.vb))+.5*w*(1-w)*(row.ma-row.mb)**2*v};
}
function stop(){if(frame)cancelAnimationFrame(frame);frame=null;$('animate').textContent='Trace the weight';}
function draw(){
  stop();current=data.cases.find(r=>r.base===base&&r.scale===scale);
  $('case-id').textContent=current.id;
  $('inputs').textContent=`A: mean ${fmt(current.ma)}, variance ${fmt(current.va)}. B: mean ${fmt(current.mb)}, variance ${fmt(current.vb)}.`;
  $('weights').replaceChildren();
  [['Integral maximum',current.integral_weight],['Printed minimum',current.printed_min_weight],['Printed maximum (sensitivity)',current.printed_max_weight]].forEach(([label,w])=>{const tr=document.createElement('tr');for(const val of [label,w.toFixed(3)]){const td=document.createElement('td');td.textContent=current.identical && typeof val==='string' && /^0\./.test(val)?'Any weight (identical)':val;tr.append(td);}$('weights').append(tr);});
  const lost=current.information-current.printed_min_information;
  $('loss').textContent=current.identical?'Identical distributions: all weights carry zero distinguishing information.':`${lost.toFixed(4)} nats lost at the printed minimum.`;
  const path=key=>{if(current.identical)return 'M40,230 L560,230';const max=Math.max(...current.grid.map(r=>r[key]),1e-12);return current.grid.map((r,i)=>`${i?'L':'M'}${40+r.w*520},${230-190*r[key]/max}`).join(' ');};
  $('chart').innerHTML=`<svg viewBox="0 0 600 270" role="img" aria-label="Two objective curves with separate vertical scales; horizontal axis weight zero to one"><path d="M40 30V230H560" fill="none" stroke="#786778"/><path d="${path('integral')}" fill="none" stroke="#176247" stroke-width="3"/><path d="${path('printed')}" fill="none" stroke="#a14112" stroke-width="3" stroke-dasharray="8 5"/><line id="guide" x1="300" x2="300" y1="25" y2="230" stroke="#35263a" stroke-dasharray="3 4"/><text x="40" y="255">0</text><text x="550" y="255">1</text><text x="260" y="255">weight w</text></svg>`;
  try{$('note').value=localStorage.getItem(noteKey())||'';$('note-status').textContent='';}catch{$('note-status').textContent='Local note storage is unavailable.';}
  document.querySelectorAll('[data-scale]').forEach(b=>b.setAttribute('aria-pressed',String(Number(b.dataset.scale)===scale)));
  cursor();
}
function cursor(){if(!current)return;const w=Number($('weight').value)/100, p=point(current,w);$('w-value').textContent=w.toFixed(2);$('cursor').textContent=`At w=${w.toFixed(2)}: integral ${p.integral.toFixed(5)} nats; printed expression ${p.printed.toFixed(5)}.`;const g=$('guide');if(g){g.setAttribute('x1',40+520*w);g.setAttribute('x2',40+520*w);}}
function repeat(){if(!data)return;const r=data.repeated_information.find(x=>x.prior_ratio===Number($('ratio').value));$('repeat-result').textContent=`Entropy factor β=${r.beta.toFixed(4)}. Tempered variance ${r.tempered_variance.toFixed(4)}; normalized control variance 1.0000. ${r.tempered_variance<1?'The repeated identical input narrows the distribution.':'The repeated identical input widens the distribution.'}`;const max=Math.max(1,r.tempered_variance);$('repeat-figure').innerHTML=`<svg viewBox="0 0 520 180" role="img" aria-label="Variance comparison. Input and normalized control one; tempered variance ${r.tempered_variance}"><text x="0" y="25">Input / normalized</text><rect x="0" y="38" width="${450/max}" height="24" fill="#176247"/><text x="0" y="100">Entropy-tempered repeat</text><rect x="0" y="115" width="${450*r.tempered_variance/max}" height="24" fill="#a14112"/></svg>`;}
async function load(){
  $('status').textContent='Loading saved evidence…';$('retry').hidden=true;for(const id of ['weight','animate','ratio','save'])$(id).disabled=true;
  try{const response=await fetch('results.json',{cache:'no-store'});if(!response.ok)throw Error(`HTTP ${response.status}`);data=await response.json();if(data.cases.length!==108||data.summary.distinct!==99)throw Error('Evidence shape mismatch');
    $('pair').replaceChildren();data.cases.filter(r=>r.scale===1).forEach(r=>{const o=document.createElement('option');o.value=r.base;o.textContent=`G${String(r.base).padStart(2,'0')} · variances ${r.va}/${r.vb}, gap ${r.mb}`;$('pair').append(o);});$('pair').value=base;$('pair').disabled=false;$('units').disabled=false;$('export').disabled=false;draw();repeat();for(const id of ['weight','animate','ratio','save'])$(id).disabled=false;$('status').textContent='108 saved cases · independent integration passed · no author implementation tested';
  }catch(e){$('status').textContent=`Saved evidence unavailable (${e.message}). Retry to load the experiment.`;$('retry').hidden=false;$('pair').disabled=true;$('units').disabled=true;$('export').disabled=true;}
}
$('pair').addEventListener('change',()=>{base=Number($('pair').value);draw();});
document.querySelectorAll('[data-scale]').forEach(b=>b.addEventListener('click',()=>{scale=Number(b.dataset.scale);draw();}));
$('weight').addEventListener('input',()=>{stop();cursor();});
$('animate').addEventListener('click',()=>{if(frame){stop();return;}if(matchMedia('(prefers-reduced-motion: reduce)').matches){$('weight').value=(Number($('weight').value)+25)%101;cursor();return;}$('animate').textContent='Stop trace';const start=performance.now();function step(t){$('weight').value=Math.min(100,Math.floor((t-start)/24));cursor();if(t-start<2400)frame=requestAnimationFrame(step);else stop();}frame=requestAnimationFrame(step);});
document.addEventListener('visibilitychange',()=>{if(document.hidden)stop();});
for(const [id,target] of [['objective-tab','objective'],['repeat-tab','repeat']])$(id).addEventListener('click',()=>{stop();$('objective').hidden=target!=='objective';$('repeat').hidden=target!=='repeat';$('objective-tab').setAttribute('aria-pressed',String(target==='objective'));$('repeat-tab').setAttribute('aria-pressed',String(target==='repeat'));});
$('ratio').addEventListener('change',repeat);
$('save').addEventListener('click',()=>{if(!current)return;try{localStorage.setItem(noteKey(),$('note').value);$('note-status').textContent='Note saved for this case.';}catch{$('note-status').textContent='Could not save. Storage is unavailable; copy the note or export it.';}});
$('export').addEventListener('click',()=>{if(!current)return;const payload={case:current,note:$('note').value,inspected_weight:Number($('weight').value)/100,source:'https://arxiv.org/pdf/2009.06021v1',scope:'Authored scalar source-formula diagnostic; not author implementation or full RESIN reproduction',unit_scales:[.1,1,10],weight_grid_step:.001,summary:data.summary};const url=URL.createObjectURL(new Blob([JSON.stringify(payload,null,2)],{type:'application/json'}));const a=document.createElement('a');a.href=url;a.download=`fusion-preflight-${current.id}.json`;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);});
$('text-size').addEventListener('change',()=>document.documentElement.style.setProperty('--font-scale',$('text-size').value));$('retry').addEventListener('click',load);load();

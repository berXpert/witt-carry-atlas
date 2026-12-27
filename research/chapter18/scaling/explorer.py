"""Render an offline measurement explorer from joint.txt."""
import json
from pathlib import Path

root=Path(__file__).resolve().parent
text=(root/"joint.txt").read_text().splitlines()
rows=[list(map(int,line.split())) for line in text if line.split()[0].isdigit() and len(line.split())>=13]
assert len(rows)==191 and all(len(r) in (13,14) for r in rows)
page="""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Witt Carry Atlas · Reading the arc</title>
<style>
*{box-sizing:border-box}body{margin:auto;max-width:1080px;padding:4vw;font:16px/1.55 system-ui;color:#132f39;background:#fbfaf4}
h1{font:clamp(34px,6vw,68px)/1.08 Georgia;margin:.3em 0}h2{font-size:18px;margin-top:26px}
header{color:#066657;font-weight:700;letter-spacing:.13em;font-size:12px}p{max-width:78ch}
button,select{font:inherit;border:1px solid #94a5a1;border-radius:6px;color:inherit;background:white;padding:.4em .65em}
button{cursor:pointer}button:hover{border-color:#066657;background:#e0f4e9}
nav,#fields{display:flex;flex-wrap:wrap;gap:8px}
label{display:grid;gap:.2em;font-weight:600}
#fields label{background:#e8eee9;padding:.5em;min-width:77px;border-radius:6px}
output{display:block;border-left:5px solid #edb64d;background:#123b42;color:white;padding:16px 20px;font-weight:600;font-variant-numeric:tabular-nums}
section{overflow:auto;max-height:43vh}table{border-collapse:collapse;width:100%;font:14px ui-monospace,monospace}
td,th{text-align:right;padding:9px;white-space:nowrap;border-bottom:1px solid #cedbd8}th{position:sticky;top:0;background:#e8eee9}td.selected{background:#fcf1cc}small{color:#42616a}
</style>
<header>WITT CARRY ATLAS &nbsp; / &nbsp; 18.7</header>
<h1>What does the arc reveal?</h1>
<p>Choose a starting pair and reveal readings. The table retains every compatible profile. A single remaining digit or signed contact means the selected readings determine it for that input.</p>
<label>Starting orders<select id="scale"><option value="3">162, 324</option><option value="1">54, 108</option><option value="0">Both scales · normalized indices</option></select></label>
<h2>Try a measurement</h2>
<nav><button id="old">Original four + trigger</button><button id="five">Five for signed contact</button><button id="eight">Recover the digit</button><button id="reset">Clear readings</button></nav>
<p id="fields"></p>
<small>Digits and coefficients use 2 for −1. The trigger s orients g = s(A+B) and E = sB − A². In the combined view multiply each displayed index by k (1 or 3). Single-scale indices are already adjusted. The order column V is min(3 ord(E)/k, 412). A value of 412 means no term through 137k.</small>
<p id="next"></p><h2>Compatible outcomes</h2>
<output id="report" aria-live="polite"></output>
<section><table><thead id="head"></thead><tbody id="body"></tbody></table></section>
<p>Last is the last digit before the directed continuation. Append 0211022 for trigger 1 or 0122011 for trigger 2, then 0011 or 0022. The output c is the first matching residual coefficient divided by the final leading sign of B. Counts describe distinct measurement profiles, not word frequencies.</p>
<script>
const data=TABLE_DATA;
const byId=id=>document.getElementById(id);
const names=k=>['s',...[54,72,78,80].map(i=>'g'+i*k),...[126,132,134].map(i=>'E'+i*k),'V'];
const distinct=a=>[...new Set(a)].sort((a,b)=>a-b);
function match(k,chosen){return data.filter(r=>(!k||r.slice(12).includes(k))&&chosen.every((v,i)=>v===''||+v===r[i]))}
const memo=new Map();
function best(rows){
 const key=rows.map(r=>data.indexOf(r)).join(',');
 if(memo.has(key))return memo.get(key);
 if(rows.length===0||rows.every(r=>r[9]===rows[0][9]&&r[10]===rows[0][10]&&r[11]===rows[0][11]))return [0,-1];
 let answer=[10,-1];
 for(let i=0;i<9;i++){
  const groups=new Map();
  for(const r of rows){if(!groups.has(r[i]))groups.set(r[i],[]);groups.get(r[i]).push(r)}
  if(groups.size<2)continue;
  const depth=1+Math.max(...[...groups.values()].map(g=>best(g)[0]));
  if(depth<answer[0])answer=[depth,i];
 }
 memo.set(key,answer);
 return answer
}
function render(){
 const k=+byId('scale').value, chosen=[...byId('fields').querySelectorAll('select')].map(e=>e.value);
 const rows=match(k,chosen),last=distinct(rows.map(r=>r[9])),pairs=new Set(rows.map(r=>[r[10]*(k||1),r[11]].join(',')));
 const [depth,index]=best(rows);
 byId('next').textContent=depth?'For both answers, read '+names(k||1)[index]+' next. At most '+depth+' more queries including this one, counting V as one.':'';
 byId('report').textContent=rows.length?rows.length+' profiles · last digit '+last.join(' or ')+' · '+(pairs.size===1?'('+(k?'J':'J/k')+', c) = ('+[...pairs][0]+')':pairs.size+' signed contacts'):'No compatible profile. Clear a reading to try again.';
 byId('head').innerHTML='<tr>'+[...names(k||1),'Last',k?'J':'J/k','c','k'].map(s=>'<th>'+s+'</th>').join('')+'</tr>';
 byId('body').innerHTML=rows.map(r=>'<tr>'+[...r.slice(0,10),r[10]*(k||1),r[11],k||r.slice(12).join('/')].map((v,i)=>'<td class="'+(chosen[i]?'selected':'')+'">'+v+'</td>').join('')+'</tr>').join('');
}
function init(){
 const k=+byId('scale').value;
 byId('fields').innerHTML=names(k||1).map((n,i)=>'<label>'+n+'<select><option value="">All</option>'+distinct(match(k,[]).map(r=>r[i])).map(x=>'<option>'+x+'</option>').join('')+'</select></label>').join('');
 render()
}
function preset(indices){
 const k=+byId('scale').value, rows=match(k,[]);
 const r=rows.find(x=>x[0]===1&&x[1]===2&&x[2]===0&&x[3]===1&&x[5]===1&&x[10]===242)||rows.find(x=>x[10]===240);
 byId('fields').querySelectorAll('select').forEach((e,i)=>e.value=indices.includes(i)?r[i]:'');
 render()
}
byId('fields').onchange=render;byId('scale').onchange=init;
byId('old').onclick=()=>preset([0,1,2,3,5]);byId('five').onclick=()=>preset([1,2,4,5,6]);
byId('eight').onclick=()=>preset([0,1,2,3,4,5,6,8]);byId('reset').onclick=init;
init()
</script></html>
"""
(root/"explorer.html").write_text(page.replace("TABLE_DATA",json.dumps(rows,separators=(",",":"))))

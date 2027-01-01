// node frobenius-layers.mjs  (Node 18+; no dependencies)
import assert from 'node:assert/strict';
const trim=a=>{while(a.length&&a[a.length-1]===0)a.pop();return a};
const mod=(a,m)=>(a%m+m)%m;
function mul(a,b,m,cap){
 const out=new Array(Math.max(0,Math.min(cap+1,a.length+b.length-1))).fill(0);
 for(let i=0;i<a.length;i++) if(a[i])
  for(let j=0;j<b.length&&i+j<out.length;j++) if(b[j])
   out[i+j]=(out[i+j]+a[i]*b[j])%m;
 return trim(out)
}
function power(a,e,m,cap){
 let b=[1];while(e){if(e&1)b=mul(a,b,m,cap);e=Math.floor(e/2);
 if(e)a=mul(a,a,m,cap);}return b
}
function carry(v) {
 const digits=Array.from({length:4},(_,k)=>Math.floor(v/3**k)%3);
 const input=[1,...digits,0], y=[[1,1]];
 for(let n=1;n<=5;n++){
  const q=3**n,M=q*3,c=new Array(q+1).fill(0);c[q]=1;
  for(let k=0;k<=n;k++)
   c[0]=(c[0]+3**k*(input[k]===0?0:power([input[k]],3**(n-k),M,0)[0]))%M;
  for(let k=0;k<n;k++){
   const z=power(y[k],3**(n-k),M,q);
   for(let j=0;j<z.length;j++)c[j]=mod(c[j]-3**k*z[j],M)
  }
  assert(c.every(x=>x%q===0),'integral ghost division');
  y.push(trim(c.map(x=>x/q)))
 }
 const a=y[5];let shift=[0];
 for(let j=a.length-1;j>=0;j--){
  shift=mul(shift,[1,1],3,243);if(!shift.length)shift=[0];
  shift[0]=(shift[0]+a[j])%3;
 }
 assert.equal(shift.length,243);assert.equal(shift[242],2);
 assert(!shift.some((x,j)=>j%2&&x),'reflection');
 return {i:v,word:digits.join(''),A:a.join(''),G:shift.filter((x,j)=>!(j%2)).join(''),p:shift}
}
function rem(a,b){
 a=a.slice();const n=b.length-1,inv=b[n];
 for(let i=a.length-1;i>=n;i--){
 const d=a[i]*inv%3;if(d)for(let j=0;j<=n;j++)a[i-n+j]=(a[i-n+j]+6-d*b[j])%3;
 }return trim(a)
}
function div(a,b){
 a=a.slice();const n=b.length-1,inv=b[n],out=new Array(Math.max(0,a.length-n)).fill(0);
 for(let i=a.length-1;i>=n;i--){
 const d=a[i]*inv%3;out[i-n]=d;if(d)for(let j=0;j<=n;j++)a[i-n+j]=(a[i-n+j]+6-d*b[j])%3;
 }assert.equal(trim(a).length,0);return trim(out)
}
function gcd(a,b){
 while(b.length){const t=rem(a,b);a=b;b=t;}if(!a.length)return [];
 const u=a[a.length-1];return a.map(x=>x*u%3)
}
function cub(a){
 const out=new Array(Math.max(0,3*a.length-2)).fill(0);
 for(let i=0;i<a.length;i++)out[3*i]=a[i];return out
}
function spectra(p){
 let f=[0,1],ns=[],ms=[],hist=[];
 for(let m=1;m<=19;m++){
  f=rem(cub(f),p);let h=f.slice();
  while(h.length<2)h.push(0);h[1]=(h[1]+2)%3;trim(h);
  let d=gcd(p,h),q=p,a=[];
  while(d.length>1){a.push(d.length-1);q=div(q,d);d=gcd(q,d);}
  assert(a.every((v,k)=>k===0||v<=a[k-1]));
  hist.push(a);ms.push(a.reduce((x,y)=>x+y,0));ns.push(a[0]||0)
 }
 return {ns,ms,hist}
}
const records=Array.from({length:81},(_,i)=>{const {p,...r}=carry(i);return {...r,...spectra(p)}});
assert.equal(new Set(records.map(r=>r.G)).size,81);
const classes=[];
for(let j=1;j<=19;j++)classes.push([j,...['ns','ms','hist'].map(k=>new Set(records.map(r=>JSON.stringify(r[k].slice(0,j)))).size)]);
assert.deepEqual(classes, [[1,2,19,31],[2,4,31,41],[3,8,40,50],[4,17,53,62],[5,21,56,64],[6,31,65,70],[7,34,68,73],[8,39,72,74],[9,42,73,75],[10,49,76,78],[11,52,76,78],[12,55,77,78],[13,57,78,79],[14,60,78,79],[15,61,78,79],[16,63,78,79],[17,64,78,79],[18,66,79,80],[19,67,80,81]]);
const groups=(k,m)=>{const g=new Map;for(const r of records){const key=JSON.stringify(r[k].slice(0,m));if(!g.has(key))g.set(key,[]);g.get(key).push(r.i)}return [...g.values()].filter(a=>a.length>1)};
assert.deepEqual(groups('hist',12),[[10,21],[12,24],[44,49]]);
assert.deepEqual(groups('hist',18),[[10,21]]);
assert.deepEqual(groups('ms',19),[[38,44]]);
console.log(JSON.stringify({classes,records},null,2));

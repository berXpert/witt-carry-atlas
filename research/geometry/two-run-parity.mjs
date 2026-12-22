// Reproduce first local orders using centered integer p-typical ghosts.
const K=730, mod=(a,m)=>(a%m+m)%m;
function first(word,center){
  const y=[Array.from({length:K+1},(_,i)=>i===0?BigInt(1+center):i===1?1n:0n)];
  const t=y[0].slice(); t[0]=BigInt(center);
  for(let j=1;j<=word.length+1;j++){
    const q=3n**BigInt(j), m=3n*q;
    const width=BigInt(2*m.toString(2).length+Math.ceil(Math.log2(K+1))+1);
    const mask=(1n<<width)-1n;
    const pack=v=>v.reduceRight((a,b)=>(a<<width)+mod(b,m),0n);
    function mul(a,b){
      let z=pack(a)*pack(b); const v=[];
      for(let l=0;l<=K;l++){v.push((z&mask)%m);z>>=width;}
      return v;
    }
    function pow(v,n){
      let out=[1n], b=v;
      while(n>0n){if(n&1n)out=mul(out,b);n>>=1n;if(n)b=mul(b,b);}
      return out;
    }
    const rem=pow(t,q); rem[0]+=1n;
    for(let i=1;i<=j && i<=word.length;i++)rem[0]+=(word[i-1]==='2'?-1n:1n)*3n**BigInt(i);
    for(let i=0;i<j;i++){
      const p=pow(y[i],3n**BigInt(j-i)), factor=3n**BigInt(i);
      for(let l=0;l<=K;l++)rem[l]-=factor*p[l];
    }
    y.push(rem.map(x=>{x=mod(x,m);if(x%q)throw Error("nonexact ghost division");return x/q;}));
  }
  const v=y.at(-1),d=v.findIndex(x=>x!==0n);
  if(d<0)return null;
  return [d,v[d]===1n?1:-1];
}
const rows=[];
for(let n=0;n<=10;n++)for(let a=0;a<=n;a++){
  const b=n-a, w="1".repeat(a)+"2"+"1".repeat(b)+"2";
  rows.push({a,b,w,at0:first(w,0),at1:first(w,1)});
}
const equal=rows.filter(r=>r.at0&&r.at1&&r.at0[0]===r.at1[0]);
const one=rows.filter(r=>Boolean(r.at0)!==Boolean(r.at1));
const unresolved=rows.filter(r=>!r.at0&&!r.at1);
const pairs=rs=>rs.map(r=>r.a+","+r.b).join(";");
if(rows.length!==66 || equal.length!==11 ||
  pairs(equal)!=="0,2;2,0;0,4;2,4;4,2;6,0;0,8;2,6;4,4;6,2;8,0" ||
  pairs(one)!=="3,6;4,5;9,0" ||
  unresolved.length!==11 || unresolved.some(r=>r.a+r.b!==10)){
  throw Error("census mismatch");
}
// null means strictly above the inclusive cutoff, not a zero polynomial.
console.log(JSON.stringify({equal,one,unresolved,rows},null,2));

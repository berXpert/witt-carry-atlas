// Independent replay of centered ternary ghost calculations.
// Node: node two-run-parity-extended.mjs; --targeted adds the larger three cases.
const mod=(x,m)=>(x%m+m)%m;
function first(word,c,K){
 const mon=(z)=>{const u=Array(K+1).fill(0n);u[0]=BigInt(z);u[1]=1n;return u;};
 let t=mon(c), ghosts=[mon(1+c)], raw=1n,q=1n;
 function cube(v,m){
   const digits=Math.ceil((3*m.toString(2).length+2*Math.ceil(Math.log2(K+1))+1)/4);
   const p=BigInt("0x"+v.map(x=>x.toString(16).padStart(digits,"0")).reverse().join(""));
   const h=(p*p*p).toString(16);
   const r=Array(K+1).fill(0n);
   for(let k=0,end=h.length;k<=K&&end>0;k++,end-=digits){
     r[k]=BigInt("0x"+h.slice(Math.max(0,end-digits),end))%m;
   }
   return r;
 }
 for(let j=1;j<=word.length+1;j++){
   q*=3n;const m=3n*q;
   if(j<=word.length)raw+=q*(word[j-1]==="2"?-1n:1n);
   t=cube(t,m);const rem=t.slice();rem[0]+=raw;
   let p=1n;
   for(let i=0;i<j;i++,p*=3n){
     const g=ghosts[i]=cube(ghosts[i],m/p);
     for(let k=0;k<=K;k++)rem[k]-=p*g[k];
   }
   ghosts.push(rem.map(v=>{v=mod(v,m);if(v%q!==0n)throw Error("nonexact ghost quotient");return v/q;}));
 }
 const r=ghosts.at(-1), d=r.findIndex(Boolean);
 return d<0?null:[d,r[d]===1n?1:-1];
}
function run(a,b,K){const w="1".repeat(a)+"2"+"1".repeat(b)+"2";return [first(w,0,K),first(w,1,K)];}
function replay(targeted){
 const rows=[];
 for(let n=0;n<=10;n++)for(let a=0;a<=n;a++)rows.push([a,n-a,...run(a,n-a,1700)]);
 const equal=rows.filter(([, ,x,y])=>x&&y&&x[0]===y[0]);
 if(rows.some(([, ,x,y])=>!x||!y)||equal.map(r=>r.slice(0,2).join(",")).join(";")!=="0,2;2,0;0,4;2,4;4,2;6,0;0,8;2,6;4,4;6,2;8,0;0,10")throw Error("extended triangular census mismatch");
 const targetedRows=targeted?[[5,3,432],[5,9,11664],[11,3,11664]].map(([a,b,K])=>[a,b,...run(a,b,K)]):[];
 if(targeted&&JSON.stringify(targetedRows)!=="[[5,3,[411,-1],[432,1]],[5,9,[10953,-1],[11664,1]],[11,3,[10953,-1],[11664,1]]]")throw Error("targeted cases mismatch");
 return {pairs:rows.length,equal,targetedRows};
}
console.log(JSON.stringify(replay(process.argv.includes("--targeted")),null,2));

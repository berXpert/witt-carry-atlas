const fs=require('fs'),s=fs.readFileSync(process.argv[2],'utf8').split('<script>')[1].split('</script>')[0];
const elements={};
function node(){return {style:{},children:[],dataset:{},replaceChildren(){this.children=[]},append(t){this.children.push(t)}}}
const document={getElementById(id){return elements[id]??=node()},createElement:node};
document.getElementById('methods').children=[5,7,35].map(base=>({dataset:{base}}));
document.getElementById('a').value=5;document.getElementById('b').value=7;
eval(s+`
if($('decimal').textContent!='= 2,870'||$('prod').textContent!='5 × 7 ≡ 35')throw Error();
for(let v of [5,7,35]){choose(v);console.log(v,cycle.length);for(let i=0;i<cycle.length;i++)power(i)}
for(let i=1;i<=12;i++){n=i;zoom(0)}
$('reset').onclick();$('square').onclick();console.log($('prod').textContent);
for(let a=0;a<81;a++)for(let b=0;b<81;b++){
 if(book.get(plus(R[a],R[b]).join(''))!==(a+b)%81||book.get(compose(R[a],R[b]).join(''))!==a*b%81)throw Error()
}
console.log('all pairs passed')
`)

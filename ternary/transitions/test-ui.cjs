const fs=require('fs'), assert=require('assert');
const ui={};const document={getElementById(id){return ui[id]??(ui[id]={value:({seed:'1101',pair:'11'})[id]||'0',add(){}})},querySelectorAll(){return Object.values(ui)}};
function Option(){}
const source=fs.readFileSync('zero-gap-explorer.html','utf8').split('<script>')[1].split('</script>')[0]
eval(source+';global.redraw=draw');
let count=0;
for(const [s,x,y] of [['1101',10,18],['11011',18,30],['1212011',54,84]])
for(let i=0;i<=10;i++)for(let g=0;g<=6;g++)for(let p of ['11','22','12','21']){
 ui.seed.value=s;ui.extra.value=i;ui.gap.value=g;ui.pair.value=p;redraw();
 const last=ui.trace.innerHTML.split('<tr>').pop().replace(/<[^>]*>/g,' ').trim().split(/\s+/);
 const m=3**Math.floor(i/2),d=m*(i%2?y:x),e=m*(i%2?3*x:y);
 const u=g===0?3*d:p[0]!=p[1]?4*d:g==1?3*e:5*d;
 assert.equal(+last.at(-3),u);assert.equal(+last.at(-2),g===0?3*e:6*d);
 assert.equal(last.slice(0,-3).join(''),s+'1'.repeat(i)+'0'.repeat(g)+p);
 count++;
}console.log(count,'results verified')

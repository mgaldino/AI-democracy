import {readFileSync as read,writeFileSync as write} from "node:fs"
import assert from "node:assert/strict"
import {runInNewContext} from "node:vm"
const template=read("model/ia_efeitos_painel.html","utf8")
const json=read("output/ia_efeitos_dados.json","utf8")
const html=template.replace('DATAJSON',json)
const {maps,fine}=JSON.parse(json)
assert.equal(maps.length,229959)
assert.equal(fine.length,2301)
for(const r of [...maps,...fine]){
  assert.equal(r.length,13)
  if(r[11]>1||r[12]>1) assert.equal(r[10],null)
  else {
    assert(r.slice(0,10).every(Number.isFinite))
    if(Math.abs(r[4]-r[5]-20)>1e-5)assert.equal(r[10],Number(r[4]-r[5]>20))
  }
}
const tags={}, buttons=Array.from({length:5},()=>({}))
const ctx=new Proxy({createImageData:(w,h)=>({data:new Uint8ClampedArray(4*w*h)})},{get:(obj,k)=>obj[k]||(()=>{})})
const el=id=>tags[id]??={style:{},textContent:id==='data'?json:'',getContext:()=>ctx,clientWidth:600,clientHeight:320,selectedIndex:id==='elect'?1:0}
const document={getElementById:el,createElement:el,querySelectorAll:()=>buttons}
runInNewContext(html.split('<script>')[1].split('</script>')[0],{document,window:{}})
assert(el('results').innerHTML.includes('-22,17 p.p.'))
assert(el('decision').textContent.includes('prefere abrir'))
for(let i=0;i<5;i++) {
  buttons[i].onclick()
  assert(el(i===4?'decision':'results')[i===4?'textContent':'innerHTML'].includes(
    ['0,00 p.p.','-22,17 p.p.','-38,30 p.p.','+43,94 p.p.','Sem seleção'][i]))
}
for(let e=0;e<3;e++){
  el('elect').selectedIndex=e
  for(let j=0;j<7;j++){el('metric').selectedIndex=j;el('metric').onchange()}
}
write('output/ia_efeitos.html',html)
console.log("Dados e controles conferidos")

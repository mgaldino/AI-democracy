const fs=require('node:fs'), assert=require('node:assert/strict')
process.chdir(__dirname)
const seq=require('./build/tempos.json'), script=require('./roteiro.json')
assert.deepEqual(seq.map(s=>s.cues.map(c=>c.txt)),script)
const subtitles=[]
const split=[
 ['um modelo','americano',null,'a abertura','países,',null,'da China'],
 ['brasileira','fornecedor','melhor,','acesso,'],
 ['modelo,','seguradora','americano,','dinheiro.','convencer'],
 ['países','perfil','valoriza','rival','modo,',null],
 ['fornecedor','Washington','expira,','vendas.','fornecedor,'],
 ['escolhem','seguro.','chinesa','clientes.','perder','compensar.','seguro,'],
 ['Washington,','em B','mesma,','exigência,',null,'demais'],
 ['países,','fechados,','antes,','em B,','em A.','muda','país,'],
 [null,'pressupõe','mantida,','fechados','Washington,','abertura,'],
 ['abertura','explicação,','empresas','contratar,',null,'sozinho,']
]
for(const [i,scene] of seq.entries()){
 for(const [j,c] of scene.cues.entries()){
  const at=c.start
  if(i===8&&j===0){
    const k=c.txt.indexOf('?')+1
    subtitles.push({start:at,txt:c.txt.slice(0,k)},{start:at+require('./build/pequim.json'),txt:c.txt.slice(k+1)})
  }else{
    const key=split[i][j]
    const txt=key?c.txt.replace(key+' ',key+'\n'):c.txt
    if(key)assert(txt.includes('\n'),c.txt)
    subtitles.push({start:at,txt})
  }
 }
}
subtitles[0].start=0
const stamp=t=>new Date(Math.round(t*1000)).toISOString().slice(11,23).replace('.',',')
subtitles.forEach((c,i)=>{
 c.end=subtitles[i+1]?.start??seq.at(-1).end
 assert(c.end-c.start>1)
})
assert.equal(subtitles.map(c=>c.txt.replaceAll('\n',' ')).join(' '),script.flat().join(' '))
fs.mkdirSync('../../output/video',{recursive:true})
fs.writeFileSync('build/legendas.json',JSON.stringify(subtitles,null,2))
fs.writeFileSync('../../output/video/ia_difusao_dora.srt',subtitles.map((x,i)=>[i+1,stamp(x.start)+' --> '+stamp(x.end),x.txt].join('\n')).join('\n\n')+'\n')

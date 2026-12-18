// Node >=20. Narração local em partes, para sincronizar cada frase com o gráfico.
const fs = require('node:fs'), cp=require('node:child_process'), crypto=require('node:crypto')
process.chdir(__dirname)
fs.mkdirSync('build',{recursive:true})
const roteiro=require('./roteiro.json')
const run=(cmd,args)=>cp.execFileSync(cmd,args,{stdio:['ignore','pipe','inherit']})
const voice = 'Luciana', rate = '176'
const wav=[]
let cursor=0
const sr=24000
const append=data=>{wav.push(data);cursor+=data.length/(2*sr)}
const pause=t=>append(Buffer.alloc(2*Math.round(t*sr)))
const sections=[]
const wordwrap=(txt,limit=43)=>{
  if(txt.length<=limit)return txt
  const words=txt.split(' ')
  let best=Infinity, rows=txt
  for(let k=1;k<words.length;k++){
    const a=words.slice(0,k).join(' '), b=words.slice(k).join(' ')
    const score=Math.abs(a.length-b.length) + (/ (a|e|da|os|do|de|o|dos|uma|que|para)$/i.test(a)?10:0) -(/[,.?]$/.test(a)?8:0)
    if(score<best){best=score;rows=a+'\n'+b}
  }
  return rows
}
const stamp=s=>new Date(Math.round(s*1000)).toISOString().slice(11,23).replace('.',',')
const subtitles=[]
for (const [i, phrases] of roteiro.entries()){
  const section = {start:cursor,cues:[]}
  pause(i===0?.48:.58)
  for (const [j,txt] of phrases.entries()){
    const spoken=txt.replace('51,40%', 'cinquenta e um vírgula quatro por cento')
      .replace('49,82%', 'quarenta e nove vírgula oitenta e dois por cento')
      .replace('43,64%', 'quarenta e três vírgula sessenta e quatro por cento')
      .replace('62,8%', 'sessenta e dois vírgula oito por cento')
      .replace('56%','cinquenta e seis por cento').replace('40%','quarenta por cento')
      .replace('6,8 pontos','seis vírgula oito pontos')
      .replace(/\bA(?=,|\.|\?| e | já | $|$)/g,'Á').replace(/\bB\b/g,'Bê')
    const fn='build/'+crypto.createHash('sha256').update([voice,rate,spoken].join('|')).digest('hex').slice(0,16)+'.aiff'
    if(!fs.existsSync(fn)||fs.statSync(fn).size<16000)
      run('say',['-v',voice,'-r',rate,'-o',fn,spoken])
    const raw=run('ffmpeg',['-v','error','-i',fn,'-ac','1','-ar',String(sr),'-f','s16le','-'])
    if(raw.length<sr*2)throw Error('Áudio curto ou em branco em '+fn)
    const start=cursor
    append(raw)
    const end=cursor
    section.cues.push({txt,start,end})
    const words=txt.split(' ')
    let parts=[txt]
    if(txt.length>83){
      let best=Infinity
      for (let k=2;k<words.length-2;k++){
        const cand=[words.slice(0,k).join(' '),words.slice(k).join(' ')]
        const score=Math.abs(cand[0].length-cand[1].length)-(/[,.?]$/.test(cand[0])?24:0)
        if (score<best){parts=cand;best=score}
      }
    }
    const split=start+(end-start)*parts[0].length/txt.length
    parts.forEach((part,index)=>{
      subtitles.push([subtitles.length+1,stamp(index?split:start)+' --> '+stamp(index===parts.length-1?end:split),wordwrap(part)].join('\n'))
    })
    pause(.17)
  }
  pause(i===roteiro.length-1?2:.28)
  section.end=cursor
  sections.push(section)
  console.log(i+1,section.start.toFixed(2),section.end.toFixed(2))
}
if (cursor>300) throw Error('Narração excedeu cinco minutos')
fs.writeFileSync('build/voz.pcm',Buffer.concat(wav))
fs.writeFileSync('build/tempos.json',JSON.stringify(sections,null,2))
fs.mkdirSync('../../output/video',{recursive:true})
fs.writeFileSync('../../output/video/ia_difusao.srt',subtitles.join('\n\n')+'\n')

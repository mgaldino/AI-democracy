const fs=require('node:fs'), assert=require('node:assert/strict'), crypto=require('node:crypto')
const {execFileSync}=require('node:child_process')
process.chdir(__dirname)
const movie='../../output/video/ia_difusao_dora_legendado.mp4'
const srt='../../output/video/ia_difusao_dora.srt'
const seq=require('./build/tempos.json'),caps=require('./build/legendas.json')
const frames=JSON.parse(execFileSync('ffprobe',['-v','error','-show_streams','-show_format','-of','json',movie]))
const [v,a]=frames.streams, n=+v.nb_frames, duration=+v.duration
assert.equal(frames.streams.length,2)
assert.equal(v.codec_name,'h264')
assert.equal(v.width,1920);assert.equal(v.height,1080);assert.equal(v.r_frame_rate,'24/1')
assert.equal(a.codec_name,'aac');assert.equal(a.tags.language,'por')
assert(duration<=300 && Math.abs(n/24-duration)<.001 && Math.abs(duration-a.duration)<.002)
assert.equal(seq.length,10)
assert.equal(caps.length,60)
const srtEntries=fs.readFileSync(srt,'utf8').trim().split('\n\n')
const stamp=t=>new Date(Math.round(t*1000)).toISOString().slice(11,23).replace('.',',')
assert.deepEqual(srtEntries,caps.map((x,i)=>[i+1,stamp(x.start)+' --> '+stamp(x.end),x.txt].join('\n')))
assert.equal(caps.map(c=>c.txt.replaceAll('\n',' ')).join(' '),require('./roteiro.json').flat().join(' '))
const decode=(f,args)=>execFileSync('ffmpeg',['-v','error','-xerror','-nostdin','-i',f,...args,'-'],{maxBuffer:120e6})
const audio=decode(movie,['-map','0:a','-ar','24000','-f','s16le'])
const pcm=fs.readFileSync('build/voz.pcm')
assert(Math.abs(pcm.length-audio.length)<1024)
assert.equal(pcm.length,2000*n)
const sample='../../output/video/ia_difusao_voz_feminina.wav'
if(fs.existsSync(sample)) assert(pcm.subarray(0,30*48000).equals(decode(sample,['-f','s16le'])))
let min=1
for(const cue of seq.flatMap(z=>z.cues)){
 let xy=0,xx=0,yy=0
 for(let k=Math.round(24000*cue.start);k<Math.round(24000*cue.end);k++){
  const x=pcm.readInt16LE(k*2),y=audio.readInt16LE(k*2)
  xx+=x*x;yy+=y*y;xy+=x*y
 }
 min=Math.min(min,xy/Math.sqrt(xx*yy))
}
assert(min>.98,min)
// Amostra exclusivamente o interior da caixa azul. O texto ocupa pixels claros.
const band=decode(movie,['-map','0:v','-vf','crop=1680:104:120:918,scale=420:26:flags=area,format=gray','-f','rawvideo'])
const size=420*26
assert.equal(band.length,size*n)
const changes=[], counts=new Set()
let least=Infinity
for(let f=0;f<n;f++){
 let white=0,delta=0,dark=0
 const k=f*size
 for(let p=k;p<k+size;p++){
  const x=band[p]
  if(x>148)white++
  if(x<80)dark++
  if(f && Math.abs(x-band[p-size])>85)delta++
 }
 assert(white>28 && dark>size*.45,'Legenda ausente no quadro '+f)
 least=Math.min(least,white)
 const i=caps.findLastIndex(c=>c.start<=f/24)
 assert(i>=0 && f/24<caps[i].end)
 if(f===0||delta>55)changes.push(f)
 counts.add(i)
}
assert.equal(counts.size,caps.length)
assert.deepEqual(changes,caps.map(c=>Math.ceil(c.start*24)))
const hash=f=>crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex')
const result=['# Uma abertura, dois efeitos opostos','',
'Versão narrada por Dora em português brasileiro. Testes executados no arquivo final.','',
'| Controle | Resultado |','|---|---|',
'| Vídeo | H.264, 1920 × 1080, 24 fps, '+n+' quadros, '+duration.toFixed(3)+' s |',
'| Áudio | AAC mono, '+a.sample_rate+' Hz, '+a.duration+' s |',
'| Legenda gravada na imagem | '+caps.length+' textos consecutivos em '+seq.length+' cenas. Nenhuma faixa depende do reprodutor. |',
'| Sincronia | Todas as mudanças no primeiro quadro de cada intervalo. Texto claro sobre fundo escuro nos '+n+' quadros. |',
'| Narração | Correlação mínima de '+min.toFixed(5)+' entre cada uma das '+seq.flatMap(s=>s.cues).length+' falas decodificadas e o PCM usado para renderizar. |',
'| Texto | O SRT coincide com as legendas renderizadas e com o roteiro normalizado. |','',
'A detecção visual mede contraste e transições na faixa das legendas. A verificação do texto compara os dados de entrada.','',
'## SHA-256','','~~~',...[movie,srt,'build/voz.pcm','roteiro.json','build/tempos.json','animar.cjs'].map(f=>hash(f)+'  '+f),'~~~','']
fs.writeFileSync('verificacao.md',result.join('\n'))
console.log(result.join('\n'))

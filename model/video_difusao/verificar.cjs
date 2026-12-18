// Decodificação e validação dos artefatos entregues. Node >=20 e FFmpeg.
const fs=require('node:fs'),{execFileSync}=require('node:child_process'),assert=require('node:assert/strict')
process.chdir(__dirname)
const base='../../output/video/ia_difusao'
const cues=require('./build/tempos.json'),roteiro=require('./roteiro.json')
const report=JSON.parse(execFileSync('ffprobe',['-v','error','-show_format','-show_streams','-of','json',base+'.mp4']))
const video=report.streams.find(s=>s.codec_type==='video')
const voice=report.streams.find(s=>s.codec_type==='audio')
const sub=report.streams.find(s=>s.codec_type==='subtitle')
assert.equal(video.codec_name,'h264')
assert.equal(video.width,1920);assert.equal(video.height,1080)
assert.equal(video.r_frame_rate,'24/1')
assert.equal(voice.codec_name,'aac')
assert.equal(sub.codec_name,'mov_text')
const duration=+report.format.duration
assert(duration>0 && duration<=300)
assert(Math.abs(duration-cues.at(-1).end)<.05)
assert(Math.abs(+voice.duration- +video.duration)<.05)
assert.equal(+video.nb_frames,Math.ceil(cues.at(-1).end*24))
assert.equal(fs.statSync('build/voz.pcm').size,Math.round(cues.at(-1).end*24000)*2)
assert.deepEqual(roteiro,cues.map(s=>s.cues.map(c=>c.txt)))
const plain=txt=>txt.trim().split(/\r?\n\s*\r?\n/).map(b=>b.split(/\r?\n/).slice(2).join(' ')).join(' ').replace(/\s+/g,' ')
const ext=fs.readFileSync(base+'.srt','utf8')
const embed=execFileSync('ffmpeg',['-v','error','-i',base+'.mp4','-map','0:s:0','-f','srt','-'],{encoding:'utf8'})
assert.equal(plain(ext),roteiro.flat().join(' '))
assert.equal(plain(embed),plain(ext))
const seconds=str=>str.split(':').reduce((total,val)=>total*60+Number(val.replace(',','.')),0)
let last=0,count=0
for(const m of ext.matchAll(/^([\d:,]+) --> ([\d:,]+)$/gm)){
 const a=seconds(m[1]), b=seconds(m[2])
 assert(last<=a && a<b && b<=duration)
 count++;last=b
}
assert(count>=roteiro.flat().length)
assert.equal(voice.tags.language,'por');assert.equal(sub.tags.language,'por')
assert.equal(voice.sample_rate,'48000');assert.equal(voice.channels,1)
const flat=cues.flatMap(s=>s.cues)
const intervalos=str=>[...str.matchAll(/^([\d:,]+) --> ([\d:,]+)$/gm)].map(m=>[seconds(m[1]),seconds(m[2])])
assert.equal(count,flat.length)
const intervalosExt=intervalos(ext),intervalosInt=intervalos(embed)
assert.equal(intervalosInt.length,count)
for(let i=0;i<count;i++){
  for (const [a,b] of [intervalosExt[i],intervalosInt[i]]){
    assert(Math.abs(a-flat[i].start)<.002 && Math.abs(b-flat[i].end)<.002)
  }
}
const {spawnSync}=require('node:child_process')
const decode=spawnSync('ffmpeg',['-nostdin','-nostats','-hide_banner','-v','info','-xerror','-i',base+'.mp4','-map','0:v:0','-map','0:a:0','-vf','blackdetect=d=0.4:pix_th=0.10','-af','silencedetect=n=-50dB:d=3,volumedetect','-f','null','-'],{encoding:'utf8'})
assert.equal(decode.status,0,decode.stderr)
assert(!/silence_start:|black_start:/.test(decode.stderr),decode.stderr)
const level=k=>Number(decode.stderr.match(new RegExp(k+'_volume: ([-.0-9]+) dB'))[1])
const peak=level('max'),mean=level('mean')
assert(peak<0 && mean>-35)
const audio=execFileSync('ffmpeg',['-v','error','-i',base+'.mp4','-map','0:a:0','-ar','24000','-ac','1','-f','s16le','-'],{maxBuffer:30e6})
const ref=fs.readFileSync('build/voz.pcm')
let minCorr=1
for(const cue of flat){
  let aa=0,bb=0,ab=0
  for(let k=Math.round(cue.start*24000);k<Math.round(cue.end*24000);k++){
   const a=audio.readInt16LE(k*2),b=ref.readInt16LE(k*2)
   aa+=a*a;bb+=b*b;ab+=a*b
  }
  const corr=ab/Math.sqrt(aa*bb)
  assert(corr>.95,'Falha de sincronia da voz em '+cue.start)
  minCorr=Math.min(minCorr,corr)
}
const hash=file=>require('node:crypto').createHash('sha256').update(fs.readFileSync(file)).digest('hex')
const root='../../quality_reports'
fs.mkdirSync(root,{recursive:true})
const md=[
 '# Verificação técnica do vídeo Uma abertura, dois efeitos opostos',
 '',
 'O FFmpeg decodificou todo o áudio e o vídeo sem erro. Os controles abaixo passaram. A revisão de conteúdo e a inspeção visual são independentes destes testes.',
 '',
 '| Controle | Resultado |','|---|---|',
 '| Duração do contêiner | '+duration.toFixed(3)+' s, limite de 300 s |',
 '| Vídeo H.264 | 1920 × 1080, 24 quadros por segundo, '+video.nb_frames+' quadros |',
 '| Voz AAC | Português, mono, 48 kHz, '+voice.duration+' s |',
 '| Áudio decodificado | Média de '+mean+' dBFS e pico de '+peak+' dBFS |',
 '| Correspondência da voz com o PCM original | Correlação mínima de '+minCorr.toFixed(5)+' entre as '+count+' falas, após reamostragem a 24 kHz |',
 '| Legendas em português | '+count+' segmentos em SRT e na faixa selecionável do MP4, sem sobreposição |',
 '| Texto | Roteiro, registro da locução, legenda externa e incorporada coincidem após normalizar espaços e quebras |',
 '| Sincronização | Início e fim de cada legenda a menos de 2 ms do registro da voz. A última termina em '+last.toFixed(3)+' s |',
 '| Trechos sinalizados | Nenhuma tela preta a partir de 0,4 s ou silêncio abaixo de −50 dB a partir de 3 s |',
 '',
 'O teste de correlação verifica se a codificação e os tempos preservaram a narração gerada. Ele não avalia a pronúncia da voz sintética.',
 '',
 '## Reprodução',
 '',
 'Executar `sh model/video_difusao/reproduzir.sh` na raiz do pacote extraído. As instruções e a procedência dos números constam do [guia](../model/video_difusao/LEIA-ME.md).',
 '',
 '## SHA-256',
 '',
 '~~~',
 ...[base+'.mp4',base+'.srt','roteiro.json','build/voz.pcm','build/tempos.json','animar.cjs','voz.cjs','verificar.cjs'].map(file=>hash(file)+'  '+(file.startsWith('../')?file.slice(6):'model/video_difusao/'+file)),
 '~~~',''
].join('\n')
fs.writeFileSync(root+'/2026-12-18_video_difusao_tecnica.md',md)
console.log(md)

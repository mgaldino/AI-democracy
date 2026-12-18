// Decodificação e validação dos artefatos entregues. Node >=20 e FFmpeg.
const fs=require('node:fs'),{execFileSync}=require('node:child_process'),assert=require('node:assert/strict')
process.chdir(__dirname)
const base='../../output/video/ia_mais_mercado_menos_poder'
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
execFileSync('ffmpeg',['-v','error','-xerror','-i',base+'.mp4','-map','0:v:0','-map','0:a:0','-f','null','-'])
console.log({duration,frames:video.nb_frames,voice:voice.duration,count,bytes:report.format.size})

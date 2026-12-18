"""Monta a amostra original e as falas novas sem alterar a velocidade da locução."""
import json
import subprocess
from pathlib import Path
import numpy as np
import soundfile as sf

home = Path(__file__).resolve().parent
build = home / 'build'
video = home.parents[1] / 'output' / 'video'
sr = 24000
script = json.loads((home / 'roteiro.json').read_text())
manifest = json.loads((build / 'falas.json').read_text())
assert [m['text'] for m in manifest] == [txt for scene in script[1:] for txt in scene]
sample, freq = sf.read(video/'ia_difusao_voz_feminina.wav',dtype='int16')
assert len(sample) == sr*30 and freq == sr
voice = np.where(np.abs(sample.astype(float))>40)[0]
gaps = np.where(np.diff(voice)>sr*.36)[0]
assert len(gaps)==6, gaps
starts = np.r_[voice[0],voice[gaps+1]]
ends = np.r_[voice[gaps],voice[-1]]
scenes = [dict(start=0,end=30,cues=[
    dict(txt=txt,start=float(s/sr),end=float(e/sr))
    for txt,s,e in zip(script[0],starts,ends,strict=True)])]
# Pausas escolhem o momento de revelar os números e de fechar cada argumento.
pauses = [
    [], [.34,.39,.49,.62], [.36,.34,.44,.54,.67],
    [.38,.46,.60,.40,.36,.65], [.42,.38,.47,.47,.62],
    [.44,.52,.65,.52,.39,.46,.74], [.40,.54,.58,.46,.60,.64],
    [.44,.58,.67,.40,.65,.44,.69], [.67,.48,.40,.60,.43,.65],
    [.55,.52,.45,.44,.64,2.0]
]
cursor=len(sample)
chunks=[]
for i,scene in enumerate(script[1:],1):
    obj=dict(start=cursor/sr,cues=[])
    n = int(sr*.47)
    chunks.append(np.zeros(n))
    cursor += n
    for m in (x for x in manifest if x['scene']==i):
        y,r = sf.read(build/m['file'])
        assert r==sr and len(y)==m['frames']
        start=cursor/sr
        chunks.append(y)
        cursor+=len(y)
        obj['cues'].append(dict(txt=m['text'],start=start,end=cursor/sr))
        n = round(sr*pauses[i][m['cue']])
        chunks.append(np.zeros(n))
        cursor+=n
    obj['end']=cursor/sr
    scenes.append(obj)
# Alinha o encerramento com o quadro de vídeo.
pad=(-cursor)%1000
chunks.append(np.zeros(pad))
cursor+=pad
scenes[-1]['end']=cursor/sr
assert cursor<=300*sr
sf.write(build/'novas.wav',np.concatenate(chunks),sr,subtype='FLOAT')
args=['ffmpeg','-nostdin','-hide_banner','-i',str(build/'novas.wav'),'-af']
spec='loudnorm=I=-17.3:LRA=9:TP=-2'
log=subprocess.run(args+[spec+':print_format=json','-f','null','-'],check=True,capture_output=True,text=True).stderr
m=json.loads(log[log.rfind('{'):log.rfind('}')+1])
params=':'.join('measured_'+k+'='+m['input_'+k] for k in ('i','tp','lra','thresh'))
audio=subprocess.check_output(args+[spec+':linear=true:'+params+':offset='+m['target_offset'],'-ar',str(sr),'-f','s16le','-v','error','-'])
data=sample.astype('<i2').tobytes()+audio
assert len(data)==cursor*2
(build/'voz.pcm').write_bytes(data)
(build/'tempos.json').write_text(json.dumps(scenes,ensure_ascii=False,indent=2)+'\n')
for i,scene in enumerate(scenes):
    print(i+1,round(scene['start'],3),round(scene['end'],3))

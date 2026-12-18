"""Gera as falas da Dora, em português brasileiro, com o mesmo modelo da audição."""
from pathlib import Path
import hashlib
import json
import os
import re
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

here = Path(__file__).resolve().parent
models = Path(os.environ.get("KOKORO_DIR", here.parent / "video_difusao/build/audicao"))
out = here / 'build'
out.mkdir(exist_ok=True)
rate = 24000
voice = 'pf_dora'
script = json.loads((here/'roteiro.json').read_text())
names = {
    '51,40%': 'cinquenta e um vírgula quatro por cento',
    '49,82%': 'quarenta e nove vírgula oitenta e dois por cento',
    '43,64%': 'quarenta e três vírgula sessenta e quatro por cento',
    '62,8%': 'sessenta e dois vírgula oito por cento',
    '56%': 'cinquenta e seis por cento', '40%': 'quarenta por cento',
    '6,8 pontos': 'seis vírgula oito pontos',
    '40 para': 'quarenta para', '16 pontos': 'dezesseis pontos'
}
# Pequenas variações de velocidade por fala, sobre a base da amostra B.
speed = [
    [], [1.01,1.04,1,.97], [1,1.04,1.02,1,.99], [1.02,1.01,.99,1.02,1.03,.98],
    [1,1.02,1.03,1,1.02], [1.05,1.02,1.03,1.02,1.03,1,.99],
    [1.03,1,.99,1.03,.98,1.02], [1.01,1,1,1.03,1.01,.99,.98],
    [.97,1.03,1.02,1,1.02,1.02], [1,1.01,.99,.99,.98,.97]
]
def spoken(text):
    for k,v in names.items():
        text = text.replace(k,v)
    text = re.sub(r'\bB\b', 'Bê', text)
    text = re.sub(r'(?<= )A(?=,|\.|\?| já )', 'Á', text)
    assert not re.search(r'\d|%',text),text
    return text

def synth():
    model = Kokoro(str(models/'kokoro-v1.0.onnx'), str(models/'voices-v1.0.bin'))
    manifest = []
    for i, scene in enumerate(script[1:],1):
        assert len(scene)==len(speed[i])
        for j, line in enumerate(scene):
            text = spoken(line)
            ipa = model.tokenizer.phonemize(text, lang='pt-br')
            tempo = .98*speed[i][j]
            reveal = (i,j)==(8,0)
            key = hashlib.sha256(f'{voice}|{ipa}|{tempo}|{"revelacao" if reveal else "v1"}'.encode()).hexdigest()[:14]
            f = out/f'{key}.wav'
            if not f.exists():
                if reveal:
                    question,sr = model.create('Mas quem decide se haverá abertura?', voice, speed=tempo, lang='pt-br')
                    answer,_ = model.create('A decisão é de Pequim.', voice, speed=.98, lang='pt-br')
                    pcm = np.concatenate([question, np.zeros(round(rate*.57)), answer])
                    (out/'pequim.json').write_text(json.dumps((len(question)+round(rate*.57))/rate))
                else:
                    pcm,sr = model.create(ipa, voice, speed=tempo, is_phonemes=True,
                                          sentence_pause=.30, clause_pause=.07)
                assert sr==rate and np.isfinite(pcm).all() and len(pcm)>rate
                fade = np.linspace(0,1,round(rate*.008))
                pcm = pcm.copy()
                pcm[:len(fade)] *= fade
                pcm[-len(fade):] *= fade[::-1]
                sf.write(f,pcm,sr,subtype='FLOAT')
            n = sf.info(f).frames
            print(i+1,j+1,round(n/rate,2),text,ipa,flush=True)
            manifest.append({'scene':i,'cue':j,'file':f.name,'frames':n,'text':line})
    (out/'falas.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
    print('Segundos sem pausas, além da amostra:',sum(x['frames'] for x in manifest)/rate)

if __name__ == '__main__':
    synth()

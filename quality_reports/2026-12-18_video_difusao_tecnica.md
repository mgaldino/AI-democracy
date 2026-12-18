# Verificação técnica do vídeo Uma abertura, dois efeitos opostos

O FFmpeg decodificou todo o áudio e o vídeo sem erro. Os controles abaixo passaram. A revisão de conteúdo e a inspeção visual são independentes destes testes.

| Controle | Resultado |
|---|---|
| Duração do contêiner | 298.708 s, limite de 300 s |
| Vídeo H.264 | 1920 × 1080, 24 quadros por segundo, 7169 quadros |
| Voz AAC | Português, mono, 48 kHz, 298.708000 s |
| Áudio decodificado | Média de -15.1 dBFS e pico de -3.1 dBFS |
| Correspondência da voz com o PCM original | Correlação mínima de 0.99961 entre as 56 falas, após reamostragem a 24 kHz |
| Legendas em português | 56 segmentos em SRT e na faixa selecionável do MP4, sem sobreposição |
| Texto | Roteiro, registro da locução, legenda externa e incorporada coincidem após normalizar espaços e quebras |
| Sincronização | Início e fim de cada legenda a menos de 2 ms do registro da voz. A última termina em 296.538 s |
| Trechos sinalizados | Nenhuma tela preta a partir de 0,4 s ou silêncio abaixo de −50 dB a partir de 3 s |

O teste de correlação verifica se a codificação e os tempos preservaram a narração gerada. Ele não avalia a pronúncia da voz sintética.

## Reprodução

Executar `sh model/video_difusao/reproduzir.sh` na raiz do pacote extraído. As instruções e a procedência dos números constam do [guia](../model/video_difusao/LEIA-ME.md).

## SHA-256

~~~
5e8bd8a4e3f08bd48955c3ac89031be1cf8d595b8c1880f8e5fe1cab93cb8ad5  output/video/ia_difusao.mp4
85bb71f902f3ebe5d2036c95376385fc1c496906ed2fb5144322b4ccaae10c13  output/video/ia_difusao.srt
2297446fba2963ca62324c704f2d2ad579ec1bf1a193cfb0444ab4d5bc28bd7d  model/video_difusao/roteiro.json
05701cde8e81f16aa5bdd241d8f5d27cfba6c0dbda3c2e244c1e0a2bbb819990  model/video_difusao/build/voz.pcm
d515e30393e096250e8b06019c33b0b09fc01636bc3ead27425af8dbe7678c8d  model/video_difusao/build/tempos.json
eda1efffbf6c7ef330d70810d6aee1b75afb2a3fe544fd95704224602ab7d28b  model/video_difusao/animar.cjs
fa2b70322bf927e315bc1a3fe5b39344282a33b7263064999f1747306cc518bf  model/video_difusao/voz.cjs
b118a8543eb27f2934873a63a4520e14ae1be7f51741209d9a1d2a13acbad729  model/video_difusao/verificar.cjs
~~~

## Teste do pacote de fontes

O ZIP foi extraído em pasta nova. A reprodução com o áudio incluído passou nos controles técnicos. O MP4 e a legenda externa coincidiram byte a byte com os da entrega no ambiente de produção.

~~~
20b74fdf0fbeb248c708c89f3915ad5fffb99287b5a21f3af32a8b7dac03acdb  output/video/ia_difusao_fontes.zip
~~~

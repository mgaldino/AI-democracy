# Uma abertura, dois efeitos opostos

Versão narrada por Dora em português brasileiro. Testes executados no arquivo final.

| Controle | Resultado |
|---|---|
| Vídeo | H.264, 1920 × 1080, 24 fps, 6851 quadros, 285.458 s |
| Áudio | AAC mono, 48000 Hz, 285.458000 s |
| Legenda gravada na imagem | 60 textos consecutivos em 10 cenas. Nenhuma faixa depende do reprodutor. |
| Sincronia | Todas as mudanças no primeiro quadro de cada intervalo. Texto claro sobre fundo escuro nos 6851 quadros. |
| Narração | Correlação mínima de 0.99982 entre cada uma das 59 falas decodificadas e o PCM usado para renderizar. |
| Texto | O SRT coincide com as legendas renderizadas e com o roteiro normalizado. |

A detecção visual mede contraste e transições na faixa das legendas. A verificação do texto compara os dados de entrada.

## SHA-256

~~~
c613c0aca12a273bac0334404f40665c8de5d7c5af1c5a1c9fdf18a0240ad104  ../../output/video/ia_difusao_dora_legendado.mp4
7f396d989e759677109a65a462dc693189b6a6f90a9bb071c1a56959a717007c  ../../output/video/ia_difusao_dora.srt
6808d346bcf0f1c3a3fa9a147e04ef612a87c05c10b8579cdb80daf719691997  build/voz.pcm
f1ef4ccbfafe8c1d21d19aa40a30f2054f0af4b5166b47a65f623b612f918566  roteiro.json
993305b6de81d3f320b2576e93bf9538bfb4e82bf004e2131c3f423161e64d37  build/tempos.json
f49e08d30b46b569c59b16b3e6a82aaa39586b609c90c23d7291e8e65c0cd650  animar.cjs
~~~

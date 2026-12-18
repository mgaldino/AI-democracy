# Mais mercado, menos poder?

Vídeo original para discussão no projeto IA-dem, em português brasileiro. Os arquivos de entrada reproduzem a versão narrada sem precisar de um serviço de síntese de voz. O número de clientes e os ganhos são exemplos sintéticos do relatório de 18/12/2026.

## Como reproduzir

Na raiz do pacote extraído, com Node.js, @napi-rs/canvas e FFmpeg disponíveis, executar os comandos abaixo. O primeiro grava ou substitui o MP4 na pasta output/video do pacote. O segundo decodifica o vídeo e registra os controles técnicos em Markdown.

```sh
node model/video_ia/animar.cjs
sh model/verificar_video_ia.sh
```

O renderizador usa as fontes Georgia e Avenir Next, com alternativas Palatino e Helvetica Neue. A disponibilidade de fontes e a versão dos codificadores podem alterar a aparência e o hash. O arquivo build/voz.pcm contém a narração mono a 24 kHz em PCM de 16 bits com sinal, little-endian. Os tempos de cada fala vêm de build/tempos.json. A legenda SRT fornecida em output/video é incorporada ao MP4 como faixa selecionável.

Para mudar o texto, edite roteiro.json. No macOS com a voz Luciana instalada, rode `node model/video_ia/voz.cjs` antes dos dois comandos acima para recriar o áudio, os tempos e a legenda. Ao alterar as falas, confira os tempos de animação no renderizador e os intervalos de corte das legendas.

A verificação visual usou vinte imagens ao longo das oito cenas, geradas com `node model/video_ia/animar.cjs --preview`. Dez imagens foram revistas depois das correções. Os tempos de prévia correspondem ao roteiro original.

Ambiente de produção com Node.js 25.5.0, @napi-rs/canvas 0.1.100 e FFmpeg 8.0.

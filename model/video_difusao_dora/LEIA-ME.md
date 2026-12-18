# Uma abertura, dois efeitos opostos

A versão com a locução feminina da amostra B usa a voz neural brasileira Dora (pf_dora) do Kokoro 1.0. Os trinta segundos iniciais vêm do áudio escolhido pelo autor. A locução seguinte mantém o exemplo da Tabela 2 do artigo *AI Diffusion under the Threat of Economic Coercion*. A resposta sobre Pequim tem uma pausa antes da revelação. Dez cenas, 59 falas, 60 legendas diretamente na imagem. A legenda de cada frase permanece até a entrada da próxima, inclusive nas pausas. Não é preciso carregar o arquivo SRT.

## Reprodução com a narração incluída

Na raiz do pacote extraído, execute `sh model/video_difusao_dora/reproduzir.sh`. O comando grava a versão legendada em `output/video/ia_difusao_dora_legendado.mp4`, gera a transcrição SRT e refaz a verificação. A animação usa o PCM mono de 24 kHz, 16 bits little-endian de build/voz.pcm, com tempos em build/tempos.json. A pasta contém a narração inteira e dispensa acesso ao sintetizador e à rede.

Ambiente usado no macOS com Node 25.5.0, @napi-rs/canvas 0.1.100, FFmpeg 8.0 e FFprobe. Fontes Georgia e Avenir Next. Fontes e versões diferentes podem alterar a renderização e os hashes.

## Para editar a voz

Esta etapa opcional requer Python 3.12, kokoro-onnx 0.6.1, numpy 2.5.5, soundfile 0.14.0 e onnxruntime 1.32.0. Configure KOKORO_DIR para a pasta contendo kokoro-v1.0.onnx e voices-v1.0.bin da [distribuição pública do Kokoro ONNX](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0). Os pesos e os programas de terceiros ficam fora do ZIP. Na pasta model/video_difusao_dora, execute `python sintetizar.py`, `python montar.py` e `sh reproduzir.sh` para recriar a narração a partir da segunda cena. Para manter a primeira cena igual à da amostra, o script lê output/video/ia_difusao_voz_feminina.wav. Se mudar o texto, confira a divisão das linhas em legendas.cjs e o instante das animações em animar.cjs.

O teste em verificar.cjs compara o áudio de cada fala com o original, confere as mudanças de legenda e a presença de texto claro em fundo escuro em todos os quadros. A verificação não usa reconhecimento de caracteres. Os percentuais são hipotéticos.

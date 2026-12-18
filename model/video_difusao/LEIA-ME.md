# Uma abertura, dois efeitos opostos

Animação explicativa em português brasileiro do artigo *AI Diffusion under the Threat of Economic Coercion*, de Manoel Galdino, Universidade de São Paulo. Versão de 18 de dezembro de 2026, 17 páginas. O vídeo apresenta a Tabela 2 e o Corolário 2, p. 8, com as contas do apêndice A.9, p. 17. A seguradora brasileira é o caso hipotético que abre o manuscrito. A animação foi desenhada em código, reutilizando a tecnologia de desenho e de narração do vídeo bilateral. Os arquivos dos dois vídeos são independentes.

## Como reproduzir

Para assistir, use [a versão com legendas permanentes](../../output/video/ia_difusao_legendado.mp4). A preferência é sempre entregar o vídeo com as legendas gravadas na imagem. O original com faixa selecionável fica disponível para edição. Para refazer apenas a versão legendada, execute `sh model/video_difusao/legendar.sh` na raiz do projeto, com FFmpeg e suporte a libass.

Na raiz da cópia extraída do ZIP, com Node.js, @napi-rs/canvas, FFmpeg e FFprobe instalados, execute

```sh
sh model/video_difusao/reproduzir.sh
```

O comando grava ou substitui `output/video/ia_difusao.mp4`, verifica a íntegra dos fluxos e registra o resultado em `quality_reports/2026-12-18_video_difusao_tecnica.md`. A narração original em português está em `model/video_difusao/build/voz.pcm`, em PCM mono de 16 bits com sinal, little-endian, 24 kHz. O arquivo `build/tempos.json` registra os tempos das cenas e das falas. A legenda `output/video/ia_difusao.srt` é incorporada ao MP4 em faixa selecionável. Todo o processo funciona localmente, com as dependências já disponíveis.

O ambiente de produção usa Node.js 25.5.0, @napi-rs/canvas 0.1.100, FFmpeg 8.0 com libx264 e AAC, Georgia e Avenir Next no macOS. A renderização tenta Palatino e Helvetica Neue na ausência dessas fontes. Mudanças de fontes, ambiente e versões de codificadores podem alterar o resultado. Os arquivos de fontes tipográficas e os programas de terceiros não fazem parte do pacote.

### Opções

- `node model/video_difusao/animar.cjs --preview` gera um PNG por frase 0,46 s antes do fim da respectiva fala. `node model/video_difusao/pranchas.cjs` reúne as imagens por cena.
- `sh model/video_difusao/transicao.sh` extrai seis quadros do MP4 durante a transição do gráfico final, nos tempos da narração original.
- Para modificar o texto, edite `roteiro.json`. No macOS com a voz Luciana disponível, execute `node model/video_difusao/voz.cjs` para refazer o PCM, os tempos e o SRT. As falas têm uma legenda cada. O sintetizador recebe os percentuais por extenso. Se mudar a estrutura ou a duração das frases, ajuste a animação, os intervalos de teste e a leitura de números conforme necessário antes de reproduzir.
- `sh model/video_difusao/empacotar.sh` cria o pacote ZIP após a verificação.

- Na cópia de trabalho com o vídeo já gerado, `sh model/video_difusao/testar_pacote.sh` extrai o ZIP em pasta nova e compara os arquivos após reprodução. O relatório externo registra o hash do ZIP testado.
## O que o exemplo compara

O desfecho é a proporção de empresas que escolhem o serviço americano para uma mesma tarefa já realizada com IA. A e B têm mercados do mesmo tamanho, tecnologia, preços e perfis de compradores idênticos. Só varia o valor médio que Washington atribui a uma concessão adicional do parceiro. As cifras são exemplos do modelo.

| Mercado | Pesos fechados | Abertura e exigência em B | Abertura e retirada da exigência |
|---|---:|---:|---:|
| A | 62,80% | 56,00% | 56,00% |
| B | 40,00% | 43,64% | 56,00% |
| Média mundial | 51,40% | 49,82% | 56,00% |

Nos dois cenários de abertura, há serviço sem exigência em A. Na coluna do meio, a exigência continua em B e as concessões e exceções podem mudar. A abertura é dada nessa comparação. Se Pequim antecipasse a manutenção da exigência e pudesse escolher, reteria os pesos. A participação mundial americana ficaria em 51,40%. Quando Washington pode mudar de decisão, Pequim financia a abertura e Washington deixa de exigir apoio em B. A média chega a 56%. O roteiro não atribui os números a países reais.

## Identificação do manuscrito

SHA-256 dos originais preservados no projeto, fora do pacote de reprodução da animação.

```
aeac0f15a6672a2d7342bb83b46001e4f1e5abdb67a1181526a3d8cd477f4d19  ia_diffusion.Rmd
31c5921f41eba0bb89779e4b21de99d3f78e776f5f6795a19cd642174023f5fb  output/pdf/ia_diffusion.pdf
```

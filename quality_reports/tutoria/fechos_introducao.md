# Como terminam as dez introduções

Leitura para os [§§7–8 de AI Diffusion](../../ia_diffusion.md#L19), 20/12/2026. [Caderno com os dez fechos completos](../../output/pdf/ia_diffusion_fechos_introducao.pdf). Os marcadores do PDF levam a cada artigo.

## Critério

A introdução termina no próximo título, mesmo quando a seção seguinte discute a literatura. Classifiquei o último parágrafo de argumento antes de um eventual roteiro geral. Um roteiro pode conter argumentos, sobretudo no caso de Eilstrup-Sangiovanni e Verdier. Uma frase que apresenta uma extensão e já explica o resultado não basta para contar um roteiro. Excluí notas. A numeração dos originais conta desde a primeira página de cada PDF, incluindo capas.

| Caderno | Artigo e página do PDF original | Último movimento do argumento | Roteiro geral |
|---|---|---|---|
| 1 | Gao e Szabo, 3 | A maior disposição de um ditador forte a partilhar poder explica por que a aparente concessão pode significar que a ameaça de sanção fracassou. | Não |
| 2 | Goldstein, 6 | Distingue implementar uma política uma vez de manter a capacidade de fazê-lo. Indica o alcance para o estudo da capacidade estatal. | Não |
| 3 | Kenkel e Schram, 3 | O penúltimo parágrafo diz o que é preciso saber sobre tecnologias militares para prever os efeitos na barganha. O último identifica a hipótese que restringe o alcance de resultados anteriores. | Não |
| 4 | Fox e Polborn, 2 | Confrontam evidência sobre gastos com duas previsões. A cooperação tácita no jogo repetido pode inverter a previsão do jogo de uma rodada. | Não |
| 5 | Callander e McCarty, 3 | Explicam por que discordar sobre o que constitui uma experiência bem-sucedida pode interromper a experimentação. O roteiro local já pertence à seção seguinte. | Não |
| 6 | Frendem, Joseph e Spaniel, 4 | Discutem uma conclusão de Powell e outras situações em que o poder de barganha pode melhorar repetidamente. | Não |
| 7 | Ruggiero, 4 | Relaciona a escolha de quem propõe acordos à barganha legislativa e indica um uso futuro do mecanismo. | Não |
| 8–9 | Aghion e Tirole, 5–6 | Isolam o que já se sabia sobre custos da informação e a contribuição sobre a influência recíproca entre autoridade e informação. | Sim, separado |
| 10 | Rajan e Zingales, 6 | Situam a própria pergunta diante de dois trabalhos próximos. A última comparação distingue incentivos ao investimento e divisão das rendas. | Sim, separado |
| 11–12 | Eilstrup-Sangiovanni e Verdier, 3–4 | Enumeram três contribuições, a última sobre o poder de saída de coalizões. O roteiro também justifica os casos e explicita o limite da inferência. | Sim, misto |

## Leitura para a reescrita

Sete introduções dispensam o roteiro geral. Três o incluem. Nenhum dos dez parágrafos de argumento identificados acima abre com pergunta. A contagem descreve a amostra, sem avaliar se uma pergunta funciona. Ela abrange um artigo com teoria em prosa. A contagem de roteiros coincide com a da [síntese da tutoria, N-73](/Users/manoelgaldino/.codex/skills/formal-writing-tutor/base/nivel2_funcoes/revisado/F1_motivacao_e_ponte.md#L105).

Gao e Szabo oferecem o paralelo mais próximo para terminar com a inversão da leitura política de um comportamento observável. Kenkel e Schram ajudam a pensar a alternativa de terminar com as condições para interpretar uma observação. Em AI Diffusion, a firma que adota IA americana porque pode recorrer à chinesa cumpre a primeira função. A lista de três elementos para avaliar o poder de Washington cumpre a segunda.

## Reprodução

Na raiz do projeto, executar `sh quality_reports/tutoria/fechos_introducao.sh`. O [script](fechos_introducao.sh) usa [pdfTeX](fechos_introducao.tex) e Poppler para reunir as páginas do corpus local, comparar o texto extraído de cada intervalo com o original e gerar prévias. Para outra instalação, definir `TUTOR_BASE` com o caminho da pasta `base` da skill `formal-writing-tutor`. A classificação é de leitura humana.

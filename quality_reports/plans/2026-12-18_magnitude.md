# Magnitude da expansão sob risco de corte limitado

## Estado

Manoel pediu as restrições analíticas para uma expansão economicamente expressiva com risco moderado. A [nota de sete páginas](../../output/pdf/ia_magnitude.pdf) dá a resposta na variante com tarefas permanentes, troca imediata, experiência de valor h comum nos dois regimes, abertura atuando somente em B e margem americana de 1 em cada período. Não houve alteração de ia_diffusion.Rmd. Os patamares de risco (10%, 20%, 30%) e metas (1, 3, 5 pontos percentuais) são referências analíticas do exercício, sem significado empírico atribuído pelo autor. Mantêm-se as decisões sobre a comparação de equilíbrios únicos e a escolha de publicação da [seção Estado](2026-12-14_preferencias-marginais-e-abertura.md#estado).

**Resultados gerais.** Com teto de risco r, meta z > 0 e d = B_F − B_O > 0, a demanda requer h ≥ k(z+d), n_F > (k−1)z+kd e z+d < 1/k, com k=(2−r)/r. Para 20%, n_F > 8z+9d. O ganho relativo é inferior a 12,5%. Em uma base inicial de 43%, ganhar 5 pontos exige d < 0,03/9. Com h=0,38 e d=0,03 o teto é de 1,22 ponto, efetivamente quase atingido com μ=0,5348. Para conferir uma meta, avalia-se o risco aberto na base desejada n_F+z, usando o sinal do resíduo. Comparar a mesma economia antes e depois de abrir. Diferenças entre mercados ilustram possibilidades e não isolam o efeito de um parâmetro.

**Uniformes originais.** Com Z uniforme unitário, eleição uniforme de meia largura 0,05, 0 < h < B_O < B_F < 1, c > 0 e adoção única em cada regime, q_F ≤ 20% implica Δn < 5 pp, mesmo sem exigir saldos positivos. A conjectura e os testes de derivada e nível vieram da discussão lateral encaminhada por Manoel. A reconstrução acrescentou o teste do extremo fechado, a condição de financiamento e refinamento das cotas. Com A_F > 20%, necessário para o parceiro sozinho pagar a abertura com C/v = 0,20, Δn < 4,2 pp. A prova assistida por aritmética racional cobre o contínuo e admite risco residual aberto. Para 4, 3,5 e 3 pp a exclusão foi inconclusiva. Com risco de até 10% não há expansão financiada nesse ambiente. Não confundir condição necessária com suficiente.

A grade fina encontrou 39,80% → 42,60%, risco 19,998% → zero, ganho de 2,80 pp (7,04% da base inicial), saldos americano 0,05049 e chinês 0,003. h=0,425, d≈0,019217, c≈0,421423 < h admissível, pois a resposta é truncada em 1. Há também um caso com c≥h e 2,2 pp. A grade visa q_O=0. Nenhum máximo foi inferido da busca. Um limite inferior de 2,8 e superior de 4,2 pp para o supremo financiado continuam válidos se se exigir benefício americano. Com Z uniforme até 1,50, e=0,05, h=0,67 e d≈0,01103, há 63% → 69,30%, risco 19,90% e ganho de ambos. Com teto de Z igual a 1 e e=0,025, há 4,6 pp com 19,90% de risco. São construções com mudanças simultâneas nas primitivas. A nota prova a transformação de escala.

**Retomada.** Ler pp. 1–4 e depois a prova das pp. 5–7, com a p. 4 de [ia_fronteira](../../output/pdf/ia_fronteira.pdf) para o teto de 60%. Ver [estática de distribuições](2026-12-18_distribuicoes.md). Se o autor quiser estreitar o intervalo, priorizar a meta de 3 pp. Usar sinais do resíduo também em bases intermediárias e abaixo de n_F. O resultado sobre a ordem de grandeza independe de obter o supremo exato. A integração ao paper continua sem decisão do autor.

**Verificação.** Revisão independente de provas, scripts antes da execução, tabelas e visual. [Certificado](../2026-12-18_ia_magnitude_prova.md), [exemplos](../2026-12-18_ia_magnitude_exemplos.md), [fontes](../../output/ia_magnitude_fontes.zip). Da raiz do pacote, usar Python 3.10+ sem otimização, pdfLaTeX e Poppler. Os dois scripts Python são independentes.

```sh
python3 -B model/ia_magnitude_prova.py
python3 -B model/ia_magnitude_exemplos.py
sh model/compilar_ia_magnitude.sh
```

# Auditoria independente da competição por tarefas e do financiamento

**Parecer favorável em 15/12/2026 para uma janela de treino.** As condições de escolha, a ultrapassagem estrita e o contraexemplo da líder são sustentados pelo jogo proposto. A cópia antiga muda os preços mesmo sem persistência política. A posição ao fim do treino é anterior a qualquer publicação futura.

Revisão analítica independente, sem alterar a implementação nem executar a simulação. Conferi as equações da [nota](../model/ia_china_tarefas.md) por substituição e desvios, e comparei com os [resultados sintéticos](2026-12-15_china-tarefas-resultados.md). O jogo é sequencial, de informação completa, com um subjogo simultâneo de preços uniformes e diferenciação vertical. A verificação não depende de invocar um teorema externo de existência de equilíbrio.

## Verificação dos incentivos

**Preços.** Para $h>l>0$, escreva $d=h-l$ e $D=4h-l$. Uma líder sem vendas poderia desviar para $d/2$ e vender com margem a pelo menos metade dos tipos. Contra $p_H>0$ a seguidora pode escolher $0<p_L<\min\{l,lp_H/h\}$ e vender com lucro. Portanto os dois preços e as duas demandas são positivos. Isso exclui as quinas em que a opção gratuita ou uma firma elimina a rival. Os cortes de equilíbrio são $d/D$ e $(2h-l)/D$. As participações na massa total são $d/D$ para a cópia, $h/D$ para a seguidora e $2h/D$ para a líder, que somam um.

A prova global também admite uma verificação direta. Quando há vendas, a receita da líder é limitada por $Mp_H(1-(p_H-p_L)/d)$, e a da seguidora por $Mp_L((p_H-p_L)/d-p_L/l)$. Cada limite é uma parábola estritamente côncava no preço próprio. O par proposto atinge simultaneamente os dois máximos e ambos os limites, pois os cortes são interiores. Desvios sem vendas rendem zero. As duas condições de primeira ordem têm solução única. O argumento estabelece unicidade em estratégias puras no interior.

Se $l=0<h$, a cópia domina a licença inferior e a líder monopoliza o acréscimo. Quando $h=l>0$, menor preço positivo admite um desvio lucrativo da rival que não vende, inclusive se nenhuma vende. No empate positivo com vendas, uma pequena subcotação captura o mercado. Contra preço positivo, uma firma com preço zero pode cobrar algo. Restam dois preços nulos. Quando $h=l=0$, todas as licenças valem zero sobre a cópia e os preços são irrelevantes. Em todos esses casos, as receitas de equilíbrio são únicas, mesmo que os preços não o sejam.

**Cópias.** Com $r=l/h$ anterior à abertura, as duas perdas da seguidora chinesa e da líder americana, divididas por $Md$, são $r/(4-r)^2$ e $4/(4-r)^2-1/4$. A segunda sobre a primeira é $(8-r)/4$. Inverter a liderança muda a razão chinesa sobre americana para $4/r$, pois a publicação então zera ambas as receitas. A derivada de $r$ em $P$ é $-d/h^2$ a capacidades fixas. Quando a China se aproxima da liderança mantendo $U$ e $P$ fixos, por sua vez, $d$ diminui. O efeito na receita americana é positivo no interior e contínuo com zero em ambos os extremos. As razões não se aplicam aos denominadores nulos.

**Caixa e participação.** A função privada $V(x)$ tem inclinações 2 e 1, ambas positivas. Escolher um preço que maximiza a receita continua ótimo dada qualquer transferência fixa. Recusar rende $V(w_F)$ porque não há nova oferta. A inversão por trechos de $V$ para a meta $V(w_F)-B$ é correta, inclusive se a meta já é atingida sem subsídio ou exige pagamento além do teto. Para $B=0$ basta repor toda a receita de licenças perdida. O valor privado perdido sem compensação pode ser maior que a receita perdida.

**Ótimo global.** O governo pode comparar o melhor valor do ramo que conserva a capacidade, obtido no piso, ao melhor valor do ramo de treino. O segundo tem derivada decrescente até o teto e custo estritamente crescente além dele. Truncar a raiz e respeitar o piso cobre também $w_j\ge\bar I$ e $m_j>\bar I-w_j$. Com caixa nulo, conservar cobre o ponto sem treino. No ramo Box–Cox com $\nu<1$, a regra de não treinar a zero pode gerar descontinuidade se $g>\beta/(1-\nu)$, mas o ótimo do ramo de treino com caixa inicial nulo continua em transferência positiva pela derivada à direita e pelo teto positivo. A comparação de candidatos permanece válida. Não há segunda solução melhor por rejeição, pois $(F,0)$ está disponível. O desempate seleciona a política e o menor gasto. Ofertas distintas que induzem a mesma política e gasto não implicam estratégias contratuais únicas.

**Escolha e ultrapassagem.** Subtrair os valores otimizados dá o treino americano perdido menos $[C-U]_+$ e menos $K_C$. Como $w_F\ge w_O$ e $m_F=0$, todo gasto aberto é possível fechado, com progresso chinês fracamente maior. Logo $K_C\ge0$. Quando $C<U$, o ganho de capacidade necessário para ultrapassar é estritamente positivo, de modo que o piso de conservação chinês não basta e a inversão exponencial é válida até com investimento americano zero. No ramo ativo, exigir $D_O>0$ e $D_F\le0$ dá o intervalo aberto à esquerda e fechado à direita. Para ter escolha ótima de publicar, é preciso ainda $G_O>G_F$. Se o teto não vincula nos EUA, multiplicar por $L+\pi_{US}^O>0$ e dividir por $\exp(K_C/\beta)-1>0$ produz o corte em $L$ informado. Com teto ou conservação ativos, a decomposição em níveis tem precedência.

## Testes adversariais nos exemplos

- Com $P=0$, $\kappa=1$ ou 3, a abertura viabiliza a liderança pelo mesmo piso de aceitação. O contrato fechado é reotimizado e os valores líquidos trocam de ordem. Toda implementação deve usar o piso exato, não o valor arredondado para três casas.
- Com $P=8$ e a China atrás, as receitas fechadas dos EUA e da China são 8 e 1. A receita americana aberta é 6,125. Os investimentos americanos são 9 e 7,125. O piso aberto de 1 vincula e o gasto fechado é $(\sqrt{116}-10)/2$. Os dois limiares da nota seguem da multiplicação das razões de investimento por $\exp(1/4)$. O corte de caixa americano de aproximadamente 5,958 fica abaixo de 6, ponto em que o investimento fechado atinge 14. Depois do corte, a razão entre os investimentos americanos não volta a subir. A conclusão não requer extrapolar a expressão sem teto.
- Quando $C=10$ e $U=9$, a publicação entrega uma unidade de capacidade aos EUA, mas reduz seu avanço em $4\ln 2$. A China investe 14 nas duas opções. O custo fiscal adicional é $32/\kappa$, pois a transferência de 8 é necessária para a adesão. Assim a diferença de valor é $4\ln 2-1-32/\kappa$, negativa para 1 e positiva para 100. A firma americana consegue copiar livremente em ambos os testes de abertura. O resultado vem da restrição de caixa do treino seguinte.

## Escopo e recomendações

Não identifiquei falha crítica de equilíbrio. A mudança substantiva em relação à versão dinâmica anterior é usar o nível acessível como intercepto de uma janela, o que deixa a oportunidade de treino dos EUA dependente da cópia. Não se demonstrou uma trajetória de várias gerações, nem que publicar seja ótimo para toda seguidora. A liderança posterior não é uma renda futura internalizada pelas firmas. O benefício de conservar rendas para o governo opera pelo financiamento e pela participação. Reintegrar coerção ou acrescentar direitos sobre lucros da safra seguinte exigirá verificar novamente os preços e os incentivos.

**Tabela 1. Prioridade de eventual formalização em Lean.** Nenhuma das provas foi executada em Lean.

| Componente | Dificuldade | Estratégia |
|---|---|---|
| Participações, razões e decomposição do valor | Baixa | Limpar denominadores com sinais estabelecidos e usar identidades algébricas |
| Preços ótimos globais | Média | Completar quadrados nos limites de receita e separar os casos de vendas nulas |
| Adesão e transferências | Média | Separar piso e teto, demonstrar monotonicidade e usar derivadas no ramo ativo |
| Corte de hardware e caixa | Média | Explorar monotonicidade de logaritmo e exponencial com hipóteses de positividade |
| Dinâmica posterior | Fora do escopo | Formular primeiro o jogo de continuação |

**Tabela 2. Versões conferidas após os esclarecimentos sobre preços idênticos, arredondamento do piso e perda de receita.**

| Arquivo | SHA-256 |
|---|---|
| model/ia_china_tarefas.md | `b11b6d14110eb989f143d8d1d91ea6b60de8dfbd0fa4a8af0ddc330991537f67` |
| quality_reports/2026-12-15_china-tarefas-resultados.md | `d0c1b4c3d4986a31857a93b4d6a85d9d04ac6d3915b06f2e179ba1408c9208f2` |

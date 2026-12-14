# Auditoria do modelo de publicação de pesos

14/12/2026. Revisão independente da construção da [nota sobre abertura](../model/ia_abertura_china.md). Jogo dinâmico com ofertas condicionais, uma escolha privada de fiscalização e um problema de renovação em tempo discreto. Referência metodológica para a conferência é o princípio de otimalidade de Bellman. Derivação manual, sem simulação ou validação empírica.

**Veredicto.** A política de renovação é ótima sob os incentivos estacionários especificados e a aceitação da oferta no empate. Pode haver mais de um calendário ótimo. A decisão se refere ao governo de uma autocracia dada. Não há comparação dos valores de uma mesma elite sob dois regimes nesta peça.

Versão final conferida após os esclarecimentos de notação, informação e horizonte, com SHA-256 `9bac1ea9254cb7954c4bc1f658e4901c5257da3ebc3ba1ea41327b12b2cb4888`. A segunda derivação adversarial, anterior a esses esclarecimentos, chegou aos mesmos valores, condições de renovação e ressalvas de interpretação.

## Conferência independente

1. **Firma.** Na estratégia em que a oferta futura cobre exatamente o custo de cada titular, aguardar não cria excedente incremental para a firma. Aceitar se e somente se a oferta cobre a perda torna ótima a oferta mínima, condicional à decisão de abrir. A conta usa transferências sem restrição orçamentária e conhecimento da perda pelo governo. Uma oferta excessiva não melhora o estoque. Uma insuficiente equivale a esperar. Esse argumento sustenta o equilíbrio proposto sem demonstrar unicidade entre estratégias dependentes da história.
2. **Coalizão.** Com falha desconhecida no momento da decisão e benefício esperado $pb$, a fiscalização é ótima quando $pb-k(i)-z\ge0$. O custo privado contínuo torna irrelevante o desempate. A perda política esperada $pL F(pb-k(i))$ é fracamente decrescente na idade da cópia. A expressão pressupõe que a prova não mude os estados de períodos futuros. O custo político reaparece a cada período de uso possível, inclusive depois de cessar o benefício externo.
3. **Antecipações.** Enquanto a cópia atende, divulgar outra não amplia a demanda. Na data em que a antiga expira, a melhor versão de um plano antecipado pode ser publicada a um custo presente fracamente menor. A fiscalização até ali é fracamente menos onerosa com o adiamento. O argumento usa disponibilidade posterior das gerações, custo de divulgação decrescente com a idade e ausência de ganhos adicionais por qualidade dentro da faixa de demanda.
4. **Espera.** Para estoque expirado, abrir agora tem valor $B$ independente da idade herdada. Se esperar um período extra após $m$ períodos de espera, a diferença dividida por $\delta^m$ é $-c(i+m)-(1-\delta)B$. Ela só pode cruzar zero de baixo para cima. O valor máximo é atingido em um extremo, com indiferença de uma espera interior apenas se todos os incrementos forem nulos. Esperar para sempre vale $-Y_i$.
5. **Renovação.** No estado de expiração $M=H+1$, cada ação de abrir rende $P_d+\delta^{n_d}W_M$. Defina $w$ como o máximo entre $-Y_M$ e todas as razões $P_d/(1-\delta^{n_d})$. Para cada idade elegível vale $P_d+\delta^{n_d}w\le w$. Alguma ação atinge a igualdade, incluindo a possibilidade de encerrar. O operador máximo é uma contração de módulo no máximo $\delta$, pois $n_d\ge1$. Portanto o valor é único, ainda que as ações possam empatar. Se $X<-Y_M$, então $B<-Y_M\le0$. Caso contrário, $B=X$. Isso justifica testar o sinal de $X$ para iniciar a partir do estoque vazio.

## Exemplo conferido

**Tabela 1. Valores presentes de repetir cada idade de abertura no exemplo hipotético.** A primeira idade sempre custa 8. A linha inicial reproduz a nota e as demais variam apenas as duas últimas transferências.

| Transferências nas idades 1 e 2 | Idade 0 | Idade 1 | Idade 2 | Decisão com estoque vazio |
|---|---:|---:|---:|---|
| 2 e 1 | −22/7 | 6 | 8 | Renovar a cada período |
| 3 e 3 | −22/7 | 14/3 | 4 | Renovar a cada dois períodos |
| 7 e 7 | −22/7 | −2/3 | −4 | Manter fechado |
| 27/4 e 27/4 | −22/7 | −1/3 | −7/2 | Manter fechado |

No último caso, encerrar na primeira expiração deixa uma perda residual de 1/2. Renovar rende −1/3 e domina encerrar. O resultado desaparece se a fiscalização também perder todo o valor assim que expirar a demanda externa. Com $Y_M=0$, os limiares estritos de início e de renovação coincidem.

## Alcance, recomendações e formalização

- **Críticos.** Nenhum erro de solução identificado sob as condições acima.
- **Médios.** A fiscalização empresarial é uma microfundamentação proposta. Para atribuir a política de abertura à autocracia, seria necessário explicar como os incentivos de fiscalização ou o valor da discricionariedade diferem sob democracia. A firma também poderia internalizar efeitos sobre outras gerações caso detivesse várias delas.
- **Menores.** A nota já explicita quem conhece $r(d)$, o momento da observação de $z$ e a ausência de consequências futuras da revogação. A afirmação de persistência fica restrita à região de parâmetros que a sustenta.
- **Lean.** A álgebra das razões e a comparação de custos de espera são candidatas de baixa complexidade. Uma prova completa da redução de calendários arbitrários a ciclos exige formalizar o estoque, as estratégias e as somas descontadas. Nenhuma verificação em Lean foi executada.

# Auditoria independente de M5

**Parecer analítico favorável às versões finais identificadas na tabela 3.** Sob as hipóteses declaradas, as estratégias de Markov e as respostas dos demais jogadores sustentam um equilíbrio perfeito em subjogos nos exemplos logarítmicos. A política ótima depende da competitividade da versão atual e da exposição informacional herdada. No caso de duas rodadas, a cada publicação corresponde uma retenção enquanto a alternativa externa permanece forte. A análise distingue o subjogo corrente, reconstruído antes da leitura de M5, da auditoria posterior da solução dinâmica.

## Parecer parcial em 15/12/2026 — subjogo de uma safra

**A abertura rende aproximadamente 0,058964 ao governante antes do custo informacional se muda a alternativa externa de 4 para 10.** Se o comprador já dispõe da alternativa de 10 e a abertura da nova safra não a melhora, o efeito corrente antes de M4 é aproximadamente −1,32062. Uma nova publicação pode ainda ter valor futuro. A conclusão sobre o calendário depende do problema dinâmico.

Reconstrução à mão a partir das notas canônicas de M1 a M4, antes de consultar a solução de M5. Não usei o relatório numérico nem executei scripts nesta etapa. Assumi agentes privados distintos por safra, sem direitos sobre receitas das demais, e as mesmas primitivas de caixa para cada safra. O recebimento diferido da safra já está em valor presente. Os incentivos correntes das autoridades estrangeiras pressupõem que elas não alterem suas oportunidades futuras com as decisões no subjogo de hoje.

**Tabela 1. Fontes para a reconstrução, com SHA-256.**

| Arquivo | SHA-256 |
|---|---|
| model/ia_china_m1_m2_financiamento.md | d9b1df54c0c4009d47e1c4bb23d0a3f3db0e9845481ae2c2199c0e6871baa5b0 |
| model/ia_china_m3_coercao.md | eeb963a7acf507d96bda0a1e7ca5d4c0e965573226c41d29097c1dd8e51ae967 |
| model/ia_china_m4_controle.md | a4d8529f69e03d53de0f391fc23bcb1a55a73ae27932c61709d67070fd8ce3e7 |

### Comércio e diplomacia

Após qualquer compra, o preço já pago é irrecuperável. Washington suspende se o importador recusa, pois ganha 1 em vez de zero. O governo importador aceita qualquer exigência até $u=16-b$, inclusive. A melhor exigência é $x=\min\{9,u\}$, pois em ambos os casos o acordo rende mais que uma suspensão. Sem compra, não há pressão por essa licença.

A empresa compradora suporta $\alpha=1/4$ da concessão, com disputa de probabilidade $1/2$. Compra se $p\le u-x/8$, inclusive. O vendedor maximiza sua receita cobrando exatamente esse limite. Um preço maior perde a venda e um preço menor reduz o caixa. Os lucros comerciais são positivos e, como o caixa externo é zero e o teto é 14, financiam integralmente o investimento americano $A$. A concessão esperada $Y=x/2$ é integral para a diplomacia.

**Tabela 2. Resultados por alternativa disponível ao comprador após a decisão da safra.**

| $b$ | $u$ | $x$ | $Y$ | Preço | $A$ |
|---:|---:|---:|---:|---:|---:|
| 4 | 12 | 9 | 4,5 | 10,875 | 8,875 |
| 10 | 6 | 6 | 3 | 5,25 | 3,25 |

### Participação e financiamento

Com caixa $w$, investir $I$ rende $w-I+2I=w+I$. Assim $J(w)=\min\{14,w\}$ e $P(w)=w+J(w)$. Recusar deixa os pesos da nova safra fechados sem apoio nem segunda oferta, com $P(8)=16$. Não retira cópias antigas. A firma aceita todo contrato fechado com $s\ge0$ e aceita abrir se $P(3+s)+4\ge16$, isto é, $s\ge3$. A igualdade implementa a abertura pelo desempate. O piso continua 3 mesmo se uma cópia herdada garantir $b=10$, desde que a perda privada da publicação em outros mercados seja a mesma.

Para uma política fixa, se a transferência adicional não altera a continuação, o governo maximiza $\ln J(W_j+s)-s^2/9$ com o piso de participação. Antes do teto, a raiz satisfaz $s(W_j+s)=4,5$. A derivada cai estritamente e, depois do teto, só cresce o custo. Portanto $s_F=(\sqrt{82}-8)/2\simeq0,527693$ e $s_O=3$, pois a raiz aberta $(\sqrt{27}-3)/2$ fica abaixo do piso. Os investimentos chineses são $N_F=8+s_F$ e $N_O=6$. Induzir recusa reproduz o fechamento sem apoio, estritamente inferior ao fechamento financiado se ambos têm a mesma continuação.

### Ganho corrente e alcance do equilíbrio

Sejam $B_{\rm ext}$ o ganho de elevar a alternativa de 4 a 10 e $K$ a perda associada ao financiamento chinês de uma publicação. Nas unidades de utilidade de M3,

$$
B_{\rm ext}=\ln(8{,}875/3{,}25)+(4{,}5-3)/4,\qquad
K=\ln[(8+s_F)/6]+(9-s_F^2)/9.
$$

Assim, $B_{\rm ext}-K\simeq0,058964$ quando só a abertura oferece 10. Se ambas as políticas oferecem 10, o termo comercial e diplomático cancela e resta $-K$. Com o canal de M4 deduz-se ainda a perda **incremental** do titular frente à informação já acessível, incorporando eventual custo de restrição. Se a abertura não altera a informação nem exige restrição, essa parcela é zero.

As respostas acima especificam a conduta após ofertas e preços fora do caminho de equilíbrio. Para concluir que há equilíbrio perfeito em subjogos, é preciso verificar a melhor resposta do governante em cada estado, incluindo as continuações após recusa e desvios. Se a transferência puder mudar a qualidade futura disponível ao comprador, ou se uma autoridade estrangeira puder influenciar sua continuação pela negociação atual, será preciso reotimizar a decisão correspondente. Uma firma por safra resolve a apropriação privada dos fluxos futuros, mas não garante a separabilidade do problema do governo.

## Auditoria analítica da recursão em 15/12/2026

Após a reconstrução independente, li o contrato e a solução. A presente conferência é algébrica e usa contas manuais aproximadas. Não executei simulações, testes de código ou verificação formal. As conclusões numéricas referem-se à logarítmica, aos parâmetros declarados e à sequência de movimentos do contrato.

**Tabela 3. Versões finais examinadas na revisão dinâmica e na comparação numérica, com SHA-256.**

| Arquivo | SHA-256 |
|---|---|
| model/ia_china_m5_contrato.md | 0893c49700ba9b4233ee1e047dc7edf160608ad8344e74575625d69519102eeb |
| model/ia_china_m5_dinamica.md | 472aa2b367298825ce36a8bb6fcf36377b112500b6eaa091a476a895a1aa9c01 |
| quality_reports/2026-12-15_china-m5-resultados.md | 7940f358db1fc1595342d9cd852cfe78dc39e5f3a1e2d91b0a5c888492b30102 |

A leitura inicial foi feita nas versões de prefixos 906145cf e 0de5d30a. Nas versões finais, o preço mínimo 2 garante caixa não negativo mesmo em uma venda fora do caminho. A edição corrente pode herdar a capacidade anterior no caso de treino omitido ou mal sucedido. O teto inicial das cópias herdadas vale nos dois exemplos. A regra para histórias excepcionais verifica a utilidade da cópia diretamente, e a solução com chegada conhecida do hardware inclui a data.

### Normalização e desvios

O nível de referência subtrai o retorno de uma rodada fechada com alternativa fraca e gasto estático, mesmo quando esse contrafactual não está disponível devido a uma cópia anterior. Se $W$ é o valor líquido desse referencial, ainda com perda informacional, a relação é $V=W+zc/(1-\delta)$. Substituir $z'=\max\{z,o\}$ na equação de $W$ gera a cobrança única $(1-z)oc/(1-\delta)$ em $V$. A perda física continua em cada rodada após a primeira abertura. O gasto de hoje contrata a posição da próxima geração em valor presente, logo a distância entra uma vez no fluxo e não recebe desconto adicional.

O piso de participação mantém $N\ge6$ e a compra ótima dá $A\ge3,25$. Mesmo depois de investimento privado inadequado, os níveis anteriores estão limitados pelos tetos físicos. Na rodada com respostas privadas ótimas, $g=1,6$ excede $\ln(14/3,25)$ e $\ln(14/6)$ e o hardware não piora. Assim os novos níveis superam os herdados. A comparação corrente, porém, usa os níveis observados. Desvios anteriores podem ter deixado o serviço americano estagnado e uma cópia antiga ainda útil. A idade por si só não a elimina nessa história.

Sem publicação, uma oferta recusada reproduz $(F,0)$. Apoio fechado até $s_F^*$ melhora o fluxo e não reduz o conjunto de opções futuras nos casos resolvidos. Apoio além do teto não melhora o treino. Os agentes de uma safra não lucram ao alterar o estado futuro por desvios. Resta verificar o máximo do governante, inclusive com transferências que excedam o ótimo estático. A redução a ações finitas e o desconto garantem que os valores limitados que satisfazem Bellman dominam também planos de desvio com várias ações. O teste de uma fase não substitui essa verificação.

### Tolerância de 2,9

Uma cópia herdada fica a pelo menos $3+1,6+\ln(3,25/14)>2,9$ após treino americano normal. Uma versão corrente apta permite as mesmas retenções de uma inapta. Ao publicar, a apta eleva o fluxo e reduz $A$, portanto facilita atingir $n=Ae^{0,1}/H_t$ na próxima data. Indução no horizonte e passagem ao limite dão monotonicidade do valor na aptidão. Para cada política, abaixo do ótimo de fluxo aumentar o gasto até ele não prejudica a continuação. Acima dele, a única possível melhora vem de atingir $n$ pela primeira vez. Se $n>14$, a segunda ação é inviável. Em história excepcional, calcula-se primeiro $b$ sob cada política com os níveis observados, depois se usa o mesmo teste para a próxima data.

Com $H=1$, a retenção para preparar custa $s_P=8,875e^{0,1}-8\simeq1,8084$, com perda de oportunidade $E\simeq0,1925$. Publicar uma geração apta mantém a aptidão com $s_O=3$. Publicar uma inapta não melhora $b$. Reter pelo mesmo gasto preserva pelo menos o investimento e permite adiar a exposição informacional. Em termos de $V$, essa última comparação exige contabilizar a cobrança inicial, pois o estado com publicação prévia é mais valioso na normalização. Em termos de $W$, basta comparar os fluxos domésticos até a primeira publicação efetivamente útil.

Para $a_z=G-(1-z)c$, publicar quando apta rende $a_z/(1-\delta)$. A melhor retenção vale o maior entre $\delta V(0,z)$ e $-E+\delta V(1,z)$. Se $a_z>0$, ambas as retenções valem menos que publicar no estado apto. Caso contrário, a retenção sem preparo rende zero. No estado inapto o preparo exige $\delta a_z>(1-\delta)E$. Na igualdade o menor gasto vence. Com $z=0$, os limites de $\sigma$ são aproximadamente 0,197 para publicar uma apta e 0,125 para prepará-la a partir de uma inapta. Com $z=1$, as duas desigualdades são satisfeitas. Com $H_t=0,5$ e alternativa fraca, $n>19$ torna o preparo impossível. Para mudança conhecida em $T$, a solução da cauda estacionária se estende para trás pela recursão com data. A primeira publicação partindo de uma inapta pode ocorrer em $T+1$.

Se $H=0,5$ para sempre, publicar uma apta pelo piso não preserva a aptidão. A transferência necessária para preservá-la é $6,5e^{0,1}-3\simeq4,184$. A perda de fluxo frente ao piso é aproximadamente 0,765, acima de $\delta G\simeq0,053$. Com $z=1$, substituir o valor candidato $G$ na escolha entre essa transferência e o piso confirma que o piso é melhor. Com $z=0$ desconta-se ainda $c/(1-\delta)$ de ambas as publicações. É ótimo abandonar a aptidão sem publicar se $G\le c/(1-\delta)$. Nos três valores de $\sigma$ da tabela inicial, nesse cenário de hardware baixo só há publicação no estado apto com cópia herdada.

### Tolerância de 4

A diferença corrente máxima após respostas privadas ótimas é $3+\ln(8,875/6)<4$. A pior diferença uma rodada após publicação é $3+1,6+\ln(3,25/6)\simeq3,987<4$. Duas rodadas depois, o limite inferior é $3+3,2+\ln(3,25/14)>4$. Essas desigualdades sustentam a duração no domínio normal e mostram por que elevar a transferência não estende a vida útil. Se a geração atual for excepcional, a sobrevivência de sua cópia na data seguinte depende de $C_t$ e do treino americano, já determinado por $b$. O subsídio chinês continua sem efeito sobre essa sobrevivência.

Com cópia anterior, a renovação rende $G+\delta V_1=V_0$ nos dois estados. Esperar sem cópia útil rende $\delta V_0<V_0$, enquanto esperar com cópia útil rende $B_{\rm ext}+\delta V_0=V_1>V_0$, pois $V_1-V_0=K/(1+\delta)$. Logo nem a antecipação nem o atraso melhoram a política. A partir do estoque vazio, o equivalente por período é $(G+\delta B_{\rm ext})/(1+\delta)\simeq0,685$. Como $c\le0,3$, todos os valores permitidos de $\sigma$ levam à primeira publicação neste segundo exemplo. A distância pública oscila porque a cópia envelhece e a fronteira americana avança. A capacidade privada chinesa pode avançar mesmo quando a versão pública fica inalterada.

### Margem política

A comparação entre renovar e iniciar depende da parcela persistente da perda informacional. Com tolerância de 2,9 e $H=1$, a extensão cobra $\chi c/(1-\delta)$ uma vez e $(1-\chi)c$ em toda divulgação, inclusive a primeira. Isso pressupõe persistência de uma fração fixa por rodada, sem depreciação adicional. Uma safra apta com cópia anterior vale $\max\{0,[G-(1-\chi)c]/(1-\delta)\}$. A partir do estoque vazio, quando renovar compensa, subtrair a cobrança de estreia deixa $(G-c)/(1-\delta)$ antes de comparar com zero. Renovação sem início exige $(1-\chi)c<G\le c$ a aptidão igual. O empate final favorece a retenção. Com $\sigma=1$, a fração preservada precisa exceder $1-G/0,3\simeq0,80345$. Para $\chi=0$, a distinção desaparece.

O titular permanece no poder no problema resolvido. A fórmula de preferência eleitoral de M4 é uma comparação separada. Na base com persistência integral, mantidos os demais parâmetros, o efeito da primeira divulgação nessa fórmula é $0,3\sigma(1-p)(R+S)$ e o efeito de novas divulgações pelo mesmo canal é zero.

### Confronto com o relatório numérico

Conferi as expressões, decisões, transições e ordens de grandeza das quatro tabelas [do relatório](2026-12-15_china-m5-resultados.md). As pequenas diferenças de arredondamento nas contas manuais não alteram os sinais. Não reproduzi os resíduos de Bellman informados pelo script.

- **Tabela 1.** $B_{\rm ext}\simeq1,37958$, $K\simeq1,32062$ e $G\simeq0,05896$. Os limiares de hardware são $8,875e^{0,1}/14\simeq0,701$ para a viabilidade e $8,875e^{0,1}/N_F\simeq1,150$ para dispensar gasto adicional.
- **Tabela 2.** A ordem é $(r,z)$. As linhas com $\sigma=0,10$, $0,18$ e 1 reproduzem a tabela inicial da nota. Em $00$, o valor de preparar na primeira linha é aproximadamente $-0,1925+9(0,058964-0,03)=0,0682$. Nas outras duas linhas, o valor de preparar é negativo e o titular retém sem preparar. Em $01$, o valor é aproximadamente 0,3382 nos três casos. Em $10$, os valores são aproximadamente 0,2896, 0,0496 e zero. Em $11$, todos valem aproximadamente 0,5896. A opção de preparar no empate perde para a transferência menor.
- **Tabela 3.** A ordem muda para $(z,k)$. $V_0\simeq6,8452$ e $V_1\simeq7,5403$. No estado vazio, descontar $3\sigma$ de $V_0$ dá 6,5452, 6,3052 e 3,8452. Todas as trajetórias entram em $11$, passam a $10$ e retornam a $11$.
- **Tabela 4.** No ciclo, a distância logo após renovar é aproximadamente 2,0353. Uma rodada depois a pública é 3,6353 e a interna é 2,3869. Antes da renovação seguinte a pública chega a 5,2353. Os incrementos públicos são de 1,6 enquanto a cópia não muda.

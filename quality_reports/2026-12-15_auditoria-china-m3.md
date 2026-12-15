# Auditoria independente de M3 sobre coerção e abertura

**Veredicto em 15/12/2026.** A solução por indução retroativa, as duas proposições, os exemplos, a variante de incidência parcial e a Tabela 2 conferem sob as hipóteses declaradas. A condição decisiva para usar a fórmula da variante é verificar a venda nas duas políticas com a incidência efetiva do custo. No exemplo, essa condição equivale a \(\alpha\rho\le2/3\). O corte e a concessão realizada têm consequências diferentes para a China.

Nota examinada integralmente, `model/ia_china_m3_coercao.md`, 139 linhas. SHA-256 obtido por `shasum -a 256` na versão auditada, `924e13cb22ccf3d30bcecadebb5f04853fb2082f53c0c2f8738c0c23ed43e5d4`. Conferência manual de álgebra, incentivos, desvios, empates, limites e aritmética. Sem simulação, prova em Lean ou validação empírica.

## 1. Estratégias e desvios

O conceito adequado é equilíbrio perfeito em subjogos. Há informação completa e uma disputa aleatória após a compra. O preço e o custo de produção são irrecuperáveis nesse ponto. A firma e o governo americanos têm objetivos distintos.

**Decisão de corte e proposta política, linhas 28–51.** Após recusa, Washington compara \(\theta\) com zero. Se \(\theta\le0\), mantém o acesso, inclusive no empate. O importador rejeita qualquer exigência positiva, aceita zero e Washington prefere o acordo a zero. Se \(0<\theta<X\), a ameaça é crível. O comprador compara \(v-p-x\) com \(b_j-p\), de modo que cede exatamente até \(u_j=v-b_j\). A melhor proposta aceita é \(q_j=\min\{X,u_j\}\).

- Para \(q_j\ge\theta\), Washington prefere pedir \(q_j\), inclusive na igualdade. Se \(q_j=X\), uma recusa induzida por exigência maior é inviável.
- Para \(q_j<\theta\), vale \(q_j=u_j<X\). Qualquer proposta em \((u_j,X]\) provoca recusa e corte, com o mesmo retorno \(\theta\). Há multiplicidade de propostas, com desfecho econômico determinado.

Com ameaça crível, a perda do importador na disputa é sempre \(m_j=q_j\). Em caso de corte, a concessão efetiva é \(y_j=0\). Como teste adversarial, mantendo os demais valores do exemplo e trocando \(\theta\) por 7, ocorre acordo por 9 em \(F\) e corte em \(O\) na disputa. Com \(\rho=1/2\) ambas as vendas ainda se realizam, aos preços 7,5 e 3. A concessão esperada cai de 4,5 para zero enquanto a probabilidade de corte sobe de zero para 1/2. Isso confirma o limite da Proposição 2.

**Oferta comercial, linhas 53–61.** O importador compra se \(v-p-\rho m_j\ge b_j\). Como \(0\le m_j\le u_j\), o limite de preço \(\hat p_j=u_j-\rho m_j\) é não negativo. Um preço menor reduz o lucro de uma venda. Um preço maior resulta em ausência de venda. Assim há compra se e somente se \(\hat p_j\ge c\), com o desempate estipulado. Se \(\hat p_j<c\), a firma pode deixar de ofertar ou fazer proposta rejeitada. O resultado em ambos os casos é lucro incremental zero, investimento \(J(L)\) e nenhuma pressão por essa licença.

Com venda e acordo, \(p_j+C_j=u_j\). Com venda e corte na disputa, \(p_j+\rho u_j=u_j\) e \(C_j=0\). O importador unitário recebe \(b_j\) em expectativa nas duas situações. A firma financia investimento com o preço recebido líquido do custo. Subtrair novamente a concessão desse lucro duplicaria a perda. A China pode valorar a concessão diretamente e também a posição tecnológica, pois são argumentos distintos da sua utilidade. O lucro americano perdido não é somado outra vez.

**Contrato chinês, linhas 63–83.** A política corrente fixa \(b_j\), \(A_j\) e \(C_j\) independentemente de \(s\). Depois de uma recusa, o valor privado é \(P(W)\). No exemplo, \(P(8)=16\) e \(P(3+s)+4=10+2s\) até \(s=11\). A menor oferta aberta aceita é 3 e a fechada é zero. Uma proposta rejeitada replica o contrato fechado sem apoio. Não há nova rodada.

A parte da utilidade pública que depende de \(s\) é \(HJ(W_j+s)-s^2/(2\kappa)\). A inclinação é \(H-s/\kappa\) antes da saturação e \(-s/\kappa\) depois. A concavidade estrita e a restrição de participação confirmam o ótimo da linha 74. A subtração dos dois valores dá \((A_F-A_O)-K+\lambda(C_F-C_O)\), com empate em favor de \(F\). O custo relativo \(K\) é não negativo, pois o contrato fechado pode reproduzir qualquer transferência aberta com caixa chinês pelo menos igual.

## 2. Proposições e limites

Na Proposição 1, vendas e acordos nas duas políticas e \(L+\pi_j\le\bar I\) dão

\[
A_F-A_O=(b_O-b_F)-\rho(q_F-q_O),\qquad
C_F-C_O=\rho(q_F-q_O).
\]

Logo a inclinação de \(\Delta U\) em \(\rho\) é \((\lambda-1)(q_F-q_O)\) enquanto essas condições permanecerem válidas. O limiar 1 usa a normalização da produtividade americana. Com \(X\le u_O\) e ameaça crível, ambas as concessões são \(X\) na disputa, desde que ocorram as vendas. Com saturação do investimento nas duas políticas, o termo financeiro é zero. Se \(\rho=0\) ou \(\theta\le0\), o desfecho comercial e a decisão chinesa reproduzem M2.

Na Proposição 2, para ameaça crível o limite de preço tem inclinação \(1-\rho\) abaixo de \(X\) e 1 acima, como função de \(u\). Isso inclui \(\rho=1\). Logo \(z_F\ge z_O\). A concessão condicional \(q\,\mathbf1\{q\ge\theta\}\) é não decrescente em \(u\), o que confirma \(C_F\ge C_O\). Sem credibilidade, ambas são zero.

## 3. Conferência dos exemplos

**Tabela 1. Reconstrução manual das quatro colunas da nota.** Preços, custos e investimentos em unidades monetárias. A distância é a qualidade americana menos a chinesa.

| Resultado | Sem risco, F | Sem risco, O | Risco de 1/2, F | Risco de 1/2, O |
|---|---:|---:|---:|---:|
| Vantagem de uso | 12 | 6 | 12 | 6 |
| Concessão esperada | 0 | 0 | 4,5 | 3 |
| Preço americano | 12 | 6 | 7,5 | 3 |
| Investimento americano | 10 | 4 | 5,5 | 1 |
| Investimento chinês | 12,5 | 7,5 | 12,5 | 7,5 |
| Distância | 0,5 | −0,5 | −4 | −3,5 |

Em todas as colunas, \(s^*=4{,}5\), custo fiscal \(2{,}25\) e \(K=5\). Em \(\rho=1/2\), a abertura sacrifica 0,5 ponto de posição e evita 1,5 unidade de concessão esperada. Logo \(\Delta U=-1/2+3\lambda/2\). Para \(\lambda=1/4\), \(U_F=5/8\) e \(U_O=1/2\). Para \(\lambda=1/2\), a diferença é \(1/4\). Na igualdade \(\lambda=1/3\), vence \(F\).

### Incidência parcial do custo político

Nas linhas 105–112, \(0<\theta\le q_O\) garante acordos em ambas as disputas condicionais. A autoridade compara a perda integral do serviço com o custo integral da concessão e aceita \(q_j\). O pagador privado internaliza somente a parcela \(\alpha\). Há venda se e somente se

\[
u_j-\alpha\rho q_j\ge c.
\]

No exemplo, \(12-9\alpha\rho\ge3>2\) garante venda em \(F\), mas em \(O\) exige-se \(6-6\alpha\rho\ge2\), isto é, \(\alpha\rho\le2/3\). Para \(\alpha=1,\rho=1\) não há venda em \(O\). Para \(\alpha=1/2,\rho=1\) ela ocorre. Dentro da região de venda e investimento abaixo do teto,

\[
p_j+\alpha C_j=u_j,\qquad
\Delta U=b_O-b_F-K+(\lambda-\alpha)\rho(q_F-q_O).
\]

A concessão efetiva continua integral. A identidade \(p_j+C_j=u_j\) do comprador unitário exige \(\alpha=1\) ou concessão esperada nula. O pagador privado recebe \(b_j\) em expectativa e o conjunto doméstico recebe \(b_j-(1-\alpha)\rho q_j\). Uma autoridade com poder de veto inicial e esse objetivo integral rejeitaria esse preço quando o custo externo for positivo. A hipótese de ausência de veto é relevante.

Para \(\rho=1/2,\lambda=1/4\), há duas vendas para todo \(\alpha\in[0,1]\), sem saturação. Resulta \(\Delta U=11/8-3\alpha/2\), com valores \(1{,}375\) em zero e \(-0{,}125\) em um. Abre-se para \(\alpha<11/12\), com fechamento no empate. Se a venda aberta se torna inviável, deve-se recalcular o lucro e zerar a concessão sob \(O\).

### Risco e saída comercial

Com comprador unitário e \(\lambda=1/4\), o lucro sob \(F\) é \(10-9\rho\ge1\). Sob \(O\) é \([4-6\rho]_+\), com venda em \(2/3\) inclusive. Os valores condicionais são

\[
U_F=-11/4+27\rho/4,\qquad
U_O=\begin{cases}
-7/4+9\rho/2,&\rho\le2/3,\\
9/4,&\rho>2/3.
\end{cases}
\]

Portanto, a diferença é \(1-9\rho/4\) no primeiro ramo e \(5-27\rho/4\) no segundo. As raízes são \(4/9\) e \(20/27\), respectivamente.

**Tabela 2. Conferência do fornecedor e da política chinesa em equilíbrio.**

| Risco | Política | Fornecedor | Concessão esperada | Distância |
|---|---|---|---:|---:|
| \([0,4/9)\) | Abre | Americano | \(6\rho\) | \(-1/2-6\rho\) |
| \([4/9,2/3]\) | Fecha | Americano | \(9\rho\) | \(1/2-9\rho\) |
| \((2/3,20/27)\) | Abre | Alternativa chinesa | 0 | \(-9/2\) |
| \([20/27,1]\) | Fecha | Americano | \(9\rho\) | \(1/2-9\rho\) |

Em \(2/3\) o lucro aberto é zero, mas uma venda ainda gera concessão esperada de 4. A vantagem de abrir é \(-1/2\) nesse ponto e tende a \(1/2\) pela direita. O valor de \(O\) salta uma unidade, o máximo entre as políticas salta meia unidade e o lucro permanece contínuo. Nos dois outros cortes, os valores públicos coincidem, mas a política selecionada muda. O desempate comercial fixa a inclusão de \(2/3\) na região de fechamento.

## 4. Ressalvas

**Críticas e médias.** Nenhuma falha de solução sob as regras declaradas. O modelo verifica um canal de pressão específico. O benefício \(\theta\) de interromper uma atividade e o dano \(\lambda\) da concessão são primitivas. A possibilidade de executar a alternativa após suspensão, a ausência de reembolso e a ausência de receita chinesa marginal pela substituição são essenciais para essas contas.

**Menores.** A expressão “financiamento condicionado à abertura” na linha 3 pode sugerir que somente a política aberta recebe apoio. A linha 30 explicita que a China também pode contratar apoio ao fechamento desde o início. Na variante, escrever a desigualdade de venda acima tornaria o domínio da fórmula mais imediato. As conclusões dizem respeito à preferência pública entre políticas industriais e à incidência da pressão externa. Não identificam uma preferência de regime.

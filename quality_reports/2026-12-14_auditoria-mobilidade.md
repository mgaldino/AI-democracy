# Auditoria independente de acesso revogável à IA e preferências de regime

**Veredicto em 14/12/2026.** As duas notas passam na auditoria analítica. A solução por indução retroativa, os limiares, os saltos e as contas da extensão estão corretos sob as regras declaradas. Com uma só alíquota, o apoio cresce apenas no salto. Com alíquotas por atividade e retirada independente, o apoio pode crescer em um intervalo aberto sem ocorrer democratização.

Examinei os dois arquivos abaixo, identificados por `shasum -a 256`. As referências de linha dizem respeito a essas versões. Conferência algébrica e aritmética manual, sem simulações, validação empírica ou execução em Lean.

- `model/ia_mobilidade_preferencias.md`, 83 linhas, SHA-256 `5c90e5229fd919c9ccfb78a21b187e3fbca0f9446ace2d71005b8995e0013e38`.
- `model/ia_mobilidade_margem_continua.md`, 42 linhas, SHA-256 `1dfa9d5342c0871e5390a2d0126add45c8e692e8a50e2649e920d55a7fcb442f`.

## Conferência do jogo sequencial

O conceito adequado é equilíbrio perfeito em subjogos, com informação completa, escolhas observáveis e desempates estipulados. As decisões são sequenciais, com um contínuo de alíquotas. O critério de verificação é a ausência de desvios lucrativos em cada história, inclusive na democracia contrafactual.

| Condição | Resultado da conferência |
|---|---|
| Contrato, compromisso fiscal e incidência (linhas 27–36) | Aprovada como hipótese. A retenção reduz o recebimento bruto e o fornecedor evita o custo ao sair. |
| Participação após cada imposto | Aprovada. Para \(a>0\), o lucro incremental é \(aF(m-t)\). O fornecedor atende em \(t=m\). |
| Escolha fiscal da maioria | Aprovada. Na base separada, todo aumento de \(z\) eleva a receita se a base for positiva. Na base conjunta, o melhor imposto que conserva o serviço é \(m\). O melhor que provoca saída é \(h\) se \(\lambda K>0\). |
| Seleção e unicidade | O caminho econômico é determinado pelos desempates. Há alíquotas indiferentes sobre bases vazias. Em \(a=0\) inexiste escolha de atendimento. |
| Regime | Sob \(A\), impostos zero maximizam a renda disponível da elite quando ela não recebe a arrecadação. Sob \(D\), a maioria maximiza a sua receita. Em igualdade de rendas a elite escolhe \(D\). |

Na democracia, subtrair a receita com saída da receita máxima com atendimento dá

\[
R_{\rm atende}-R_{\rm sai}=a(pU+mF)-(h-p)K,\qquad
p=\lambda m+(1-\lambda)h.
\]

O coeficiente de \(a\) é positivo. Para \(\lambda>0\), a diferença se anula em \(a^*=(h-p)K/(pU+mF)>0\). A maioria preserva o serviço na igualdade. Para \(\lambda=0\), toda intensidade positiva leva a atendimento. A opção de saída rende \(hK\) com qualquer \(t>m\) nesse caso.

Sob \(A\) a elite recebe \(K+aU-c\). Sob \(D\) recebe \((1-h)K\) sem serviço e \((1-p)(K+aU)\) com serviço. Portanto, antes do limiar, inclusive em zero quando \(\lambda>0\), a vantagem de \(D\) é \(c-hK-aU\). Desde o limiar é \(c-p(K+aU)\). As inclinações interiores são \(-U\) e \(-pU\). A descontinuidade positiva, medida contra o limite à esquerda, é

\[
(h-p)K+(1-p)a^*U=a^*(U+mF).
\]

No próprio limiar o ganho de apoio em relação a zero é somente \(ma^*F\). O apoio supera o inicial em \([a^*,a^+)\), onde \(a^+=(h-p)K/(pU)\). Em \(a^+\) retorna ao nível inicial. Com \(\lambda=0\) os dois cortes coincidem em zero e o ganho desaparece.

O critério para escolher \(D\) em cada ramo é o da linha 69, restrito ao respectivo domínio. Uma passagem de \(A\) imediatamente antes do salto para \(D\) no salto exige

\[
p(K+a^*U)\le c<hK+a^*U.
\]

O limite superior é estrito porque, se houver igualdade, a elite já prefere \(D\) à esquerda. O custo adicional \(q\) para derrubar uma democracia vigente muda o critério para \(\Delta_e<-q\), como indicado. Essa regra sozinha não determina a volta a eleições partindo de \(A\).

## Tabela 1. Reconstrução manual das rendas e das escolhas do importador

Com \(\lambda=1\), \(p=m=0{,}3\), a receita com atendimento é \(12+24a\). A receita alternativa é 24. A vantagem democrática é \(-2-60a\) antes de \(1/2\) e \(10-18a\) desde \(1/2\). As unidades de renda são as da nota.

| \(a\) | Receita máxima em \(D\) | \(V_e(D)\) | \(V_e(A)\) | \(\Delta_e\) | Regime escolhido e atendimento |
|---:|---:|---:|---:|---:|---|
| 0 | 24 | 16 | 18 | −2 | A, sem IA |
| 0,4 | 24 | 16 | 42 | −26 | A, atende |
| 0,5 | 24 | 49 | 48 | 1 | D, atende |
| 0,6 | 26,4 | 53,2 | 54 | −0,8 | A, atende |
| 1 | 36 | 70 | 78 | −8 | A, atende |

O salto é 33, de um limite à esquerda de −32 para 1. O ganho diante de zero no próprio salto é 3. Há democracia em \([1/2,5/9]\), inclusive no empate da elite. Já o apoio supera o inicial em \([1/2,2/3)\). Em \(a=0{,}4\), a saída em \(D\) disciplina a comparação de regimes embora o atendimento ocorra em equilíbrio sob \(A\).

## Contrafactuais e país produtor

**Renda potencial constante.** Com renda tradicional \(K-aU\), a diferença de receitas é \(a(hU+mF)-(h-p)K\). O novo corte \(\tilde a=(h-p)K/(hU+mF)\) é inferior a \(K/U\). A vantagem passa de \(c-hK-(1-h)aU\) para \(c-pK\), com salto \(\tilde a(U+mF)>0\) se \(\lambda>0\). O exercício mantém constante a renda potencial doméstica com serviço. A renda após saída cai e a base estrangeira continua crescendo. Trata-se de uma comparação de composição com renda potencial doméstica fixa.

**Bases separáveis.** Com \(\lambda=0\) o ganho relativo a zero é \(-haU\) na expansão e zero na composição. Agrupar apenas renda nova e pagamento externo faz a preservação render \(ma(U+F)\) a mais que a saída na expansão. Tributar apenas o lucro líquido do fornecedor deixa ganho positivo de atender até em \(h<1\).

**Residência.** Com \(x=K+\Pi\), o valor para a elite produtora é \(\max\{(1-h)x,x-c\}\), estritamente crescente em \(x\). Mesmo se o fornecedor antecipar a escolha política doméstica, o sinal do seu ganho de participar é preservado quando internaliza essa renda e o custo político. Sob \(D\) importadora, \(\Pi=0\) por saída ou extração integral da margem. Sob \(A\), \(\Pi=a(F-f)\). Mantido o regime importador, as derivadas da vantagem democrática do produtor são zero e \(-h(F-f)\), respectivamente.

Na passagem externa de \(A\) para \(D\), a vantagem do produtor sobe \(ha(F-f)\). Na volta, cai pelo mesmo valor avaliado no novo ponto de troca. No exemplo são +1,8 em \(1/2\) e −2 no limite à direita de \(5/9\). Em \(0{,}6\), \(\Pi=3{,}6\), a vantagem do produtor passa de −2 para −4,16 e a do usuário de −2 para −0,8 em relação a zero. Ambas as elites escolhem \(A\) nesse ponto. Como \(c<hK\), o produtor escolhe \(A\) em todo o exemplo. Uma troca de regime no produtor induzida por essa diferença de lucros exigiria \(hK\le c<h[K+a(F-f)]\) para a intensidade comparada.

## Extensão com atividades heterogêneas

**Desvios e seleção, linhas 9–27.** A extensão mantém o mesmo proprietário e uma só escolha de regime. Com alíquota livre por atividade, receitas aditivas e serviços separáveis, a maximização ponto a ponto também maximiza a integral. Qualquer desvio estritamente pior sobre um conjunto de massa positiva reduz a receita total. Políticas que diferem apenas em conjuntos de medida zero têm o mesmo valor agregado. A regra de preservar no empate seleciona o atendimento no corte. A comparação \(ma(U+F)\ge(h-m)K\) confirma \(x(a)=ba\).

**Derivada, linhas 23–38.** Defina \(M(x)=\int_0^x K\,dG(K)\). Somando as rendas e cobrando o custo político uma única vez, obtenho

\[
\Delta_e=c-hE[K]-aU+(h-m)M(ba)+(1-m)aU G(ba).
\]

Como \(M'(x)=xg(x)\) onde há densidade contínua, o ganho de fronteira é \(b g(ba)[(h-m)ba+(1-m)aU]=b g(ba)a(U+mF)\). O termo remanescente é \(-U[1-(1-m)G(ba)]<0\). Esse cálculo confirma o critério necessário e suficiente da nota. Uma massa pontual no corte poderia gerar um salto e está fora das condições de derivação.

**Exemplo manual.** Com distribuição uniforme em \([32,48]\), \(E[K]=40\), \(b=80\) e \(g=1/16\) no interior do suporte. A massa que preserva é \(5a-2\) no intervalo central. Em \(a=1/2\), o ganho no corte é 33 e a derivada é \(5\cdot33-39=126\). A expressão completa é

\[
\Delta_e(a)=
\begin{cases}
-2-60a,&0\le a<0{,}4,\\
270a^2-144a-11{,}6,&0{,}4\le a\le0{,}6,\\
10-18a,&a>0{,}6.
\end{cases}
\]

As rendas relativas são −26, −16,1 e −0,8 em 0,4, 0,5 e 0,6. A derivada interior é \(540a-144\), estritamente positiva. Em 0,4 as derivadas laterais são −60 e 72. Em 0,6 são 180 e −18. O máximo global é −0,8. A elite escolhe \(A\) em todo o domínio, mesmo onde \(\Delta_e\) supera o valor sem IA, isto é, em \(((4+2\sqrt{6})/15,2/3)\).

**Contrafactual, linhas 40–42.** Se \(m\) e a alíquota são comuns, qualquer corte pelo fornecedor ocorre simultaneamente. A média de \(K\) entra linearmente em ambas as receitas. O corte é \(E[K]/b=1/2\), restaurando a solução da primeira nota. Logo, a variação de \(K\) requer a possibilidade de políticas diferenciadas entre atividades para gerar o resultado contínuo nesse ambiente.

## Problemas e sugestões

### Críticos

Nenhum erro de solução sob as regras escritas.

### Médios

Nenhum pendente. A linha 29 da nota principal resolve os dois riscos de interpretação. A lei impõe a alíquota única no lote e as cotas são fixas diante do imposto para cada escala. A fração estrangeira \(aF/[\lambda K+a(\lambda U+F)]\) pode variar com \(a\), como exige a contabilidade. A existência concreta dessa regra fiscal permanece uma hipótese ilustrativa. Poder distinguir transações antigas das novas para fins de tributação eliminaria o alívio sobre a renda antiga.

### Menores

- Explicitar \(\lambda=1\) no exemplo e o domínio \(0\le t,z\le h\). A aceitação do fornecedor com lucro zero é decisiva. Sem esse desempate, quando preservar domina estritamente, a maioria poderia apenas aproximar \(m\) por baixo e o máximo poderia deixar de existir.
- Nas linhas 77–83, explicitar a ordem entre decisão de atendimento e escolha política na residência, a incidência sobre o lucro após retenção externa e a invariância do custo político a essa escolha de atendimento. No exercício de substituição integral de renda antiga, restringir \(\Pi\le K\) se a renda antiga remanescente tiver de ser não negativa.
- Na extensão, linhas 9 e 17, explicitar que a maioria distingue lotes entre atividades e pode fixar alíquotas separadas, com uma só alíquota dentro de cada lote, sem custo ou restrição conjunta. O contraste com o imposto uniforme depende desse desenho.

## Viabilidade em Lean

A álgebra das receitas, os limiares, a identidade do salto, os sinais e a tabela racional são diretamente formalizáveis com desigualdades, eliminação de denominadores positivos e aritmética exata. A otimização sobre dois intervalos de alíquotas exige explicitar os domínios e os desempates, com dificuldade intermediária. Na extensão, a derivada do exemplo polinomial é simples. Derivar a expressão integral geral exige hipóteses de integrabilidade e o teorema fundamental do cálculo. Uma prova de perfeição em subjogos requer representar estratégias em todas as histórias. A plausibilidade da instituição fiscal permanece uma questão substantiva.

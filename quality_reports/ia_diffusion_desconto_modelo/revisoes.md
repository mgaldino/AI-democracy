---
geometry: margin=2.35cm
papersize: a4
fontsize: 11pt
header-includes:
  - \usepackage{mathpazo,amsmath,amssymb}
  - \setlength{\emergencystretch}{2em}
  - \setlength{\parindent}{0pt}
  - \setlength{\parskip}{6pt}
---

\noindent\small AI DIFFUSION \hfill 31 de dezembro de 2026 \par\normalsize

# Notação do modelo

**Minha recomendação é usar $\mathrm C$ para *closed* e $\mathrm O$ para *open*.** O artigo já associa $F$ aos pesos fechados, mas a letra não remete a *closed* em inglês. O texto não documenta a origem de $F$. A leitura bilíngue é plausível. O leitor precisa memorizar uma convenção dispensável.

A auditoria independente com *formal-model-writing* avaliou a apresentação, a notação e a ordem das definições (D2 a D4). Deu **7/10 à notação**. As trocas sugeridas nesta página e na próxima aguardam decisão de Manoel. O artigo mantém os símbolos anteriores e usa $\iota$ para a nova taxa.

## Uma troca pequena ou uma revisão conjunta

**Intervenção pequena.** Usar índices retos $\mathrm C,\mathrm O$ e escrever o custo de publicação como $C_{\rm pub}$. A regra de Pequim passa a ser
$$
v(A_{\mathrm C}-A_{\mathrm O})>C_{\rm pub}.
$$
A vantagem é manter a letra de custo. A desvantagem é que a mesma letra ainda aparece com dois significados na linha decisiva do jogo.

**Revisão conjunta, preferível.** Reservar $K=(1+\phi)R$ para o custo de publicação. Isso exige liberar o atual $K_j$, a média eleitoral no extremo sem exigências. Renomear os dois extremos pelo comportamento de Washington resolve um segundo problema. O teste de pagamento e a condição para existir um par com dissuasão completa ficam
$$
v(A_{\mathrm C}-A_{\mathrm O})>K,
\qquad
\mu_{\mathrm C}^{\rm all}\leq\mu\leq\mu_{\mathrm O}^{\rm none}.
$$

## Por que evitar “limite inferior” e “limite superior”

$L_j$ é o valor de $M_j$ na participação sob exigência obrigatória. $K_j$ é o valor na participação com serviço seguro. **A ordem é econômica e pode inverter.** Na economia da Tabela 1, as duas ordens aparecem na mesma figura.

\begin{center}
\textbf{Tabela 1.} Médias eleitorais nos extremos da curva da Figura 3\\[5pt]
\begin{tabular}{lccc}
\hline
Regime & $L_j\ \to\ \mu_j^{\rm all}$ & $K_j\ \to\ \mu_j^{\rm none}$ & Ordem\\
\hline
Pesos fechados & 0,631320 & 0,610005 & $L_F>K_F$\\
Pesos abertos & 0,699856 & 0,709576 & $L_O<K_O$\\
\hline
\end{tabular}
\end{center}

Os nomes propostos descrevem quem exige alinhamento na ponta relevante. Barras inferiores e superiores sugeririam uma ordenação que o modelo não impõe. Os extremos globais da curva ainda precisam ser calculados.

\newpage

# O que mais dificulta a leitura

**1. Participação obrigatória e taxa de desconto.** Logo após P3, $r_F$ designa a participação fechada de um par específico com dissuasão completa. Em P4(b), $r_j$ é a participação única sob exigência obrigatória. A primeira comparação admite a discussão de um par antes da hipótese de unicidade. Usaria $n_F$ e $a_F(n_F)$ nessa comparação. Em P4(b) introduziria $n_j^{\rm all}$, liberando $r$ para a taxa. A fórmula de escolha passaria a ser
$$
n_j=B_j-h f_r(q_j),\qquad f_r(q)=\frac{q}{2+r-q}.
$$
Evitaria $n_j^-$ para a participação obrigatória. Ele já designa o menor equilíbrio sob discricionariedade, que pode ser diferente.

**2. Incentivo efetivo e incentivo necessário.** $\pi_j(n;\mu)$ é a frequência de exigências que os incentivos de Washington produzem. $w_j(n)$ é a frequência que sustentaria a previsão de vendas $n$. Usaria $\pi_j^{\rm req}(n)$ para a segunda. Em equilíbrio elas coincidem. Fora dele, confundi-las leva a atribuir à política efetiva o alinhamento de uma frequência hipotética. A versão entregue explicita essa distinção entre $J_F$ e $A_F$ e define $\alpha_O$ no primeiro uso, mantendo os símbolos.

**3. Regras de decisão em P3.** Em A.4, $u,w,n_O$ são três previsões de vendas com pesos abertos. Usaria $n_{\mathrm O}^{\mathrm P},n_{\mathrm O}^{\mathrm S},n_{\mathrm O}^{\mathrm D}$, na ordem da regra anterior, da função fechada e da discricionariedade. A mesma base fechada entra em todas as comparações. O paralelismo com $A^P,A^S,A^D$ facilita conferir a prova. Evita ainda a proximidade de $w$ com $w_j$ em P4.

**4. Símbolos locais.** Em A.4, reservaria $x$ para o tipo da firma e usaria $\kappa_1=\kappa_2=\kappa$ para a redução comum de preços. Em A.5, $[n_{\rm lo},n_{\rm hi}]$ distingue os limites do intervalo da perda por cliente $\ell$. Evitaria os vários usos locais de $k$ para uma razão em A.2, uma regra em A.4 e $2+\iota$ em A.5. São ajustes de segunda ordem.

## O que manter

- $p$ condiciona a suspensão ao fracasso. $Q_j$ condiciona o risco à exigência. $q_j$ é o risco antes da eleição. Fundir as três probabilidades apagaria etapas do jogo.
- $R_A=A_F-A_O$ mede perda de alinhamento, enquanto $\Delta n=n_O-n_F$ mede ganho de clientes. Renomear a primeira diferença para $\Delta A$ sem ajustar o sinal induziria erro.
- $X_j^-,X_j^+$ são os extremos atingidos do resultado $X$. O maior alinhamento pode ocorrer em outra participação que a maior base de clientes.

Se aprovada, a troca precisa alcançar corpo, apêndice, legendas, gráficos, cabeçalhos das tabelas e documentação de reprodução. O teste é a invariância dos resultados econômicos e das decisões em cada continuação.

\newpage

# Parecer adversarial após a integração

**Veredito final favorável.** O revisor independente com *devils-advocate* conferiu P1 a P4, o corolário, A.1 a A.7 e as saídas numéricas. Identificou uma igualdade incorreta e ressalvas de domínio e interpretação. Uma segunda leitura confirmou as correções. A execução dos programas e a inspeção visual foram verificações separadas.

## O que exigiu correção

**A.5.** Havia restado $q=2t/(h+t)$ na prova sobre a massa eleitoral. Com $t=B_F-n$ e $k=2+\iota$, a inversão certa é $q=kt/(h+t)$. A diferença mínima de risco exigida para compensar a vantagem chinesa passa a ser $khd/[(h+t)(h+t-d)]$. As linhas seguintes e o cálculo do exemplo já usavam o fator correto.

**A.2 e A.4.** No exemplo de exceções, a borda fechada é $0{,}32-0{,}20/1{,}10$. A perda ali excede $0{,}0623$. Na construção geral, com taxa alta, $0{,}49$ pode ficar fora do intervalo admissível. Nesse caso a própria borda garante $r_F>0{,}49$. Só é preciso avaliar o resíduo em $0{,}49$ quando esse ponto é viável.

**A.7 e aplicação.** Contando apenas a renovação, a indiferença algébrica de Washington cai para $0{,}62212$, abaixo de $L_F$. Washington rejeitaria a abertura em todo par com dissuasão completa nessa comparação. O risco mínimo de 54,78% no teste de expansão é o risco comum sob pesos fechados. A crença de uma seguradora só serve para inferir esse risco de mercado se for compartilhada e correta.

## O que resistiu à revisão

- **P1 e P2.** A condição sobre as exceções em P1 e a comparação a base fixa em P2 mantêm seus papéis. Expandir em um par, de 80% a 83%, ainda admite ausência de mudança de decisão nas duas bases. A comparação entre máximos vai de 84% a 83%.
- **P3 e corolário.** Para cada taxa finita há um conjunto relativamente aberto de mercados com as seis comparações estritas, considerando todas as continuações admissíveis e a mesma base fechada entre regras. Os mercados podem mudar com a taxa. Com $d>0$ fixo, $h\le(1+\iota)d$ impede expansão. O corolário agrega clientes com pesos e conta o custo de publicação uma vez.
- **P4.** A ordenação atinge o menor e o maior equilíbrio. A inversão inclui raízes interiores, tangências e pontas. Uma igualdade no teste global de dissuasão para todos os pares só serve se o extremo for atingido unicamente na ponta correta. Não se escolheu equilíbrio.
- **Ilustrações.** A.4 testa as duas regras impostas. A.7 certifica apenas regra anterior e discricionariedade para $\mu\in[0{,}635,0{,}650]$ e $C/v\in[0{,}12,0{,}23]$. A recalibração a 10% preserva os contrastes. Comparar versões não isola o efeito causal da taxa.

A cronologia, a tabela de testes e a análise descritiva dos países continuam válidas. Descontar os governos, impor limites de crédito ou financiar cada fornecedor a uma taxa própria exigiria outras hipóteses.

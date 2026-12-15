# Auditoria independente de M4 sobre fiscalização doméstica

**Veredicto de 15/12/2026.** A solução proposta passa na conferência analítica. Os incentivos, as probabilidades, as três tabelas e os limiares da seção 6 conferem. A oportunidade de fiscalização pode elevar e depois reduzir a perda do governo. Para que isso mude a política duas vezes, o ganho externo precisa estar em uma faixa específica e a restrição doméstica precisa ser suficientemente cara. Na variante com heterogeneidade, o mesmo ganho externo de um ponto leva à abertura em todo o domínio.

Nota auditada integralmente, `model/ia_china_m4_controle.md`, 180 linhas. SHA-256 obtido por `shasum -a 256`, `abf48e884f0c2e035aa80ba67f0c5aa5c3684479e3b28913d84595674d6f5800`. Conferência manual de melhores respostas, crenças, limites, empates e cálculos. Sem simulação, prova em Lean ou validação empírica.

## 1. Continuação internacional e Tabela 2

O governo importador decide depois do pagamento da licença e leva em conta a perda integral do serviço. Com \(\theta>0\), a ameaça é crível e uma exigência até \(u_j=v-b_j\) é aceita. Washington pede \(q_j=\min\{X,u_j\}\) se \(q_j\ge\theta\), inclusive na igualdade. Se \(q_j<\theta<X\), induz recusa e corta. Se \(\theta\le0\), mantém o acesso e não consegue concessão positiva. Esses incentivos sobrevivem à separação entre comprador e autoridade diplomática, dada a impossibilidade de veto inicial.

Quem decide a compra suporta \(\alpha q_j\) no acordo e perde \(u_j\) integralmente no corte. A maior oferta aceita é \(p_j=u_j-\rho m^E_j\). Exigir mais elimina a compra. Exigir menos diminui a receita. Se \(p_j<c\), a venda é inviável. Na igualdade, ocorre venda por hipótese. A concessão esperada é integral quando há acordo e venda. Com corte ou ausência de venda, é zero. A expressão simplificada de \(G\) exige venda, acordo crível e investimento americano sem truncamento nas duas políticas.

No exemplo, \(q_F=9,q_O=6\), ambos superiores a \(\theta=1\). Para todo \(\alpha\in[0,1]\) com \(\rho=1/2\), \(p_F=12-9\alpha/2\ge7{,}5\) e \(p_O=6-3\alpha\ge3\). Ambos excedem o custo 2. Os lucros máximos são 10 e 4, inferiores ao teto 14. Assim, pode-se variar \(\alpha\) em todo o intervalo da nota.

**Tabela A. Reconstrução da Tabela 2 da nota para \(\alpha=1/4\).** As distâncias medem qualidade americana menos chinesa. As utilidades públicas anteriores à fiscalização incluem a despesa de financiamento e o dano diplomático.

| Grandeza | Fechamento | Abertura |
|---|---:|---:|
| Preço da licença | 87/8 | 21/4 |
| Concessão esperada | 9/2 | 3 |
| Investimento americano | 71/8 | 13/4 |
| Transferência chinesa | 9/2 | 9/2 |
| Investimento chinês | 25/2 | 15/2 |
| Distância | −5/8 | −5/4 |
| Utilidade pública antes da fiscalização | −11/4 | −7/4 |

A firma chinesa aceita abrir desde \(s=3\) porque \(2(3+s)+4\ge16\) no intervalo relevante. A recusa restaura o fechamento sem apoio. A oferta fechada inicial continua disponível. Em cada política, o ganho marginal de 1 antes do teto iguala \(s/4{,}5\) em \(s=4{,}5\). O custo fiscal é \(9/4\) nas duas. A etapa local e as receitas estrangeiras independem de \(s\), logo inexiste incentivo para mudar o subsídio. O contrato aberto sacrifica cinco unidades de investimento chinês. A diferença tecnológica líquida favorece abrir em \(5/8\) e o dano diplomático evitado acrescenta \(3/8\). Assim \(G=1\).

Variando a incidência, \(G=6-5+(1/4-\alpha)3/2=11/8-3\alpha/2\). A parcela privada do custo afeta a disposição de pagar. O governo chinês considera a concessão integral ponderada por \(\lambda\). Descontá-la mais uma vez do lucro americano duplicaria seu efeito.

## 2. Crenças, desvios e Tabela 1

Depois de cada capacidade pública \(\eta\), resolvi o jogo local como uma continuação própria. A autoridade conhece \(\eta\), mas desconhece os sorteios da associação. A associação observa acesso e custo, independentes da ação local. A crença condicional de irregularidade é \(\mu\) quase certamente quando há acesso. Se \(\eta=0\), uma crença após acesso impossível não altera o resultado.

Verificar rende \(\mu-z\) em expectativa e abster-se rende zero. O desempate inclui \(z=\mu\), evento sem massa. Uma autoridade que desvia toma o corte da associação como dado, pois sua ação não é observada. A probabilidade de prova se cometer a irregularidade é \(\eta\mu\), e seu retorno esperado é \(g-(g+f)\eta\mu\).

- Em \(\mu=0\), o desvio rende \(g>0\). Logo a conduta regular certa é inconsistente.
- Para \(0\le\eta<\tau=g/(g+f)\), a irregularidade é estritamente ótima mesmo na verificação máxima. Em \(\eta=\tau\), a autoridade é indiferente com \(\mu=1\). Uma mistura com \(\mu<1\) tornaria a irregularidade estritamente superior.
- Para \(\eta>\tau\), favorecer com certeza daria retorno negativo. A mistura exige \(\eta\mu=\tau\), logo \(\mu=\tau/\eta\). A associação verifica uma fração \(\tau\) de todos os casos. A prova exige também irregularidade, portanto sua frequência é \(\eta\mu^2=\tau^2/\eta\).

As probabilidades estão determinadas em cada continuação. A perda é \(D\mu+(R-D)\eta\mu^2\). Abaixo do limiar, a inclinação é \(R-D\). Acima, é \(-\tau[D+(R-D)\tau]/\eta^2<0\), pois a expressão entre colchetes é uma média de perdas positivas. Em \(\tau\), os níveis coincidem e as derivadas devem ser lidas como laterais. Se \(R>D\), há máximo estrito em \(\tau\). Se \(R=D\), a primeira parte é plana. Se \(R<D\), a perda é estritamente decrescente.

**Tabela B. Reconstrução da Tabela 1 da nota.** As frequências são por oportunidade de favorecimento. A última coluna compara a publicação sem restrição com o fechamento. No exemplo, esse é o controle ótimo condicional à publicação para \(\gamma=7\).

| Capacidade | Irregularidade | Verificação | Prova pública | Perda central | Ganho de abrir |
|---|---:|---:|---:|---:|---:|
| 1/5, fechada | 1 | 1/5 | 1/5 | 11/5 | Referência |
| 3/10 | 1 | 3/10 | 3/10 | 14/5 | 2/5 |
| 1/2 | 1 | 1/2 | 1/2 | 4 | −4/5 |
| 4/5 | 5/8 | 1/2 | 5/16 | 5/2 | 7/10 |
| 1 | 1/2 | 1/2 | 1/4 | 2 | 6/5 |

Em \(y=1/2\), a publicação da tabela é contrafactual. Para \(\gamma=7\), o governo escolhe o fechamento e observa provas em 20% dos casos. A comparação de 50% para 31,25% de provas ao aumentar \(y\) de 0,5 para 0,8 condiciona à publicação em ambos os ambientes, como a nota reconhece.

## 3. Controle doméstico e Tabela 3

Com abertura, o centro minimiza \(\mathcal L(\eta)+\gamma(y-\eta)\). A função é afim de inclinação \(R-D-\gamma\) abaixo de \(\tau\) e estritamente decrescente acima. Assim, um dos extremos do intervalo viável minimiza o custo. Se \(\gamma=R-D\ge0\) e \(y\le\tau\), todo o intervalo empata. A preferência pela menor restrição seleciona \(y\), inclusive quando só os dois extremos empatam. Se \(y=\eta_F\), não há margem para restringir.

O custo adicional mínimo é \(\min\{\mathcal L(y)-\mathcal L(\eta_F),\gamma(y-\eta_F)\}\). O primeiro termo pode ser negativo. Em empate com \(G\), o governo fecha. Uma oferta recusada não melhora o melhor programa fechado. O argumento requer que a capacidade seja pública antes da ação local e que a restrição não prejudique a venda externa nem consuma um orçamento comum com o investimento.

Para \(G>0,R>D,\eta_F<\tau\), o fechamento exige simultaneamente \(\mathcal L(y)\ge T=\mathcal L(\eta_F)+G\) e \(\gamma(y-\eta_F)\ge G\). A condição \(\mathcal L(1)<T<\mathcal L(\tau)\) garante dois cruzamentos interiores sem controle. Se \(T=\mathcal L(\tau)\), pode sobrar apenas o empate no máximo. Se \(T=\mathcal L(1)\), o extremo direito fecha em empate sem controle. Com as desigualdades estritas e \(\gamma>0\), o fechamento ocorre entre \(\max\{\eta_F+G/(R-D),\eta_F+G/\gamma\}\) e \(y_2=\tau\mathcal L(\tau)/T\), inclusive, se o intervalo existir. A largura é positiva exatamente para \(\gamma>G/(y_2-\eta_F)\). Com \(\gamma=0\), abrir sempre vence quando \(G>0\).

No exemplo, \(\tau=1/2\), \(\mathcal L=1+6\eta\) até o limiar e \(2/\eta\) depois. Assim \(T=16/5\), \(y_1=11/30\), \(y_2=5/8\) e \(\gamma_{\rm crit}=40/17\).

**Tabela C. Conferência da Tabela 3 da nota.** Intervalos de capacidade potencial em que o governo fecha. Nos demais pontos abre.

| Custo unitário | Fechamento |
|---|---|
| 7 | \([11/30,5/8]\) |
| 3 | \([8/15,5/8]\) |
| \(40/17\) | \(\{5/8\}\) |
| \(0\le\gamma<40/17\) | Conjunto vazio |

Em \(y=1/2\), a exposição custa \(4-11/5=1{,}8\) a mais que a base. Restringir ao piso custa \(0{,}3\gamma\). Com \(\gamma=7\), o menor custo é 1,8 e o governo fecha. Com \(\gamma=3\), custa 0,9 e o governo abre restringindo o uso doméstico, por uma margem de 0,1. Em \(\alpha=1/2\), \(G=5/8\) e a margem vira \(-11/40\), levando ao fechamento.

## 4. Robustez da seção 6

Com tipo privado uniforme \(t\), o ganho líquido de favorecer é \(t(1-\eta\mu)-(1-t)\eta\mu=t-\eta\mu\). A regra de corte produz \(\mu=1-\eta\mu\), única solução \(\mu=1/(1+\eta)\). O tipo indiferente tem massa zero. Como a prova ocorre com probabilidade \(\eta/(1+\eta)^2\), a perda e sua derivada são

\[
\mathcal L(\eta)=\frac{D+R\eta}{(1+\eta)^2},\qquad
\mathcal L'(\eta)=\frac{R-2D-R\eta}{(1+\eta)^3}.
\]

Um máximo interior estrito ocorre exatamente quando \(R>2D\), em \(1-2D/R\). Com \(D=1,R=7\), a segunda derivada é \((14\eta-22)/(1+\eta)^4<0\) no domínio. A maior derivada em \([1/5,1]\) é \(25/12\) no piso, menor que 7. Por isso o custo total sob abertura decresce estritamente com a capacidade e o governo nunca restringe.

A perda no piso é \(5/3\), no máximo \(49/24\) em \(5/7\), e na ponta direita 2. O maior acréscimo é \(3/8\) e o acréscimo final é \(1/3\). Com \(G=1\), o centro abre sempre. Com \(\alpha=41/60\), \(G=11/8-41/40=7/20\). O fechamento exige

\[
\frac{1+7y}{(1+y)^2}\ge\frac53+\frac7{20}=\frac{121}{60}
\quad\Longleftrightarrow\quad
121y^2-178y+61\le0.
\]

As duas raízes são \((89\pm6\sqrt{15})/121\), interiores a \([1/5,1]\), com fechamento em ambas. A heterogeneidade preserva a possibilidade de duas mudanças de política, mas altera os parâmetros que as sustentam.

## 5. Ressalvas

**Críticas e médias.** Nenhuma falha de solução sob as regras declaradas. A obrigatoriedade de corrigir e punir após prova pública é essencial, sobretudo quando \(R>D\). Se o centro pudesse suprimir a prova, a associação teria outro incentivo. A separação entre recursos para restringir o acesso e financiar investimento também sustenta a aplicação direta do contrato de M2.

**Derivadas no limiar.** A linha 113 da versão final explicita corretamente a continuidade da perda e as derivadas laterais em \(\tau\). Nenhuma correção pendente.

**Alcance.** A análise compara escolhas do governo central sob distintas capacidades potenciais. Não identifica uma preferência de regime nem um processo temporal de retirada das cópias já publicadas.

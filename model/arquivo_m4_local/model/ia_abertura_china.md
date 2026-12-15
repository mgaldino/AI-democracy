# Quando vale a pena abrir mais uma geração de IA?

Uma autocracia pode financiar a abertura de pesos indefinidamente e conservar uma defasagem constante em relação à fronteira fechada americana. A alternativa relevante é liberar um modelo mais recente e aproveitar por vários períodos os pesos já publicados. A escolha depende de quanto custa antecipar a abertura e de quem ganha capacidade de fiscalizar o governo. China e Estados Unidos designam produtores hipotéticos. A preferência das elites pelo regime é outra variável, a ser determinada separadamente.

## Exemplo à mão

A fronteira avança uma geração por período. A China consegue reproduzi-la, mas o mercado externo aceita modelos até duas gerações atrás. O governo chinês recebe 6 por período de presença nesse mercado e desconta o futuro por \(1/2\). Pesos abertos de idades 0, 1, 2 e 3 impõem, respectivamente, perdas políticas de 4, 2, 1 e \(1/2\). Depois, a perda desaparece. Abrir nas idades 0, 1 e 2 custa ao Tesouro 8, 2 e 1.

**Tabela 1. Valor para o governo de repetir cada calendário a partir da primeira publicação.** Os valores são hipotéticos, em unidades de utilidade do governo. A idade é medida em gerações atrás da fronteira.

| Idade ao abrir | Idades em uso até renovar | Valor líquido do ciclo | Valor presente da repetição |
|---|---|---|---|
| 0 | 0, 1, 2 | \(2+4/2+5/4-8=-11/4\) | \(-22/7\) |
| 1 | 1, 2 | \(4+5/2-2=9/2\) | \(6\) |
| 2 | 2 | \(5-1=4\) | \(8\) |

O governo abre toda geração com duas de atraso. Se os dois últimos custos fiscais passam a 3, abrir na idade 1 a cada dois períodos rende \(14/3\), contra 4 na idade 2. Se ambos passam a 7, o governo prefere manter o estoque vazio. A derivação abaixo permite também calendários irregulares.

## Firma, governo e controle político

O horizonte é infinito. Em \(t=0,1,\ldots\), a geração americana \(t\) é fechada. A China dispõe das gerações de idade \(d\geq\ell\), onde \(\ell\geq0\) é seu atraso técnico exógeno. As idades e os limites de idade são inteiros. Há gerações anteriores a zero. O governo autoriza a divulgação e pode oferecer uma transferência condicional, sem compromisso com publicações futuras. A firma aceita ou recusa. Os pesos divulgados permanecem disponíveis. A idade \(i\) do melhor modelo aberto herdado cai para \(d<i\) se houver publicação e aumenta uma unidade entre períodos. Sem estoque, \(i=\infty\). Só o melhor modelo importa para cada uso.

Cada geração tem uma firma titular. Ao publicar, ela sacrifica uma renda de exclusividade líquida da receita complementar. Seja \(r(d)\geq0\) essa perda em valor presente, conhecida pelo governo e pela firma, fracamente decrescente na idade e separável entre gerações. Manter os pesos fechados dá ganho incremental zero. Com oferta \(s\), publicar rende \(s-r(d)\). A oferta mínima é \(s=r(d)\) se a firma aceita no empate. Recusar para negociar depois rende zero adicional sob a mesma regra futura. Assim, basta autorizar quando \(r(d)=0\). Com recusa no empate e transferências contínuas, esse custo é um ínfimo. Uma oferta estritamente maior implementa a abertura, mas não há menor oferta aceita nesse caso.

Por que importa perder o controle dos pesos? Em cada período, uma coalizão empresarial doméstica pode verificar localmente um relatório oficial. Uma falha ocorre com probabilidade \(p\). Com prova, a coalizão consegue revogar uma concessão discricionária do governante, ganha \(b\) e lhe retira renda política \(L\). A revogação só afeta o período corrente. Verificar custa \(k(i)+z\), com \(k\) crescente e \(z\) um custo privado independente com distribuição contínua \(F\). A coalizão observa \(z\) e decide se fiscaliza antes de saber se houve falha. A execução local dispensa a cooperação do governo. Supõe-se que a via fechada não permita a verificação confidencial. A coalizão verifica quando \(z\leq pb-k(i)\), indiferente na igualdade. A perda esperada do governante é

\[
c(i)=pL F(pb-k(i)).
\]

Ela decresce com a idade e vale zero sem pesos. O exemplo admite \(pL=4\), \(pb=1\), \(z\) uniforme em \([0,1]\) e \(k=(0,1/2,3/4,7/8,1,\ldots)\). O incentivo político deriva da discricionariedade que o governante deseja preservar. Sua intensidade relativa entre regimes permanece em aberto.

## Quando renovar

A demanda externa é dada. Enquanto a idade em uso for no máximo \(H\), o governo recebe \(G>0\) por período pela influência que atribui à adoção externa. O fluxo líquido é \(G\mathbf 1\{i\le H\}-c(i)\), descontado por \(0<\delta<1\), com custo fiscal adicional \(r(d)\) na publicação. Se \(\ell>H\), fechar é ótimo. Considere \(\ell\le H\).

**Desvios.** Publicar fora da faixa de demanda só pode elevar custos. Enquanto o estoque herdado ainda atende à demanda, adiar toda divulgação até ele expirar conserva a presença externa e reduz fracamente a fiscalização. Na expiração, basta divulgar a geração mais recente que teria sido liberada nesse intervalo, agora mais velha e fracamente mais barata, se ainda útil. Dali em diante o estoque relevante coincide. Se ela já perdeu utilidade externa, mantê-la fechada economiza também o custo político. Isso elimina qualquer vantagem de antecipar, inclusive mediante várias publicações.

Seja \(M=H+1\) a idade na expiração. Abrir na idade \(d\in\{\ell,\ldots,H\}\) compra \(n_d=M-d\) períodos de demanda e devolve o governo ao mesmo estado \(M\). Defina

\[
P_d=-r(d)+\sum_{j=0}^{n_d-1}\delta^j[G-c(d+j)],\qquad
X=\max_d\frac{P_d}{1-\delta^{n_d}},\qquad
Y_i=\sum_{j\ge0}\delta^j c(i+j).
\]

Em qualquer estado expirado \(i\ge M\), seja \(B\) o valor de abrir imediatamente com a melhor continuação. Esperar \(m\) períodos rende

\[
T_i(m)=-\sum_{j=0}^{m-1}\delta^j c(i+j)+\delta^m B.
\]

O incremento ao esperar mais um período é \(\delta^m[-c(i+m)-(1-\delta)B]\). O termo entre colchetes é não decrescente. Logo, um máximo está em abrir já ou nunca mais abrir. Uma espera finita positiva também maximiza apenas se todos os incrementos forem nulos. Portanto,

\[
W_M=\max\{-Y_M,\ \max_d(P_d+\delta^{n_d}W_M)\}
    =\max\{-Y_M,X\},\qquad
B=\max_d(P_d+\delta^{n_d}W_M).
\]

A segunda igualdade para o valor do governo \(W_M\) segue substituindo o maior valor entre fechar e repetir cada ciclo. Nenhuma mistura de calendários melhora esse máximo. De qualquer estoque expirado, \(W_i=\max\{-Y_i,B\}\). A igualdade permite ambas as ações. Havendo renovação em \(M\), qualquer idade que maximize a razão em \(X\) é ótima, inclusive alternar entre idades empatadas. Entre calendários sem antecipação, a defasagem constante exige \(d=H\) em toda renovação, pois só então \(n_d=1\). Com custos nulos, antecipações indiferentes também podem ocorrer.

Do estoque vazio, abre-se se \(X>0\), fecha-se se \(X<0\) e há indiferença se \(X=0\). Com \(-Y_M<X<0\), renova-se uma abertura herdada que jamais seria iniciada. No exemplo, trocar os dois últimos custos por \(27/4\) dá \(X=-1/3>-1/2=-Y_M\). O fechamento deixa disponíveis pesos que ainda permitem fiscalização.

## O que transmitir ao modelo de preferência por regime

Num ciclo iniciado em \(t_0\), a idade pública em \(t_0+j\) é \(i_j=d+j\), para \(0\le j<n_d\). A qualidade é \(q_{t_0+j-i_j}\), onde \(q_v\) cresce com a geração \(v\). No fechamento, a idade aumenta sem limite ou permanece infinita se nunca houve abertura. Para cada país \(h\), importador ou produtor, o preço dos pesos é zero e o custo local de uso é \(\kappa_h(i_j)\), dado externamente, incluindo computação e adaptação. Sem pesos, essa opção custa infinito. A fronteira americana fechada e o acesso privilegiado do produtor à idade \(\ell\) são opções separadas, condicionadas à elegibilidade e ao preço de cada usuário.

Seja \(\Delta_e(a,i)=V_e(D\mid a,i)-V_e(A\mid a,i)\) a preferência da elite \(e\) pela democracia em relação à autocracia. O efeito da intensidade de exposição à IA compara dois valores de \(a\) à mesma idade \(i\) dos pesos. O efeito da idade compara duas idades à mesma intensidade \(a\). Ambas as comparações mantêm fixos a data, os demais fundamentos e as opções fechadas. No importador, transmitem-se qualidade e custo de uso. No produtor, registre também quem ganha com a fiscalização, quem perde a concessão e quem financia a transferência. A decisão de abrir sob autocracia não identifica o contrafactual democrático nem o sinal da mudança marginal em \(\Delta_e\).

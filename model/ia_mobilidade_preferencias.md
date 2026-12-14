# Acesso revogável à IA e preferência das elites por democracia

*Nota teórica para discussão, 14/12/2026. Hipóteses e valores ilustrativos.*

O acesso revogável pode aumentar o apoio da elite usuária à democracia quando a maioria passa a preferir uma alíquota menor para conservar o serviço. O ganho vem de pagar menos imposto também sobre a renda antiga. **Dentro de cada política fiscal, porém, mais IA pode reduzir esse apoio.** A distinção importa para uma hipótese sobre mudanças na margem.

## Exemplo à mão

Uma elite local recebe 40 de renda tradicional. Com o serviço, ganha mais \(60a\) líquidos do preço pago ao fornecedor estrangeiro. A intensidade \(a\ge 0\) mede a escala potencial de uso. O fornecedor recebe \(20a\) e economiza \(14a\) se sair. Uma retenção comum incide sobre as duas rendas locais e o pagamento externo. A maioria pode cobrar até 60%, mas acima de 30% o fornecedor sai. Sob autocracia a elite zera a alíquota e suporta um custo político de 22.

Sem IA, a elite recebe 16 na democracia e 18 na autocracia. Sua vantagem líquida da democracia, \(\Delta_e\), é −2. Para \(a>0\), a maioria pode arrecadar 24 perdendo o serviço ou \(0{,}3(40+80a)\) preservando-o. Na igualdade, preserva. A tabela compara os dois regimes para a mesma intensidade, mesmo quando um deles não seria escolhido.

**Tabela 1. Rendas líquidas da elite usuária em unidades monetárias e política democrática contrafactual.**

| \(a\) | Política da maioria | \(V_e(D)\) | \(V_e(A)\) | \(\Delta_e\) |
|---:|:---|---:|---:|---:|
| 0 | 60%, sem IA | 16 | 18 | −2 |
| 0,4 | 60%, saída | 16 | 42 | −26 |
| 0,5 | 30%, serviço | 49 | 48 | 1 |
| 0,6 | 30%, serviço | 53,2 | 54 | −0,8 |
| 1 | 30%, serviço | 70 | 78 | −8 |

Em \(a=0{,}6\), a elite prefere a autocracia por uma margem menor que sem IA, embora o aumento de \(0{,}5\) para \(0{,}6\) tenha reduzido seu apoio à democracia. São comparações distintas.

## Jogo no país importador

A tecnologia e os contratos são dados. A renda tradicional é \(K>0\). O serviço acrescenta \(aU\) à elite e paga \(aF\) ao fornecedor, com custo evitável \(af\), onde \(U,F>0\) e \(0<f<F\). A saída elimina os dois fluxos adicionais. Não há substituto. Fixamos preços, direitos sobre as receitas, poder político e regras fiscais enquanto variamos \(a\).

**Ligação fiscal proposta.** Uma plataforma liquida pagamentos. Por hipótese, a lei trata parte das transações como um único lote fiscal indivisível e impede alíquotas distintas por categoria dentro dele. A mera dificuldade de identificar pessoas seria insuficiente se o fisco pudesse tributar as categorias separadamente. A plataforma retém o imposto proporcional antes de dividir o saldo por cotas contratuais definidas para cada \(a\). As cotas são fixas diante do imposto, mas as participações agregadas podem variar com \(a\). Assim, cada beneficiário suporta a mesma alíquota \(t\) nesse lote. Ele inclui todo o pagamento estrangeiro e uma fração \(\lambda\in[0,1]\) das rendas domésticas, inclusive as tradicionais. O restante é identificado separadamente e tributável à alíquota \(z\). Só há tributos proporcionais sobre esses dois conjuntos, ambos limitados a \(h<1\).

Essa hipótese exige que parte da renda **preexistente** já circule pelo mesmo sistema de pagamentos. Se apenas os fluxos novos forem indistinguíveis, não haverá alívio sobre a base antiga. O contrato impede repasse posterior do tributo ao comprador. A incidência sobre o recebimento bruto do fornecedor, antes de deduzir \(af\), é essencial para sua saída.

1. A elite aceita eleições ou as restringe. Sob autocracia \(A\), escolhe impostos zero e suporta custo \(c\ge 0\). Sob democracia \(D\), a maioria recebe a arrecadação e escolhe as alíquotas para maximizá-la.
2. O fornecedor decide se atende. A política anunciada vale mesmo após a saída. Em empate o fornecedor atende, a maioria preserva o serviço e a elite aceita eleições. Em bases vazias a alíquota é irrelevante.

Para \(a>0\) o fornecedor atende se \((1-t)F\ge f\). Suponha \(0<m=1-f/F<h\). A maioria escolhe \(z=h\) e compara \(t=m\) com \(t=h\), pois a receita cresce em cada intervalo com base positiva. Defina a carga média doméstica com serviço, \(p=h-\lambda(h-m)\). Preservar o acesso rende \(p(K+aU)+maF\). Perder o acesso rende \(hK\). Logo, a maioria preserva o serviço se e somente se

\[
a\ge a^*=\frac{(h-p)K}{pU+mF}.
\]

Em \(a=0\) não há decisão de atendimento. A maioria tributa a renda tradicional a \(h\). A elite recebe \(V_e(A\mid a)=K+aU-c\). Subtraindo esse valor da renda disponível sob eleições, obtemos

\[
\Delta_e(a)=V_e(D\mid a)-V_e(A\mid a)=
\begin{cases}
c-hK,&a=0,\\
c-hK-aU,&0<a<a^*,\\
c-p(K+aU),&a>0,\ a\ge a^*.
\end{cases}
\]

## Margem, salto e escolha de regime

Antes do limiar, uma unidade extra de exposição beneficia somente a elite sob autocracia. A derivada é \(-U\). Acima do limiar os dois regimes conservam o serviço, mas a democracia tributa a renda adicional. A derivada é \(-pU\). Para \(\lambda>0\), o salto em \(a^*\) vale

\[
(h-p)K+(1-p)a^*U=a^*(U+mF)>0.
\]

A igualdade usa a indiferença fiscal da maioria. Uma vez preservado o serviço, o ganho em relação a \(a=0\) é \((h-p)K-paU\). Portanto, há mais apoio à democracia que sem IA exatamente em

\[
a^*\le a<a^+=\frac{(h-p)K}{pU},\qquad \lambda>0.
\]

O intervalo tem largura positiva porque o fornecedor também paga tributo. No exemplo, vai de \(1/2\) até \(2/3\), excluído o extremo superior.

**Escolha política.** O sinal de \(\Delta_e\) determina o regime somente se a elite for decisiva e puder escolher novamente sem custo de transição. Nesse jogo há democracia se \(\Delta_e\ge0\). Antes do limiar isso exige \(a\le(c-hK)/U\), e depois exige \(a\le(c/p-K)/U\), incluindo o próprio limiar nessa segunda região. No exemplo, a democracia é escolhida em \([1/2,5/9]\). Com um custo adicional \(q>0\) para derrubar uma democracia vigente, a elite só o faria se \(\Delta_e<-q\), mantendo o regime em empate. A preferência pode mudar de sinal sem transição.

## Composição, tributação separada e país produtor

**Renda potencial constante.** Substitua \(K\) por \(K-aU\), com \(0\le a\le K/U\). A renda com serviço continua em \(K\) e a renda após a saída cai. Agora preservar rende \(pK+maF\), contra \(h(K-aU)\). O limiar passa a \((h-p)K/(hU+mF)\). Antes dele, \(\Delta_e=c-hK-(1-h)aU\). A partir dele, \(\Delta_e=c-pK\). O salto sobrevive para \(\lambda>0\). A derivada negativa após o salto dependia do crescimento da renda total.

**Tributação separada.** Se \(\lambda=0\), a maioria cobra \(h\) internamente e \(m\) do fornecedor. O serviço sempre permanece, \(a^*=0\) e o efeito relativo a zero é \(-haU\) com expansão e zero com renda constante. Se só a renda nova estiver agrupada com o pagamento externo, preservar rende \(hK+ma(U+F)\), também eliminando o salto. Se a retenção incidir apenas sobre lucro líquido, \((1-t)a(F-f)>0\) para \(a>0\) e o fornecedor permanece até em \(h\).

**Proprietário nos EUA.** Suponha a mesma riqueza inicial \(K\), o mesmo custo \(c\) e o mesmo teto \(h\). Após a escolha no importador, a elite produtora detém renda imóvel \(K+\Pi\) tributável sobre o lucro líquido na residência. A maioria cobra \(h\). A saída externa continua regida por \(m\), pois \(1-h>0\). O lucro externo é \(\Pi=a(F-f)\) sob autocracia importadora e zero sob democracia, por saída ou retenção máxima. Logo,

\[
\Delta_{\mathrm{prod}}=c-h(K+\Pi).
\]

Com autocracia importadora fixa a derivada é \(-h(F-f)\), com democracia fixa é zero. Uma troca externa pode gerar um salto de \(ha(F-f)\) na passagem de \(A\) para \(D\), ou seu oposto na volta. No exemplo, em \(a=0{,}6\), o importador escolhe \(A\). O apoio da elite usuária sobe 1,2 em relação a zero e o da proprietária cai 2,16. Se a renda externa substituir igual renda imóvel antiga, a base produtora permanece \(K\) e o efeito desaparece. A diferença entre países depende da incidência fiscal e da composição das rendas. A propriedade de um modelo fechado, por si só, não assegura imobilidade tributária na residência.

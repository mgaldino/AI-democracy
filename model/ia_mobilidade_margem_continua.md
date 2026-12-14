# Quando mais IA aumenta o apoio da mesma elite à democracia

*Extensão teórica de [Acesso revogável à IA](ia_mobilidade_preferencias.md), 14/12/2026.*

**A derivada pode ser estritamente positiva em um intervalo aberto.** A condição é que a redução de impostos e a preservação do serviço nas atividades que mudam de política compensem as perdas marginais nas demais. A mesma elite possui todas as atividades e escolhe um único regime.

## Exemplo à mão

Distribua a renda tradicional \(K\) uniformemente entre 32 e 48 em um contínuo de atividades de massa um. A renda média permanece 40. Em cada atividade, o serviço acrescenta \(60a\) à renda local e paga \(20a\) ao fornecedor, com custo evitável \(14a\). Sob eleições a maioria escolhe uma alíquota por atividade, comum aos três fluxos. Arrecada \(0{,}3(K+80a)\) preservando o serviço ou \(0{,}6K\) perdendo-o. Preserva se \(K\le80a\).

Entre \(a=0{,}4\) e \(0{,}6\), a fração das atividades preservadas é \(5a-2\). Em \(a=0{,}5\), metade conserva o serviço. O efeito marginal nas atividades com política inalterada é \((-18-60)/2=-39\). Cada atividade no limiar ganha 33 sob eleições, e a fração preservada cresce à taxa de 5 por unidade de \(a\). A derivada agregada é \(5\times33-39=126\).

Com custo autocrático único de 22, a vantagem das eleições sobe de −26 para −0,8 nesse intervalo. A elite continua preferindo a autocracia. O apoio também permanece abaixo dos −2 sem IA até perto do extremo superior.

## Condição geral

Sejam \(G\) a distribuição fixa de \(K>0\), com média finita e densidade \(g\) contínua no ponto de corte, e \(U,F,f\) os valores unitários do exemplo em notação geral. O fornecedor pode retirar cada serviço separadamente. Atende quando a alíquota não excede \(m=1-f/F\in(0,h)\), onde \(h\) é o teto fiscal. A maioria maximiza arrecadação e preserva em empate. Comparando \(m[K+a(U+F)]\) a \(hK\), preserva para

\[
K\le x(a)=ba,\qquad b=\frac{m(U+F)}{h-m}.
\]

Sob autocracia, impostos são zero e todos os serviços permanecem. A vantagem líquida das eleições para a elite inteira é

\[
\Delta_e(a)=c-\int_0^{x(a)}m(K+aU)\,dG(K)
              -\int_{x(a)}^\infty(hK+aU)\,dG(K).
\]

No corte, a mudança de política melhora essa diferença em \((h-m)x(a)+(1-m)aU=a(U+mF)\). Derivando as integrais com limite móvel,

\[
\Delta'_e(a)=
\underbrace{b\,g(ba)\,a(U+mF)}_{\text{ganho nas atividades que passam a preservar}}
-\underbrace{U[1-G(ba)+mG(ba)]}_{\text{perda com política inalterada}}.
\]

A derivada é positiva exatamente quando o primeiro termo excede o segundo. No exemplo vale \(540a-144>0\) em \((0{,}4,0{,}6)\). Antes desse intervalo vale −60 e depois, −18. Nos extremos as derivadas laterais diferem.

## Se a alíquota for uniforme

Com \(m\) comum, todas as atividades perdem ou preservam o serviço juntas. A maioria compara as mesmas receitas usando \(E[K]\) e preserva a partir de \(a=E[K]/b\), inclusive. No exemplo retorna o salto em \(0{,}5\), com derivadas negativas dos dois lados. Heterogeneidade de renda tradicional sozinha não produz o efeito contínuo.

# Tarefas, competências específicas e escolha do fornecedor

## Estado

Discussão de 18/12/2026. Proposta para decisão do autor. Nenhuma alteração em [ia_diffusion.Rmd](../../ia_diffusion.Rmd#L84). A [nota anterior](../../model/ia_modelo_minimo.tex#L71) postulava os pagamentos e a base fixa. Aqui a firma escolhe em ambas as datas. Uso imediato, comparação anterior já paga, aprendizado pelo uso, substituição gratuita e nenhum terceiro período. Os cálculos abaixo são exemplos sintéticos e derivações manuais, sem estimação ou simulação.

**Resultado.** A demanda e a perda agregada originais podem coexistir se as firmas diferem pelo trabalho inicial e depois enfrentam a mesma vantagem líquida dos EUA, inferior ao ganho de continuar com a tecnologia conhecida em valor absoluto. Com diferenças permanentes, a especificação uniforme mais direta leva a uma demanda diferente e à seleção de quem está exposto. Não se decidiu entre essas hipóteses. Uma margem americana já recebida na primeira data deve entrar no lucro total e na comparação ex ante, mas não na decisão de suspender.

**Retomada.** Ler a [Tabela 1](../../ia_diffusion.Rmd#L45), a [sequência política](../../ia_diffusion.Rmd#L113) e as seções 1–4 abaixo. Primeiro distinguir se o trabalho adicional é um estoque inicial ou uma necessidade recorrente. Depois fixar a margem do primeiro período e verificar a comparação entre governos. Se a heterogeneidade persistir, resolver novamente o ponto fixo político usando a perda dos compradores efetivos. Nenhuma das duas versões autoriza transferir toda a tabela sem conferir os lucros.

## 1. Exemplo da seguradora

O fornecedor chinês C automatiza oito unidades de tarefas e o americano U nove. Trata-se de uma medida contínua de trabalho, com tarefas aninhadas e economia de uma unidade por unidade automatizada. A firma que tem somente oito não ganha com a nona. Cada firma usa um fornecedor por período para o mesmo processo. O preço adicional americano é 0,436 em cada data. A seguradora tem 8,6 unidades no primeiro período e 8,5 no segundo. A vantagem líquida de U sem experiência é 0,164 hoje e 0,064 amanhã. Usar de novo o mesmo fornecedor dá 0,436 adicional na segunda data, por rotinas e competências específicas. Normaliza-se a produção líquida de C sem experiência em zero em cada data.

| Escolha inicial | Hoje | Amanhã com acesso | Amanhã com corte |
|---|---:|---:|---:|
| U | 0,164 | U rende 0,500 contra 0 de C | C rende 0 |
| C | 0 | C rende 0,436 contra 0,064 de U | C rende 0,436 |

O ganho total de começar em U é 0,228 com acesso e −0,272 com corte. Logo, 0,228 − 0,500q. A firma é indiferente a q = 0,456. No corte perde 0,500 em relação a manter U, mas a desvantagem de ter começado em U frente a começar em C é 0,272. A segunda comparação credita a vantagem já realizada. Para uma firma com 8,9 unidades hoje e as mesmas 8,5 amanhã, o ganho sob corte certo é 0,464 − 0,436 = 0,028.

## 2. Escolha em duas datas

Fixe o regime j. Sejam T as tarefas necessárias, U e C as capacidades e P o preço adicional da assinatura americana. A vantagem americana sem experiência em cada data é

$$
g(T)=\min\{T,U\}-\min\{T,C\}-P.
$$

Custos e benefícios comuns se cancelam. Não se cobra para mudar de fornecedor. O ganho h ≥ 0 de repetir o fornecedor é a parte do aprendizado que só é produtiva com ele, igual nos dois sentidos. Pode-se deduzir o aprendizado transferível de todas as opções. As duas datas têm o mesmo peso. O corte exclui U na segunda data para todos. Escreva g₁ e g₂ para os ganhos líquidos sem experiência. Sob acesso, os melhores pagamentos de continuação, para quem começou em U e em C, são respectivamente

$$
V_U=\max\{g_2+h,0\},\qquad V_C=\max\{g_2,h\}.
$$

Sob corte, são 0 e h. Portanto a vantagem de começar em U é

$$
\Delta=g_1+(1-q)\max\{-h,\min\{g_2,h\}\}-qh.
$$

Sem competências específicas, resta g₁. Se |g₂| < h, todos repetem o fornecedor quando têm acesso. Segue

$$
\Delta=g_1+g_2-q(g_2+h).
$$

Nos extremos g₂ = ±h, a fórmula de utilidade continua válida e a contagem de clientes requer desempate. Com corte certo o ganho é sempre g₁ − h. A perda para um cliente americano ao suspender é g₂ + h no caso de permanência, enquanto quem começou em C nada perde. A perda é medida em relação à continuação sem corte.

## 3. Recuperação exata com trabalho inicial heterogêneo

A carteira pendente da firma é T₁ = 9 − x, com x uniforme em [0,1]. O fluxo de novas tarefas é T₂ = 8,5 para todos. A distribuição uniforme de T₁ equivale a tomar uma faixa contínua de uma unidade entre as duas capacidades. Na aplicação a preços, P pode cair ou subir com a política conforme o preço relativo de C. Denote d = 0,5 − P. Para |d| < h,

$$
g_1=1-P-x,\quad g_2=d,\quad
b=1,5-2P,\quad \ell=d+h,\quad
\Delta=b-x-q\ell.
$$

Logo, se 0 < ℓ < b < 1, a massa que escolhe U é n = b − ℓq(n). Fora do interior, truncar em [0,1]. A perda agregada brasileira é nℓ, inclusive após escolhas iniciais fora do equilíbrio. A condição suficiente exata é g₁ uniforme com largura unitária e g₂ comum no intervalo de permanência. Os valores 8, 9 e 8,5 são ilustrativos. A especificação corrente com 8,5 não racionaliza automaticamente todos os parâmetros possíveis do artigo.

| Regime | P | d | h | b | ℓ | q da linha intermediária | n | nℓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Fechado | 0,436 | 0,064 | 0,436 | 0,628 | 0,500 | 0,456 | 0,400 | 0,200 |
| Aberto | 0,470 | 0,030 | 0,220 | 0,560 | 0,250 | 0 | 0,560 | 0,140 |

Inversão usada para esta ilustração, P = (1,5 − b)/2 e h = ℓ − d. A publicação torna C relativamente mais barato em 0,034 por data. Dos 0,250 de redução de ℓ, 0,034 vêm do menor diferencial produtivo líquido e 0,216 do menor ganho específico de repetir o fornecedor. Com h fixo, a variação de ℓ seria metade da variação de b. A mudança em h exige uma hipótese sobre portabilidade das rotinas com pesos abertos. Os números mostram compatibilidade algébrica e não constituem evidência desse efeito.

**Basta a portabilidade em uma direção para este exemplo.** A interpretação simétrica de h é dispensável. Tome H = 0,436 como retorno de repetir qualquer fornecedor nos dois regimes. Uma seguradora que começou em U reaproveita s ao passar para C, com s = 0 em F e 0,216 em O. Quem começou em C não transfere competências para U. Sem corte, quem começou em U compara d + H com s e quem começou em C compara H com d. As condições d + H > s e H > d valem nos dois regimes. Com corte, os dois recebem s e H, respectivamente. A diferença entre começar em U e começar em C continua sendo d na segunda data sem corte e passa a s − H com corte. Portanto h = H − s na equação de demanda e ℓ = d + H − s. A seguradora pode adaptar uma cópia local a rotinas já criadas para U, sem hipótese de que a experiência com C se torne mais útil em U. Essa é uma possível interpretação da mesma conta. Não se supõe que a mera publicação garanta a adaptação.

## 4. Necessidades persistentes

Se a firma demanda T₁ = T₂ = 9 − x, então g₁ = g₂ = g = B − x, B = 1 − P. Para |g| ≤ h a vantagem é (2 − q)g − qh. Para g > h é g + (1 − 2q)h > 0 e para g < −h é g − h < 0. Portanto, para todo q entre zero e um,

$$
g\ge\frac{hq}{2-q},\qquad
n=\left[B-\frac{hq(n)}{2-q(n)}\right]_0^1,
$$

onde os colchetes truncam a [0,1]. Empates na margem têm massa zero. Se h = 0 a escolha inicial independe de q. Com q = 0 a participação é B no interior e com q = 1 é B − h, truncada. Firmas que escolhem C têm g ≤ h e não querem migrar para U com acesso, exceto possíveis empates. Clientes de U têm g ≥ 0 e mantêm U. Na composição gerada pelo limiar, a perda agregada vale

$$
L(n)=\int_0^n(B-x+h)\,dx=n(B+h)-n^2/2.
$$

Com heterogeneidade persistente, a abertura pode mudar B e h. O parâmetro B é a demanda segura, não a soma de dois ganhos. Se se quiser conservar os dois extremos da demanda original, tomar B = b e h = ℓ reproduz n(0) e n(1), mas não a curva intermediária nem a perda agregada. A q = 0,456 fixo, B = 0,628 e h = 0,50, a demanda seria 0,628 − 0,228/1,544 ≈ 0,4803. Isso não é previsão de equilíbrio. A resposta do Brasil passa a ser min{1,p(n)L(n)/c}. Em histórias arbitrárias a composição ou uma crença sobre ela importa, pois só a massa não determina a perda fora da ordenação pelo limiar.

## 5. Margem e política

Na recuperação exata, manter m como margem da segunda data preserva a decisão de exceção, o alinhamento e o risco para cada n. A margem inicial m₁ por cliente entra no lucro total como m₁n + mn(1 − q) e na renda ex ante de Washington como (m₁ + m)n + V. Nas duas últimas linhas da Tabela 1, o ganho americano cresce em 0,16m₁. Em μ = 1,80, −0,0288 + 0,16m₁ muda de sinal em m₁ = 0,18. Se m₁ = m = 1, passa a +0,1312. Essa mudança não afeta o incentivo de interromper depois da eleição. As contas usam os valores sintéticos da [tabela](../../ia_diffusion.Rmd#L53) e mantêm os demais componentes do jogo.

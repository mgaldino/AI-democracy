# Financiar a publicação e restringir a disseminação

Nota de solução • 16/12/2026

**Resultado.** Uma restrição crível pode impedir a publicação, reduzir seu alcance ou ser desnecessária porque os próprios EUA preferem a disseminação. O alcance residual tem dois efeitos. Aumenta o retorno de publicar para Pequim e reduz o que Washington ainda consegue impedir.

## 1. Um jogo de duas decisões

Pequim compara financiar a geração fechada ($F$) e contratar a publicação verificável dos pesos ($O$). A geração já existe e o apoio ao próximo treino pode ser positivo nas duas políticas. Se houver publicação, Washington escolhe entre deixar a nova geração circular e restringir a distribuição a um custo $k>0$. A ação incide somente sobre a distribuição dos novos pesos. Impedir a API chinesa ou retirar instalações existentes não são ações disponíveis. Se não há publicação, uma restrição à distribuição desses pesos seria inócua e custosa.

As empresas estrangeiras escolhem a tecnologia depois de conhecer a disponibilidade dos pesos. A eleição americana, a autorização ordinária ou condicionada, o alinhamento e a eventual exceção vêm depois, como na [nota de confiança](ia_china_confianca.md). A decisão de distribuição avalia essas continuações em expectativa antes da eleição. O governo atual não conhece a orientação do sucessor e a decisão não revela seu tipo. A decisão sobre distribuir a geração chinesa antecede a decisão sobre condicionar os contratos americanos.

Sem restrição, a cópia chega ao mercado. Com restrição, chega com probabilidade $s\in[0,1]$. Por exemplo, com probabilidade $s$ uma cópia operacional já foi obtida quando a medida entra em vigor e, de outro modo, a medida impede o novo acesso. Washington conhece $s$, mas não observa a realização quando decide. A chegada é conhecida antes da adoção e independente da eleição e do choque de agenda. Para os pagamentos esperados da tabela, $s$ pode também representar a fração de mercados bilaterais idênticos preservada sob uma medida indivisível, com decisões locais separáveis e custos agregados normalizados. Não se interpola a adoção dentro de um único mercado com externalidades.

## 2. Pagamentos e indução retroativa

Para os EUA, sejam $U_F,U_O$ os valores da relação sem e com a alternativa local. A [nota americana](ia_eua_preferencia_abertura_chinesa.md) fornece $U_j=mn_j+V_j$, onde $V_j$ é o valor líquido da opção de condicionar o serviço. Para a China, seja $B=v(A_F-A_O)$ o benefício diplomático e $C=\lambda_C R+K_C>0$ o sacrifício econômico da publicação, com os dois subsídios otimizados na [nota chinesa](ia_china_financiar_confianca.md). Manter os treinos no teto, as margens americanas dadas e a China atrás. Os exemplos têm $B>0$.

**Hipótese de incidência a discutir.** No ramo em que a publicação não chega ao parceiro, sua alternativa comercial e sua opção numa crise são as mesmas de F. Recupera-se o alinhamento de F e o valor americano de F. A publicação global já ocorreu e o contrato foi honrado. No caso de referência, a renda chinesa sacrificada e a despesa fiscal não são recuperadas. Essa última hipótese é separada da irreversibilidade dos pesos. Uma racionalização possível é a renúncia global aos royalties, com a mesma API intermediada no mercado bloqueado e a antiga margem absorvida pelo intermediário estrangeiro. Se a própria firma chinesa mantiver a margem da API, aplicar a seção 4. A condição geral, para ganhos líquidos chineses $G$ com chegada e $G_0$ sem chegada, é $sG+(1-s)G_0>0$ sob restrição.

**Tabela 1. Ganhos esperados relativos a F.** Defina $D=U_F-U_O$ como o ganho americano bruto de impedir completamente o acesso. Pode ser negativo. Essa diferença já incorpora a reação das empresas e o custo de conceder exceções. É distinta do custo de uma divergência $D(n)$ da nota de confiança.

| Trajetória | China | EUA |
|---|---:|---:|
| Reter | 0 | 0 |
| Publicar e deixar circular | $B-C$ | $-D$ |
| Publicar e restringir | $sB-C$ | $-sD-k$ |

Washington só restringe se $(1-s)D>k$. Em empate deixa circular. Pequim antecipa a resposta e publica se e somente se $B>C$ quando não haverá restrição ou $sB>C$ quando haverá restrição. Em empate retém. Essas estratégias incluem a resposta americana após publicação fora do caminho. Dadas as continuações, resolvem o jogo por indução retroativa. Se houver várias continuações privadas, especificar qual vigora em cada ramo.

Com $B>C>0$ e $D>k>0$, escreva $s_C=C/B$ e $s_U=1-k/D$. Se $s\ge s_U$, a China publica e Washington deixa circular. Se $s<s_U$, a China publica apenas quando $s>s_C$. Logo a publicação enfrentando restrição efetiva existe em um intervalo não vazio se e somente se $C/B+k/D<1$. Se $s_C\ge s_U$, há passagem direta da dissuasão à publicação sem restrição. Para $D\le k$, Washington deixa circular em qualquer caso. Para $B\le C$ com $C>0$, Pequim retém mesmo sem restrição. Em $s=1$, gastar para tentar impedir a circulação não traz benefício.

## 3. Exemplo com equilíbrio único de adoção em cada ramo

Use o exercício de equilíbrio único de [financiamento](ia_china_financiar_confianca.md), com $b_F=0{,}65$, $\ell_F=0{,}50$, $\beta$ uniforme em $[1{,}2;1{,}5]$, $c=0{,}50$, $m=1$ e $Z$ uniforme em $[0,1]$. A adoção em F está entre 0,43 e 0,44 e todos os tipos condicionam. $A_F=n_F(1-n_F)$ está entre 0,245 e 0,247. O limiar $T_F$ está entre 1 e 1,05. Portanto

$$
0{,}5035 < U_F=n_F+A_F(1{,}35-T_F)<0{,}5275.
$$

O cenário de publicação aqui escolhido é $b_O=0{,}45$ e $\ell_O=0{,}25$. Para $u=1-n$, $T_O=(2/u+1+u^2)/2\ge2$. A autorização é sempre ordinária, $n_O=U_O=0{,}45$ e $A_O=0$. As empresas americanas ganham clientes e margem esperada, embora Washington prefira impedir o acesso se isso for suficientemente barato. $0{,}0535<D<0{,}0775$.

Com $v=0{,}60$ e os demais parâmetros fiscais da nota chinesa, $0{,}147<B<0{,}1482$. A margem externa perdida $R=0{,}20(1-n_F)$ está entre 0,112 e 0,114. O governo escolhe $s_F^*=0{,}20-R$ e $s_O^*=0{,}20$ de apoio ao treino, onde os subscritos distinguem os subsídios do alcance residual $s$. Logo $C=1{,}20R-R^2/2$ está entre 0,128 e 0,131. Em particular $0{,}86<s_C<0{,}892$. Para $k=0{,}003$, $0{,}943<s_U<0{,}962$.

**Tabela 2. Mesmas preferências e tecnologias, variando só a parcela que escapa à restrição.** Exemplos sintéticos com os limites anteriores.

| Alcance residual | Resposta dos EUA se houver publicação | Escolha da China | Resultado |
|---:|---|---|---|
| 50% | Restringir | Reter | Dissuasão, sem gasto americano realizado |
| 90% | Restringir | Publicar | Restrição efetiva, sem impedir a publicação |
| 99% | Deixar circular | Publicar | Disseminação integral |

No caso de interesses convergentes já estudado, $b_O=0{,}6375$ e $\ell_O=0{,}45$. Então $U_O=0{,}6375>U_F$ e $B>C$. A China publica e os EUA deixam circular mesmo se pudessem impedir toda a disseminação. Nesse caso há interesse positivo na abertura, distinto de simplesmente economizar o custo da restrição.

## 4. Qual hipótese sustenta a dissuasão?

Em geral, use os ganhos chineses líquidos $G$ se a divulgação chega e $G_0$ se não chega. Se o financiamento é contratado antes da realização, esses valores devem usar o mesmo contrato ou um único contrato contingente implementável. Sob restrição, publicar rende $sG+(1-s)G_0$ quando esse contrato é fixo. Se $G>0>G_0$, o corte é $s>-G_0/(G-G_0)$. A tabela 1 usa $G=B-C$ e $G_0=-C$.

Se a restrição restaurar integralmente a situação privada e fiscal de F, inclusive a renda chinesa e o gasto sob um contrato contingente, $G_0=0$. Nesse extremo, qualquer $s>0$ preserva o sinal de $G$. A ameaça americana reduz o ganho esperado, mas não impede a publicação lucrativa. A dissuasão parcial requer uma perda líquida mesmo no ramo em que a divulgação fracassa. Se uma interceptação também alterar $U_F$, a comparação americana deve usar o valor do ramo interceptado, não o da retenção.

## 5. Escopo

Esta solução mantém as formas reduzidas $b_j,\ell_j$, sem reestimar preços, e a instituição da exceção. O exemplo usa margens dadas para o fornecedor chinês, inclusive sacrifício total da renda ao publicar. Para fechar a especificação, decidir quanto da perda persistiria sob bloqueio e qual informação Washington observa sobre a difusão já realizada. A decisão não cobre restrição geral à API chinesa, custo de retirar instalações, antecipação de gerações seguintes ou novos jogadores domésticos.

# Quando Washington prefere que Pequim publique os pesos?

Nota analítica para discussão, 16/12/2026. Valores sintéticos. A política comparada é a publicação chinesa antes da adoção. Os EUA conservam seus próprios pesos e escolhem livremente a autorização **depois** da adoção e da eleição. O exercício não concede aos EUA poder de veto sobre a publicação.

## 1. Uma decomposição por mercado

Preservar a [instituição da exceção](ia_china_confianca.md) e o [exemplo de financiamento chinês](ia_china_financiar_confianca.md). As duas firmas treinam até o mesmo teto nas duas políticas, inclusive quando há suspensão nos EUA. A renda comercial americana tem peso um. Os demais termos invariantes são omitidos. A oportunidade doméstica disponível vale $Z$ e é independente da eleição e do sinal. Subtrair seu valor como referência comum. Se houver sinal ruim sob licença condicional, o governo perde $mn$ ao suspender ou sacrifica $Z$ para salvar os contratos. O custo esperado nesse nó é $D(n)=E[\min\{Z,mn\}]$.

Dados a adoção $n_j$ e o valor estratégico realizado $\beta$, a autorização ordinária rende $mn_j$. A condicional rende $mn_j+\beta a_j-(1-a_j)D(n_j)$, com $a_j=n_j\ell_j\Pr(Z>mn_j)/c$ no interior. O governo escolhe a maior dessas duas alternativas. Antes da adoção e da eleição, avalie as políticas pelo valor esperado dos objetivos do futuro governo, sem informação privada sobre seu tipo. Para $j\in\{F,O\}$,

$$
U_j=mn_j+V_j,\qquad
V_j=E_\beta\left[\big(\beta a_j-(1-a_j)D(n_j)\big)_+\right].
$$

$V_j$ é o valor líquido da opção de condicionar o fornecimento, relativamente a servir a mesma base sem condições. Não confundir o alinhamento induzido $A_j=a_j\Pr(\beta>T_j)$ com seu valor para Washington. Se $a_j>0$, $T_j=(1-a_j)D(n_j)/a_j$ e $V_j=a_j E[(\beta-T_j)_+]$. Se $a_j=0$, $V_j=0$. A expectativa deve preservar a seleção dos tipos que efetivamente condicionam.

**Condição.** Com margem constante, Washington prefere a publicação se e somente se $m(n_O-n_F)>V_F-V_O$. Para vários parceiros sob publicação global, somar os dois lados sobre os mercados, com suas massas e margens, se as decisões forem separáveis. A correlação eleitoral entre mercados não afeta a soma das esperanças. Uma agenda de exceções compartilhada mudaria os incentivos.

Também se pode decompor $U_j$ em lucro comercial efetivo mais valor bruto do alinhamento menos o custo esperado de conceder exceções. Seja $C_j=\{\beta>T_j\}$ quando $a_j>0$, vazio caso contrário. Então

$$
U_j=\Pi_{Uj}+a_j E[\beta\mathbf1_{C_j}]
-\Pr(C_j)(1-a_j)E[Z\mathbf1_{\{Z\le mn_j\}}].
$$

Aqui $\Pi_{Uj}=mn_j[1-\Pr(C_j)(1-a_j)\Pr(Z>mn_j)]$. Não descontar $D$ de novo. Para uma mesma base e margem, reduzir apenas $\ell$ fracamente reduz $a$, logo não aumenta $V$ para nenhum tipo de governo. O ganho de acesso a clientes é decisivo no exemplo.

## 2. Os dois governos podem preferir a publicação

Na raiz baixa da retenção, $m=1$, $n_F=0{,}50$, $\ell_F=c=0{,}50$, $Z$ uniforme em $[0,1]$ e $\beta$ uniforme em $[1{,}2;1{,}5]$. O alinhamento é $0{,}25$, $D=0{,}375$ e $T_F=1{,}125$. Todos os tipos condicionam. A renda sem restrições sobre a base instalada seria 0,50. O valor líquido esperado da opção é $0{,}25(1{,}35-1{,}125)=0{,}05625$. Sob publicação, $b_O=0{,}6375$ e $\ell_O=0{,}45$ dão uma única adoção $0{,}6375$, com autorização ordinária para todos os tipos.

**Tabela 1. Valor esperado para Washington por mercado de massa unitária, relativamente à preservação da agenda doméstica.**

| Componente | Retenção, baixa confiança | Publicação | Variação |
|---|---:|---:|---:|
| Lucro americano efetivo | 0,31250 | 0,63750 | +0,32500 |
| Valor do alinhamento induzido | 0,33750 | 0 | −0,33750 |
| Custo das exceções, com sinal | −0,09375 | 0 | +0,09375 |
| Valor total | 0,55625 | 0,63750 | +0,08125 |

O custo das exceções é $0{,}75\int_0^{0{,}5}z\,dz$. Para cada tipo no suporte, o ganho entre os dois perfis de adoção é $0{,}41875-0{,}25\beta\ge0{,}04375$. Este cálculo mantém as expectativas eleitorais anteriores à adoção e compara os resultados para cada realização. Não equivale a revelar o tipo antes do investimento.

No contrato chinês anterior, a margem externa perdida é 0,10, o custo fiscal adicional é 0,015 e o avanço tecnológico rival adicional é zero. Com $v=0{,}60$, o ganho de Pequim é $0{,}25v-0{,}115=0{,}035$. São ganhos em escalas próprias, sem somá-los. Se a retenção fosse de alta confiança, $U_F=0{,}6875$, a publicação reduziria o valor americano em 0,05 e a China também preferiria reter.

## 3. A preferência comum não exige escolher a raiz baixa

Use o segundo exercício da [nota de financiamento](ia_china_financiar_confianca.md), no mercado isolado com média estratégica 1,35. A alteração é $b_F=0{,}65$. As duas políticas têm equilíbrio único. Na retenção, $0{,}43<n_F<0{,}44$, $a_F<0{,}25$ e $T_F>1$ (o limiar cresce nesse intervalo). Mesmo para $\beta=1{,}5$, $U_F(\beta)<0{,}44+0{,}25(1{,}5-1)=0{,}565$. Assim o ganho americano excede 0,0725 para qualquer tipo. A nota anterior mostra ganho chinês acima de 0,0102 com $v=0{,}60$.

Um compromisso vinculante de não condicionar **antes da adoção**, se viável sem custo e com a tecnologia chinesa fechada, daria a Washington $mb_F=0{,}65>0{,}6375$. Esse compromisso não está disponível no jogo. A preferência pela abertura tem como contrafactual a escolha discricionária futura. Para a comparação entre a raiz baixa e O, a mesma decomposição é $(0{,}6875-0{,}55625)-(0{,}6875-0{,}6375)=0{,}08125$. Nesse primeiro exemplo, a própria raiz alta sob retenção também entrega 0,6875.

## 4. Com a adoção já decidida

Considere um contrafactual em que se pudesse variar a qualidade da alternativa chinesa na crise **depois da adoção, mas antes da autorização**, sem mudar $n$, $m$ ou $D$. O ganho de escolher a condicionalidade é $(\beta+D)a-D$. Com $\beta\ge0$, é crescente em $a$, que cresce com $\ell$. A publicação reduz $\ell$ e assim reduz fracamente o valor ótimo para Washington. Na base de 50%, $a$ cairia de 0,25 para 0,225. Todos os tipos preferem estritamente a alternativa chinesa mais fraca nessa base, pois o ganho anterior de condicionar é estritamente positivo. Isso contrasta com a preferência de cada tipo entre as duas bases escolhidas antecipando a política chinesa.

Na base de 63,75%, se fosse possível desfazer a proteção e restaurar $\ell_F$, o limiar para condicionar seria cerca de 1,445. Os tipos acima dele ganhariam com essa reversão e os demais seriam indiferentes. É um teste de incentivos. O estoque já instalado não pode ser retirado por simples decisão americana no modelo. A credibilidade de uma restrição futura às novas gerações continua em aberto.

## 5. Quando as empresas e o governo americanos divergem

Preserve a raiz baixa de F e altere apenas o cenário de publicação para $\ell_O=0{,}25$ e $b_O=0{,}54$. O limiar de condicionalidade é $T_O=(2/u+1+u^2)/2$ com $u=1-n$. Seu mínimo limite é 2 em $u=1$, acima de todo o suporte eleitoral. Logo $n_O=b_O$ é a única adoção. O lucro operacional sobe de 0,3125 para 0,54 e a participação sobe de 50% para 54%, mas o valor de Washington cai de 0,55625 para 0,54. Com a mesma margem chinesa em F, o mesmo teto e o mesmo $v$, Pequim ainda ganha 0,035. Os novos $b_O,\ell_O$ são uma sensibilidade de forma reduzida, sem derivação de preços.

Em geral, quando O elimina a condicionalidade e F é a raiz baixa do exemplo, as empresas ampliam participação e lucro, mas o governo prefere F em expectativa, para $0{,}50<b_O<0{,}55625$. Acima de 0,55625 Washington prefere O enquanto a continuação continuar ordinária. Para $b_O=0{,}54$, cada tipo prefere O se $\beta<1{,}285$ e F se $\beta>1{,}285$. As conclusões referem-se ao custo de oportunidade da agenda, às margens e ao treino especificados. Se a suspensão mudar a capacidade de investir, é preciso reavaliar o custo da suspensão no nó da exceção e então recalcular alinhamento e adoção.

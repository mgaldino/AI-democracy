# Quando a China paga para abrir mesmo se as firmas americanas ganham?

Nota para discussão, 16/12/2026. Derivação analítica de uma janela. Os valores são sintéticos.

## 1. Objeto da escolha

A China é seguidora e os EUA mantêm os pesos fechados. A geração chinesa corrente já existe. O governo compara contratos para reter ($F$) e publicar ($O$) essa mesma geração. Em ambos pode financiar o próximo treino. A regra de [renda e financiamento](ia_china_rendas.md) avalia uma transferência interna pelo custo fiscal adicional, preservando como perda de renda a margem que deixa de vir do exterior. Investigar criar a geração corrente do zero exigiria uma decisão anterior.

Seja $A_{jk}$ o alinhamento adicional esperado do parceiro $k$ com Washington no regime $j$. Na [nota de confiança](ia_china_confianca.md), $A_{jk}=\pi_{jk}a_{jk}$, onde $\pi$ é a probabilidade de condicionar a licença e $a$ a resposta do parceiro à condicionalidade. Defina $v_k$ como o dano chinês por unidade desse alinhamento, na escala do objetivo do governo. Pode ser zero. A autonomia do parceiro só entra na medida em que altera decisões que importam à China. Por exemplo, se cada unidade de alinhamento elevar em $d_k$ a probabilidade de uma medida desfavorável de custo $h_k$, então $v_k=d_k h_k$. Não contar o mesmo prejuízo também nas receitas. O peso chinês difere do valor $\beta_k$ atribuído pelos EUA.

## 2. Condição de abertura

Para simplificar o contrato, tome como determinística a margem externa chinesa $\Pi_{Cj}$ e defina $R=\Pi_{CF}-\Pi_{CO}\ge0$. A firma aceita em empate, sua recusa mantém os pesos fechados sem subsídio e não há benefício privado adicional de abrir. O piso de adesão é $s_F^{min}=0$ e $s_O^{min}=R$, pois o valor privado é estritamente crescente no caixa. O investimento é $I_j(s)=\min\{\bar I,w_C+\Pi_{Cj}+s\}$ e o progresso é $z_C(I)$. Defina

$$
Z_j=\max_{s\ge s_j^{min}}\left[z_C(I_j(s))+\lambda_C I_j(s)-\frac{s^2}{2\kappa_C}\right],
\qquad K_C=Z_F-Z_O .
$$

O apoio financia o treino seguinte, sem alterar a capacidade corrente. Com $s_O=R+y$, a retenção com $s_F=y$ produz o mesmo investimento. Logo $K_C\ge R^2/(2\kappa_C)$. A compensação repõe o caixa da firma, mas não repõe receita externa da sociedade. Se $R=0$, os dois problemas têm a mesma solução e não é necessário prêmio de abertura.

Seja $\Delta z_U=E[z_U(I_{UO})]-E[z_U(I_{UF})]$, com a política de investimento americana pertinente. A posição tecnológica tem peso unitário. A China mantém a geração fechada no empate. Como publicar atrás não melhora a base tecnológica já disponível aos EUA, a diferença de valor para Pequim é

$$
\boxed{\Delta G_C=\sum_k v_k(A_{Fk}-A_{Ok})-\lambda_C R-K_C-\Delta z_U.}
$$

Abrir é ótimo se $\Delta G_C>0$. Essa condição pressupõe que as decisões comerciais e diplomáticas e a resposta americana não dependam de $s_C$ além da escolha F/O nesta janela. As empresas americanas podem ganhar sem que o ganho entre diretamente no objetivo chinês. No ramo logarítmico ativo, $\Delta z_U=\eta_U E[\ln(I_{UO}/I_{UF})]$ com produtividade relativa inalterada, onde $\eta_U$ é o coeficiente do log. Não substituir o investimento aleatório pela sua média. Se a futura capacidade já entra na escolha americana de conceder exceções, o custo americano da suspensão precisa incluir o efeito sobre o treino. Nesse caso não se pode importar mecanicamente as frequências da nota de confiança.

## 3. Exemplo fechado com subsídio positivo

Fixe a mesma continuação sob retenção tanto na recusa da firma quanto no contrato F. A publicação é verificável e os contratos são aceitos em empate. O exemplo compara decisões antes da adoção, sem uma transição automática de uma base instalada já irreversível.

Use o equilíbrio inferior sob retenção da seção 3 da nota de confiança. A base é $n_F=0{,}50$, a probabilidade de condicionar é um, $a_F=0{,}25$ e a suspensão efetiva tem probabilidade $0{,}75\times0{,}50=0{,}375$. Com publicação, o único equilíbrio tem $n_O=0{,}6375$ e $A_O=0$. Como $m=1$, as margens americanas esperadas são $0{,}50(1-0{,}375)=0{,}3125$ e $0{,}6375$. O ganho de $0{,}325$ soma $0{,}1375$ em nova adoção e $0{,}1875$ pela eliminação de interrupções. Assuma caixa americano suficiente para o teto mesmo sob suspensão. Assim $\Delta z_U=0$ e o incentivo americano à exceção permanece o da nota anterior.

Para completar a contabilidade, proponha margem externa chinesa de 0,20 por cliente inicial da tecnologia chinesa sob retenção, sem receita de emergência ou pagamento posterior ao abrir. É uma hipótese de margem líquida, não um preço de equilíbrio derivado. O ganho comercial líquido dos clientes continua dado por $b_j$ na nota de confiança. Logo $R=0{,}20(1-n_F)=0{,}10$. Tome $w_C=1{,}80$, $\bar I=2$, $\lambda_C=\kappa_C=1$ e $z_C(I)=\ln I$ no intervalo relevante. Até o teto, a derivada do objetivo em $s$ é $1/I+1-s>0$ para $s\le0{,}20$. Depois do teto, só o custo aumenta.

Uma forma de compatibilizar a margem de 0,20 com a queda de 0,05 em $b$ é supor execução local 0,15 mais cara por cliente que o custo de servir a tecnologia chinesa centralmente. O usuário economiza 0,05. Esta é apenas uma racionalização contábil possível. A perda na suspensão é uma primitiva separada.

**Tabela 1. Contratos ótimos no exemplo.** Cada coluna mantém a geração corrente e otimiza o subsídio para o treino seguinte.

| Grandeza | F | O |
|---|---:|---:|
| Margem chinesa externa | 0,10 | 0 |
| Piso para adesão | 0 | 0,10 |
| Transferência ótima | 0,10 | 0,20 |
| Investimento chinês | 2 | 2 |
| Custo fiscal adicional da transferência | 0,005 | 0,020 |

O custo interno líquido é $K_C=0{,}015$ e a perda ponderada de renda externa é 0,10. Para um parceiro, $\Delta G_C=0{,}25v-0{,}115$. O corte é $v>0{,}46$. Por exemplo, $v=0{,}60$ gera ganho líquido de 0,035. A decisão é condicional ao equilíbrio que prevaleceria sob retenção. Na raiz superior, $A_F=A_O=0$, $R=0{,}0625>0$ e a China fecha sob as mesmas hipóteses.

## 4. Conferência sem seleção entre equilíbrios

Na segunda comparação da seção 5 da nota de confiança ($b_F=0{,}65$, $b_O=0{,}6375$), o parceiro de importância média 1,35 tem raiz única em F entre 0,43 e 0,44. De fato, $S(0{,}43)=0{,}6451465$ e $S(0{,}44)=0{,}651008$, com $\pi=1$. O alinhamento $A_F=n_F(1-n_F)$ é maior que 0,245. Sob O, a adoção é 0,6375 e o alinhamento adicional é zero. A margem americana inicial é no máximo $n_F<0{,}44$, abaixo da margem final. Com a mesma contabilidade chinesa, $R<0{,}114$, $s_F=0{,}20-R$, $s_O=0{,}20$ e $K_C=0{,}20R-R^2/2$. Assim $\lambda_C R+K_C<1{,}20(0{,}114)=0{,}1368$, inferior a $0{,}60(0{,}245)=0{,}147$. Logo $v=0{,}60$ também induz abertura nesse mercado isolado com equilíbrio único em cada regime. Trata-se de outro exercício, sem somar mercados. A publicação global exige agregar os benefícios e as margens e reotimizar o financiamento uma vez por país produtor.

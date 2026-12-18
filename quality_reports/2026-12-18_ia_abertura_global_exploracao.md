# Uma publicação mundial e decisões americanas por parceiro

**Exploração de DF3, 18/12/2026.** Uma única publicação pode interessar aos dois governos mesmo que nenhum país, isoladamente, justifique essa coincidência. No exemplo abaixo, o país que torna o pagamento chinês vantajoso gera uma perda para Washington. O ganho americano no outro país cobre essa perda. Os parceiros têm o mesmo tamanho e diferem somente no valor que Washington atribui a seu alinhamento. Para obter esse caso, altero a amplitude comum do choque eleitoral da Tabela 1. A seção 3 mostra exatamente o que se consegue preservando a tabela.

## 1. Dois países de mesmo tamanho

Cada país tem uma unidade de compradores já comprometidos a usar IA na mesma tarefa. A renda de exclusividade sacrificada no mundo é $R=0{,}10$. O pagamento mínimo à firma é $R$ e o custo nacional total é $C=(1+0{,}20)R=0{,}12$. O valor para Pequim de evitar uma unidade de alinhamento é $v=0{,}60$ em cada país. Uma eleição produz um único choque uniforme em $[-0{,}32,0{,}32]$, comum aos dois. Os demais parâmetros comerciais e institucionais são os da [Tabela 1 e do Apêndice A.5](../ia_diffusion.Rmd). O acesso passa de fechado ($F$) a aberto ($O$) em ambos.

**Tabela 1. Efeito da publicação única por país.** As participações usam como denominador os compradores da tarefa em cada país. $A$ é a concessão adicional esperada. O benefício chinês é bruto. Os ganhos americanos são variações esperadas antes da eleição.

| País e média $\mu_i$ | Participação americana | $A_F\to A_O$ | Benefício chinês | Washington | Firmas americanas |
|---|---:|---:|---:|---:|---:|
| M, 1,241907 aprox. | 50% → 56% | 0,17067 → 0 | 0,1024 | +0,02272 | +0,1880 |
| H, 1,74 | 40% → 56% | 0,24 → 0 | 0,1440 | −0,01440 | +0,3424 |

Pequim ganha $0{,}1024+0{,}144-0{,}12=0{,}1264$. Washington ganha cerca de $0{,}00832$. A participação americana mundial sobe de $(0{,}50+0{,}40)/2=45\%$ para 56%. O lucro americano agregado sobe $0{,}5304$. Em H, o valor político perdido supera o ganho comercial para Washington.

**Quem é decisivo?** Fixe o custo global e retire apenas a contribuição de um parceiro da soma de cada governo. Sem H, $0{,}1024<0{,}12$, e Pequim reteria os pesos. Sem M, $0{,}144>0{,}12$, e Pequim ainda pagaria. Sem M, Washington perderia $0{,}0144$. Sem H, ganharia $0{,}02272$. Esse teste mede a contribuição de cada relação à preferência global. Excluir fisicamente um mercado poderia mudar a renda de exclusividade. A publicação continua indivisível.

## 2. Regra geral e interpretação da escala

Preserve o jogo do [artigo](../ia_diffusion.Rmd), com uma só oferta, uma só publicação e a mesma previsão após retenção ou recusa. A publicação dá acesso à cópia em todos os parceiros. Mantém-se a hipótese de capacidade operacional após a avaliação comercial. Não há orçamento comum para exceções, custo político compartilhado de recuar, condicionalidade conjunta ou concessão que atenda a várias demandas. Cada parceiro decide seu próprio alinhamento. Washington pode certificar e conceder exceções separadamente. As utilidades são aditivas e os agentes maximizam valores esperados.

Seja $s_i>0$ a massa de compradores do país $i$. Para preservar **exatamente** as contas bilaterais por unidade de massa, suponha que a margem total em risco seja $s_i m_i n$, o valor americano do alinhamento $s_i\beta_i a$, o custo da exceção $s_i Z_i$, a perda do parceiro $s_i n\ell_{ij}$ e seu custo de alinhar $s_i c_i a^2/2$. Aqui $n$ é uma fração local. Dividir por $s_i$ preserva todos os incentivos posteriores. O valor **total** de uma unidade de alinhamento evitada para Pequim é $d_i\ge0$. Fixar $d_i=s_i v$ é uma hipótese adicional. Se o valor americano for por governo e não crescer com $s_i$, deve-se redefinir $\beta_i$ por unidade antes de resolver o jogo. Multiplicar apenas as vendas por $s_i$ em geral muda até a exceção.

Em cada país e acesso, omitindo os índices, as decisões são

$$
p=\Pr(Z>mn),\quad D=E[\min(Z,mn)],\quad
a=n\ell p/c,\quad \pi=\Pr(\beta a>(1-a)D),
$$
$$
A=\pi a,\quad q=\pi(1-a)p,\quad n=b-\ell q,\quad
V=E[\max\{0,\beta a-(1-a)D\}].
$$

Com a mesma distribuição uniforme de $x$ e os mesmos tipos nas duas políticas, compram dos EUA os tipos $x\le n$. Se $\Delta n_i=n_{iO}-n_{iF}>0$, só os tipos em $(n_{iF},n_{iO}]$ migram da alternativa chinesa para a americana. Se for negativa, inverte-se o intervalo e a direção. O modelo não separa o serviço chinês da cópia local entre as escolhas chinesas. A participação mundial muda em $\sum_i s_i\Delta n_i/\sum_i s_i$. Experiências com substituição e seguro podem coexistir.

Ponham-se $B_i=d_i(A_{iF}-A_{iO})$ e $W_i=s_i[m_i\Delta n_i+V_{iO}-V_{iF}]$. Toda oferta aceita produz a mesma publicação. A transferência é interna e custa $\phi t$ em recursos fiscais. O menor valor aceito é $t=R$. Pelos desempates do artigo e pela separabilidade,

$$
\boxed{\text{Pequim paga}\iff \sum_i B_i>(1+\phi)R},\qquad
\boxed{\text{Washington prefere a abertura}\iff\sum_i W_i>0}.
$$

Washington não escolhe a publicação. A variação de lucro é $\sum_i s_i m_i[n_{iO}(1-q_{iO})-n_{iF}(1-q_{iF})]$. Os cortes já entram em $D$. Usar o lucro no lugar da margem sobre os contratos iniciais em $W_i$ descontaria os cortes duas vezes.

$R$ é a perda mundial de renda externa exclusiva da geração, fixada antes da escolha dos compradores, sem outras mudanças nas margens chinesas de hospedagem. Se a perda vier de contratos territoriais distintos, pode-se postular $R=\sum_i R_i$ e compensar a soma uma vez. Segurar $R$ fixo ao acrescentar mercados é outra hipótese. Converter somas em médias como mera mudança de unidade exige dividir também o custo pelo mesmo total. O benefício bruto $B_i$ não é uma renda bilateral líquida da publicação.

**Informação.** Uma eleição comum $\beta_i=\mu_i+\varepsilon$ basta. Correlação entre os choques eleitorais não altera as somas esperadas quando as marginais permanecem iguais. Os choques de exceção podem ser correlacionados entre países se só forem conhecidos após as decisões de certificar e alinhar, sem informação antecipada sobre o risco local. Preservam-se as independências do artigo entre eleição, falhas condicionais, tipos e custos de exceção. A correlação muda a frequência de cortes simultâneos. Aprendizado sequencial sobre $Z_i$ antes de escolher $a_i$, uma única dispensa mundial ou um custo pago uma vez por todas as exceções exigiriam nova solução.

**Multiplicidade.** Sob separabilidade, o conjunto de vetores de adoção por acesso é o produto dos conjuntos de raízes bilaterais. A unicidade em cada país sob ambos os acessos dá um único par de vetores. Fora desse caso, aplicam-se as duas desigualdades a cada par admissível, sem atribuir probabilidades ou selecionar raízes por país. Para conjuntos finitos, a abertura é certa se o mínimo de $\sum_i B_i$ supera $C$, impossível se o máximo não supera $C$ e dependente das expectativas no restante. Para saber se ambos favorecem a abertura, as duas desigualdades devem valer no mesmo par.

## 3. O que se obtém com a Tabela 1 do artigo

Restaure o choque uniforme de meia-amplitude $h=0{,}05$. Denote por $l,m',r$ as massas totais nos três tipos de mercado com médias $0{,}35$, $1{,}50$ e $1{,}80$. Suponha $d_i=0{,}60s_i$. Pelo Apêndice A.5, há adoção única. No primeiro grupo, tipos em $(0{,}56,0{,}628]$ deixam o serviço americano. Nos demais, tipos em $(0{,}40,0{,}56]$ passam a comprá-lo. A abertura é mundial mesmo onde só há substituição. As contas são

$$
\begin{aligned}
\Delta_C&=0{,}144(m'+r)-0{,}12,\\
\Delta_U&=0{,}0432m'-0{,}0288r-0{,}068l,\\
\Delta\Pi&=0{,}3424(m'+r)-0{,}068l,\\
\Delta n_{\rm mundial}&=[0{,}16(m'+r)-0{,}068l]/(l+m'+r).
\end{aligned}
$$

Com uma unidade em cada linha, Pequim paga e ganha $0{,}168$. Washington perde $0{,}0536$, o lucro sobe $0{,}6168$ e a participação sobe 8,4 pontos percentuais. Com três países intermediários, um baixo e um alto, todos unitários, os dois governos ganham, respectivamente, $0{,}456$ e $0{,}0328$. A participação sobe 11,44 pontos, embora caia no primeiro grupo. Se a massa mundial for **uma** unidade em três parcelas iguais e o custo ainda for $0{,}12$, Pequim retém, pois $0{,}144(2/3)-0{,}12=-0{,}024$. Muda a escala econômica relativa ao custo.

**Limite com países unitários idênticos salvo $\mu_i$.** Com os parâmetros originais, em toda região de adoção única dos dois acessos, $W_i>0$ só ocorre para $K_F<\mu_i<1{,}68$, com $K_F\simeq1{,}363278$. Nesse intervalo, $B_i=0{,}144>C$ por país ([proposições 5 e 6](../model/ia_fechamento_provas.tex)). Se Washington ganha no agregado, pelo menos um país já bastaria para ambos ganharem isoladamente. Não se pode obter o caso forte da seção 1 apenas escolhendo outras médias nessa parametrização.

**Duas maneiras de remover esse limite sem mudar o choque.** Com massas unitárias e as duas médias $1{,}50$ e $1{,}80$, tome $d_M=0{,}20$ e $d_H=0{,}60$. Resultam $B_M=0{,}048<C<B_H=0{,}144$ e $\Delta_U=0{,}0432-0{,}0288=0{,}0144$. Outra possibilidade é manter $d_i=0{,}60s_i$ e variar as massas. Use $(s_M,\mu_M)=(0{,}15,1{,}50)$ e $(s_H,\mu_H)=(0{,}85,1{,}70)$. Pelas mesmas proposições, $W_i=s_i(0{,}4032-0{,}24\mu_i)$. Assim $B_M=0{,}0216<C<B_H=0{,}1224$ e $\Delta_U=0{,}00648-0{,}00408=0{,}00240$. A primeira via muda o valor político chinês, a segunda muda a escala das relações.

## 4. Verificação do exemplo da seção 1

Mantenha $m=\bar z=1$, $c=0{,}50$, $Z\sim U[0,1]$, $(b_F,\ell_F)=(0{,}628,0{,}50)$ e $(b_O,\ell_O)=(0{,}56,0{,}25)$. Agora $h=0{,}32$. Tome $\mu_M=1{,}125+0{,}32(137/375)$ e $\mu_H=1{,}74$. O suporte de $\beta$ é positivo. Em $O$, $T_O$ cresce em $[0{,}31,0{,}56]$ e $T_O(0{,}31)=(2/0{,}69+1+0{,}69^2)/2>2{,}18>2{,}06=\mu_H+h$. Logo $n_O=0{,}56$ é único e $q_O=A_O=V_O=0$ em ambos. Em $F$, $\max T_F<1{,}42=\mu_H-h$ no intervalo viável (A.5). Todos exigem certificação em H e a raiz única é $0{,}40$.

**Unicidade em M.** Escreva $u=1-n$, $T=(1/u+u^2)/2$ e $Q=u(1-u+u^2)/2$. Como $n+Q$ cresce estritamente e vale $0{,}628$ em $0{,}40$, nenhuma raiz fica abaixo de $0{,}40$. Para $0{,}40<n<0{,}628$ a probabilidade necessária $w=(0{,}628-n)/Q$ está em $(0,1)$. Inverter a uniforme exige $\mu=M(n)=T(n)-h+2hw(n)$. Aqui, ao contrário do caso de choque estreito de A.6, $M$ decresce estritamente. Com derivadas em $n$,

$$
Q M'=T'Q-0{,}64(1+w Q'),\quad
T'Q=(1/(4u)-u^2/2)(1-u+u^2),\quad
-Q'=(1-2u+3u^2)/2\le0{,}44.
$$

Em $0{,}372\le u\le0{,}60$, $1-u+u^2<0{,}767$. Para $u\ge0{,}45$, $T'Q<(1/1{,}8-0{,}45^2/2)0{,}767<0{,}349<0{,}64(1-0{,}44)$. Para $u\le0{,}45$, $Q\ge0{,}372(1-0{,}372+0{,}372^2)/2>0{,}142$, logo $w\le0{,}078/0{,}142<0{,}55$. Então $T'Q<(1/1{,}488-0{,}372^2/2)0{,}767<0{,}463<0{,}64(1-0{,}55\cdot0{,}44)$. Isso prova o sinal. A ponta $0{,}40$ exigiria $\mu\ge M(0{,}40)$ e a ponta $0{,}628$ exigiria $\mu\le M(0{,}628)$. Como $\mu_M=M(0{,}50)$, nenhuma serve.

**Contas.** Em M, $n_F=0{,}50$ dá $a=0{,}25$, $D=0{,}375$, $T=1{,}125$, $Q=0{,}1875$ e $\pi=w=0{,}128/0{,}1875=256/375$. Daí $q=\pi(0{,}75)(0{,}50)=0{,}256$ e $B_M=0{,}60(0{,}25)\pi=0{,}1024$. Integrar $a(\beta-T)_+$ na uniforme dá $V_F=a(\mu+h-T)^2/(4h)=ah\pi^2$. Logo $W_M=0{,}06-0{,}08(256/375)^2\simeq0{,}02272$ e $\Delta\Pi_M=0{,}56-0{,}50(1-0{,}256)=0{,}188$. Em H, $a=0{,}24$, $D=0{,}32$, $\pi=1$ e $q=0{,}456$. Resultam $B_H=0{,}60(0{,}24)=0{,}144$, $W_H=0{,}16-[0{,}24(1{,}74)-0{,}76(0{,}32)]=-0{,}0144$ e $\Delta\Pi_H=0{,}56-0{,}40(1-0{,}456)=0{,}3424$.

**Alcance.** O choque mais amplo permite uma exigência apenas em parte dos governos eleitos em M com adoção única. Isso reduz o benefício político chinês nesse mercado sem eliminar o ganho americano. O exemplo é sintético e a derivação é manual. Não houve calibração, execução de código analítico, seleção de equilíbrio ou mudança no artigo. A alternativa geográfica explorada em [DF3](review-formal-model/3f14e1996f49/design.md) é independente da [decisão sobre multiplicidade](plans/2026-12-14_preferencias-marginais-e-abertura.md#estado).

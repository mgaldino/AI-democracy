# M5. Por que uma autocracia continuaria abrindo os pesos?

Uma geração pode ficar obsoleta para a empresa que compara fornecedores e continuar útil para o cidadão que investiga um contrato público. Se isso acontece, reter os próximos pesos recupera receita de licenças, mas devolve pouco controle sobre a informação ao governante. Ele pode querer financiar a próxima publicação mesmo que, diante da opção original, tivesse preferido nunca abrir.

Esta é uma proposta de integração de M1–M4. O [contrato do jogo](ia_china_m5_contrato.md) registra jogadores, informação, movimentos e remuneração. Os números são sintéticos.

## 1. Exemplo

Uma empresa precisa de um modelo que acompanhe as novas exigências dos clientes. Se os pesos públicos forem bons o bastante, ela consegue executar localmente um conjunto de tarefas. Mesmo permanecendo com o fornecedor americano, passa a pagar 5,25 em vez de 10,875. O governo do país importador também consegue recusar exigências diplomáticas maiores que 6, em vez de 9. Na China, um jornalista usa a primeira cópia para cruzar contratos públicos e registros de empresas. A tarefa continua ao alcance da cópia antiga.

Considere primeiro uma compra exigente. O serviço americano pode superar a cópia pública em até 2,9 unidades de capacidade. Cada nova geração já torna a cópia anterior insuficiente. Suponha que o hardware chinês tenha alcançado a mesma computação por dólar que o americano. O subsídio de 0,528 que maximiza o retorno imediato de um projeto fechado deixa a China 3,040 unidades atrás. Se esse projeto for o ponto de partida, abrir seus pesos não muda o preço americano.

O governo pode **financiar mais hoje, manter os pesos de hoje fechados e publicar amanhã**. Ao elevar o subsídio do projeto fechado para cerca de 1,808, torna a próxima geração competitiva. A partir da primeira publicação, cai o caixa que financia o concorrente americano. O subsídio de 3, mínimo para a firma chinesa aceitar publicar, passa a bastar para sustentar uma defasagem de 2,387. A China segue atrás mesmo com hardware igualmente produtivo.

**Tabela 1. Política de equilíbrio com a mesma tecnologia e diferentes histórias.** A reação é a chance de impedir um abuso dado que há informação pública. As três colunas de decisão distinguem a capacidade de disputar o mercado e a existência de cópias anteriores. [Valores e verificações](../quality_reports/2026-12-15_china-m5-resultados.md).

| Reação dos cidadãos | Sem cópia, versão ainda insuficiente | Sem cópia, versão já competitiva | Cópia antiga obsoleta, versão nova competitiva |
|---|---|---|---|
| 10% | Prepara e abre na próxima rodada | Abre | Renova |
| 18% | Mantém fechado | Abre | Renova |
| 100% | Mantém fechado | Mantém fechado | Renova |

Na linha de 18%, publicar renderia um ganho se a China já tivesse um modelo suficientemente bom, mas o ganho não paga a preparação. Na última linha, a cópia antiga é a única diferença entre as duas últimas colunas. Ainda que a reação seja certa, a informação só circula com probabilidade de 50% depois da abertura.

## 2. O que muda de uma rodada para a seguinte

O governo escolhe se publica a melhor versão chinesa **já treinada** e financia o treino **da próxima**. Retém em empate. Cada equipe empresarial responde por uma geração, como no [primeiro exercício de renovação](ia_abertura_china.md). A firma pode recusar. A recusa mantém a versão fechada sem transferência na rodada. O governo continua livre para apoiar diretamente uma geração fechada. As licenças perdidas com a abertura vêm de outros mercados. Uma versão retida não é oferecida mais tarde. Esse último recorte permite estudar o intervalo entre publicações sem acrescentar a escolha entre safras arquivadas.

Sejam $U_t$ a capacidade americana, $C_t$ a melhor chinesa e $P_t^+$ a melhor cópia pública depois da decisão. A distância entre produtores é $D_t=U_t-C_t$. A distância que interessa à compradora é $D_t^p=U_t-P_t^+$, infinita se não há cópia. A empresa tem alternativa forte ($b=10$) quando $D_t^p\le d$, fraca ($b=4$) caso contrário. O corte $d$ representa os requisitos das tarefas, em unidades de capacidade. Essa hipótese simplifica a demanda. Nenhuma equação fixa a distância dos produtos em $d$.

Na base logarítmica, quando ambas as gerações melhoram, as equações de nível do contrato dão

$$
D_{t+1}=3+\ln\frac{A(b)}{H_t N_j(s)},\qquad
N_j(s)=\min\{14,W_j+s\}.
$$

$H_t$ mede computação chinesa efetiva por dólar relativa aos EUA. $W_F=8,W_O=3$ são os caixas privados. Valem os pisos de participação de [M1–M2](ia_china_m1_m2_financiamento.md). A compradora e o governo importador agem como em [M3](ia_china_m3_coercao.md). O investimento americano $A$ cai de 8,875 para 3,25 e a concessão esperada $Y$ de 4,5 para 3 quando a alternativa melhora. Atribuímos às duas tecnologias uma tendência comum de $g=1{,}6$ por rodada, que desaparece em $D_{t+1}$ e reaparece na comparação com cópias antigas. A transformação Box–Cox substitui cada log no cálculo dos níveis. Os intervalos numéricos abaixo valem para a log.

Mantemos as duas simplificações de [M4](ia_china_m4_controle.md). O titular decide a abertura enquanto permanece no cargo. A probabilidade $\sigma$ resume a capacidade dos cidadãos de impedir o abuso quando a informação circula. A hipótese nova é que a primeira cópia eleva para sempre a probabilidade de informação de 0,2 a 0,5. Cada rodada depois da publicação custa $c=0{,}3R\sigma$, inclusive a primeira, com $R=1$. A normalização abaixo desconta o custo que já seria inevitável com a cópia herdada.

## 3. A decisão recursiva

Defina $\phi_j(s)=\ln N_j(s)-s^2/9$, $s_F^*=(\sqrt{82}-8)/2$ e $s_O^*=3$. Medimos os retornos em relação a fechar sempre com alternativa fraca e $s_F^*$ em cada data. O benefício de uma alternativa forte e o custo de financiar uma publicação no ótimo corrente são

$$
B_{\rm ext}=\ln(8{,}875/3{,}25)+(4{,}5-3)/4,\qquad
K=\phi_F(s_F^*)-\phi_O(3),\qquad
G=B_{\rm ext}-K\simeq0{,}058964.
$$

$B_{\rm ext}$ inclui a perda americana de capacidade relativa e as concessões evitadas. A perda de lucro americana já aparece no treino. $K$ inclui tanto o menor investimento chinês quanto o custo fiscal adicional. O retorno de reter uma geração quando uma cópia antiga ainda disciplina o mercado é $B_{\rm ext}$. Publicar quando ninguém pode usar os pesos no exterior rende $-K$, antes de eventuais efeitos futuros.

Seja $z$ o indicador de publicação anterior, $o=\mathbf1\{j=O\}$ e $m$ o indicador de alternativa forte após a escolha. Denote por $x$ o estado do contrato e por $x'$ sua atualização. Com $\delta=0{,}9$, a equação de Bellman normalizada é

$$
V(x)=\max_{j,s\ge s_j^{part}}\left\{
m B_{\rm ext}+\phi_j(s)-\phi_F(s_F^*)
{}- (1-z)o\frac{c}{1-\delta}+\delta V(x')\right\}.
$$

A expressão usa a diferença logarítmica nas histórias em que os dois treinos melhoram os níveis. A primeira publicação traz para o presente toda a perda informacional. Depois dela, a comparação entre ações exclui a mesma perda das duas continuações. Para recuperar o valor relativo ao fechamento sem circulação desde o início, subtraia $zc/(1-\delta)$ de $V$. Um contrato recusado reproduz $(F,0)$. Acima do teto de treino, só aumenta o gasto. A solução a seguir reduz a escolha contínua a um conjunto finito de ações sem perder desvios lucrativos.

## 4. Compradora exigente e renovação a cada rodada

Com $d=2{,}9$, mesmo a melhor cópia de uma rodada anterior fica pelo menos $3+g+\ln(3{,}25/14)>d$ atrás. O estado se reduz a $(r,z)$, em que $r=\mathbf1\{D_t\le d\}$ indica se vale a pena para a compradora ter acesso à versão corrente. Então $m=or$. Para que a próxima safra seja apta, é necessário e suficiente que

$$
N_j(s)\ge n(b,H_t)=A(b)e^{3-d}/H_t.
$$

Para cada política basta considerar $s_j^*$ e, quando $n\le14$, também $\max\{s_j^*,n-W_j\}$. De fato, uma safra apta permite reter exatamente como uma inapta e, se publicada, melhora o fluxo e reduz o investimento necessário à aptidão seguinte. Assim, por iteração a partir de zero, o valor é fracamente crescente em $r$. Ele também é crescente em $z$ na normalização usada. A função $\phi_j$ decresce acima do ótimo corrente. Logo, nenhum outro gasto compensa. Com hardware constante, a recursão descontada é uma contração nos quatro estados, com valor único. Se o hardware muda em $T$, resolva primeiro a cauda estacionária e use indução retroativa nas datas anteriores com os mesmos candidatos e o $H_t$ de cada treino. As regras de empate selecionam as ações.

**Quando $H=1$**, o fechamento ótimo de uma rodada produz uma geração inapta. O subsídio mínimo para prepará-la e seu custo de oportunidade são

$$
s_P=8{,}875e^{3-d}-8,\qquad E=\phi_F(s_F^*)-\phi_F(s_P)>0.
$$

Ao publicar uma safra apta, $6>3{,}25e^{3-d}$, de modo que a próxima já nasce apta com o piso de 3. Publicar uma inapta é dominado. Para qualquer gasto aberto, fechar com o mesmo gasto entrega pelo menos tanta capacidade e evita antecipar a perda informacional. Se o plano aberto incluía uma primeira divulgação útil futura, adiar a primeira perda até lá é fracamente melhor. O custo fiscal pode ainda ser reduzido no fechamento se ambos atingirem o teto.

Seja $a_z=G-(1-z)c$. A solução é

$$
V(1,z)=\max\left\{0,\frac{a_z}{1-\delta}\right\},\qquad
V(0,z)=\max\left\{0,-E+\frac{\delta a_z}{1-\delta}\right\}.
$$

**Verificação.** Uma geração apta publicada leva a $(1,1)$ e a uma sequência de ganhos $G>0$. Fechar sem preparar leva a $(0,z)$, preparar leva a $(1,z)$ a custo $E$. Na expressão proposta $V(0,z)\le V(1,z)$. Se o valor de publicar é positivo, nenhum fechamento o supera. Se é não positivo, fechar sem preparar rende zero. Partindo de uma geração inapta, esperar rende $\delta V(0,z)$ e preparar rende $-E+\delta V(1,z)$. Substituir os dois valores verifica a equação em todos os estados, inclusive empates.

**Proposição.** A China publica a partir de uma geração apta se $a_z>0$. Partindo de uma geração inapta, paga para preparar a abertura se $\delta a_z>(1-\delta)E$. Há duas razões para observar fechamento. A perda de controle da informação pode superar o benefício da abertura. Mesmo se esse benefício líquido for positivo, a preparação pode custar demais.

**Tempo do hardware.** Antes da data conhecida $T$, suponha $H_t=0{,}5$, com geração inicial inapta e sem cópia comercialmente útil. Como $n(4,0{,}5)>14$, nenhuma política consegue preparar a próxima safra enquanto a atual for inapta. Publicar não muda a alternativa. O governo escolhe $F,s_F^*$ até $T-1$. Se $H_t=1$ a partir do treino em $T$, a condição de preparação passa a valer nessa data e a primeira publicação pode ocorrer em $T+1$. A data de chegada do hardware é exógena. Na log, $H$ cancela no ganho corrente $G$ a alternativas dadas. O novo canal é a viabilidade de oferecer amanhã um substituto para o serviço americano.

Se $H=0{,}5$ para sempre e a China herda uma versão apta, pode publicar uma última vez. Preservar a aptidão requer $s=3{,}25e^{0{,}1}/0{,}5-3\simeq4{,}184$. A perda de fluxo em relação ao piso de 3 ultrapassa $\delta G$. Logo, com informação já pública, o valor da versão apta é $G$ e cai a zero após essa publicação. Sem publicação anterior o valor é $\max\{0,G-c/(1-\delta)\}$. Trata-se de um caso estacionário distinto da espera por $T$.

## 5. Quando pular uma geração é ótimo

Agora altere **apenas a tolerância da compradora** para $d=4$, mantendo $H=1$. Na trajetória das respostas privadas, $N\ge6$ e $A\le8{,}875$. A nova versão sempre satisfaz $3+\ln(8{,}875/6)<4$. Se for publicada, o investimento americano cai para 3,25. Na rodada seguinte, a cópia ainda serve, pois $3+g+\ln(3{,}25/6)<4$. Duas rodadas depois, mesmo a melhor cópia fica pelo menos $3+2g+\ln(3{,}25/14)>4$ atrás. A vida comercial de duas rodadas decorre dessas desigualdades. Como os subsídios adicionais não mudam essas transições, valem os ótimos de fluxo.

Seja $k$ o indicador de cópia herdada ainda útil. Só precisamos de $(z,k)$, com $k\le z$. Publicar dá $k'=1$ e reter dá $k'=0$. Quando $z=1$, escreva $V_k=V(1,k)$. Sem cópia útil, publicar rende $G+\delta V_1$ e esperar rende $\delta V_0$. Com cópia útil, publicar também rende $G+\delta V_1$, enquanto esperar rende $B_{\rm ext}+\delta V_0$. A solução é

$$
V_0=\frac{G+\delta B_{\rm ext}}{1-\delta^2},\qquad
V_1=B_{\rm ext}+\delta V_0.
$$

De fato $V_0>0$ e $V_1-V_0=K/(1+\delta)>0$. Assim, no estado útil, esperar vence renovar de imediato. Quando expira, renovar vence esperar. A partir do estoque vazio, a China começa se

$$
\frac{G+\delta B_{\rm ext}}{1+\delta}>c.
$$

O lado esquerdo é o retorno por rodada equivalente ao ciclo. No exemplo vale aproximadamente 0,685, acima do custo máximo de 0,30. Assim, mesmo com $\sigma=1$, a China começa. Paga para publicar a cada duas rodadas e limita o poder comercial e diplomático americano em ambas. Como a informação continua circulando, também paga o custo político nas duas.

Na rodada de publicação que sucede uma retenção com alternativa forte, a distância pública é $3+\ln(3{,}25/N_F)$, com $N_F=8+s_F^*$. Na rodada sem nova publicação, ela sobe em $g$, pois o investimento americano é o mesmo e a cópia envelhece. A distância entre produtores nessa segunda rodada é $3+\ln(3{,}25/6)$. Confundir as duas medidas esconderia a escolha de deixar os usuários externos uma geração atrás da melhor tecnologia chinesa.

## 6. Alcance e limites

O crescimento comum supera tanto $\ln(14/3{,}25)$ quanto $\ln(14/6)$. Com $H_t$ não decrescente e estoques iniciais compatíveis com os tetos, cada novo treino de equilíbrio privado melhora as capacidades mesmo após qualquer contrato ou recusa. Depois de desvios privados de investimento ou compra, use os máximos do contrato e compare $U_t-P_t^+$ diretamente com $d$ sob cada ação. Com $d=2{,}9$, mesmo reter pode então dar $b=10$ na data excepcional. Reaplique a lista de subsídios candidatos com o $b$ efetivo. Com $d=4$, uma cópia de uma rodada pode ter sido extraordinariamente ruim. Se a geração corrente extraordinária for publicada, sua sobrevivência na próxima rodada depende de sua capacidade observada e de $A(b)$, sem depender do subsídio. Uma cópia de duas rodadas será insuficiente na próxima data. Em ambos os casos, uma rodada de respostas privadas basta para voltar às faixas indicadas. Compare os contratos usando essas continuações e os desempates do jogo.

**Quanto da utilidade doméstica precisa sobreviver?** No caso curto com $H=1$, suponha que divulgar custe $c$ na rodada e que, sem nova divulgação, uma cópia antiga preserve apenas uma fração $\chi\in[0,1]$ desse custo por rodada. Compare duas gerações igualmente aptas. Sem cópia anterior, publicar sempre custa $c$ por rodada em relação a nunca publicar. Com cópia anterior, o custo adicional cai para $(1-\chi)c$. Para ver isso na recursão, cobre $\chi c/(1-\delta)$ na estreia e $(1-\chi)c$ em cada publicação, inclusive a primeira. A mesma verificação da seção 4 dá renovação sem iniciação quando

$$
(1-\chi)c<G\le c.
$$

Se $\chi=0$, a diferença desaparece a aptidão igual, embora o custo de preparar a primeira geração competitiva possa continuar existindo. A persistência total é suficiente e pode ser relaxada. Essa extensão é analítica. O script usa $\chi=1$. O resultado de calendário depende da demanda por tarefas, da possibilidade de reter uma safra e da perda de licença a cada nova publicação. Modelos com firmas de longa duração, lançamento tardio de versões arquivadas ou procura suave exigem nova solução.

A distância constante sai da renovação contínua com parâmetros estacionários. Com as mesmas tecnologias, o intervalo entre publicações também pode produzir uma distância oscilante. Esses exemplos demonstram possibilidades de equilíbrio. Não há aqui estimação de demanda, previsão sobre a China ou conclusão sobre transição de regime. Para a frente de preferências, a primeira publicação altera a informação doméstica. No exemplo de saturação, as renovações seguintes já não mudam essa margem. A alternativa estrangeira pode continuar mudando.

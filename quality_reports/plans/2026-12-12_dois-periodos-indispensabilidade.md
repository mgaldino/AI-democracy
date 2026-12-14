# Plano: exemplo de dois períodos e a conjectura da indispensabilidade

**Status**: DRAFT. A seção 7.8 foi decidida pelo autor em 12/12/2026 (caminho A, com nova sequência); o estado corrente passou para `quality_reports/plans/2026-12-12_programa-interesses-materiais.md`. A decisão da seção 4 está suspensa.
**Data**: 2026-12-12
**Antecedentes**: `quality_reports/2026-12-11_caminhos-modelo-pergunta-certa.md` (memorando dos caminhos); `model/exemplo_capacidade_disruptiva.md` (exemplo estático, conferido).

## Objetivo

Construir o exemplo de dois períodos escolhido pelo autor em 12/12/2026, desenhado para tratar a conjectura que ele trouxe na mesma mensagem.

## Entrada do autor (12/12/2026, literal)

> Podemos ir com dois períodos, porém, considere o seguinte:
>
> A industrialização favoreceu a democracia de massas por uma combinação de três transformações:
>
> 1. Tornou parte da riqueza das elites menos vulnerável à expropriação.
> 2. Tornou a produção de riqueza dependente da cooperação de grandes contingentes de trabalhadores organizáveis.
> 3. Tornou o financiamento do Estado dependente da atividade econômica de uma parcela ampla da população.
>
> A IA pode reverter as três, inclusive de maneira independente.
> E disso decorre uma conjectura que considero particularmente interessante para um modelo formal:
> A democracia de massas pode depender da distribuição da indispensabilidade econômica entre os cidadãos, mesmo condicionalmente à distribuição da riqueza.
> Isso também explicaria por que uma renda básica universal poderia resolver o problema distributivo e deixar praticamente intacto o problema político. Receber uma transferência de renda e controlar um recurso indispensável à produção conferem poderes de barganha muito diferentes.
> É uma distinção que, inclusive, conversa diretamente com meus modelos de produtividade, poder de barganha e outside options

## 1. Tradução para os objetos do modelo (leitura do agente)

No jogo político do exemplo estático, o proprietário revoga uma regra quando o ganho $G$ supera a oposição $Z$ que os trabalhadores interessados conseguem impor parando a produção. Escrevendo $\kappa$ para qualquer custo de revogar que não venha do papel dos trabalhadores na produção, a regra se sustenta se

$$G \ \le\ Z + \kappa .$$

| Transformação do autor | Objeto | Situação no exemplo conferido |
|---|---|---|
| 1. Riqueza da elite menos vulnerável à expropriação | $G$: o que a maioria consegue tirar da elite sob a regra | Presente só como consequência de $a$: a conta que o mediano quer cobrar do proprietário cresce com a automação. Não há parâmetro próprio |
| 2. Produção depende da cooperação de muitos | $Z$: perda que os interessados impõem parando | Presente e derivada: $d_A = w_A - 1$, $Z \le \beta\Sigma$ |
| 3. Financiamento do Estado depende de muitos | $\kappa$: custo de revogar que vem de o Estado depender dos cidadãos | Ausente: o governante é o proprietário e $\kappa = 0$ |

**Consequência central.** Com $\kappa = 0$, o jogo atual supõe a forma mais forte da conjectura: nada sustenta uma regra além da perda que os interessados impõem na produção. O modelo de Acemoglu e Robinson (2000, 2001) está no extremo oposto: a regra concedida persiste por um custo de reversão dado. Para a conjectura sair como resultado, o modelo precisa de uma fonte de sustentação das regras que seja distinta da produção e que possa, em princípio, favorecer quem só recebe transferência. A transformação 3 é a candidata natural.

**Leitura da transformação 1, a confirmar com o autor.** O agente a leu na linha de Boix (2003) e de Acemoglu e Robinson (2006): capital industrial é mais difícil de tributar do que terra, e por isso a democracia custa menos à elite. A reversão seria a renda da IA concentrada em poucos ativos fixos e visíveis, como a renda do petróleo, o que aumenta o que a elite tem a perder sob regra da maioria.

**Renda básica nos termos do modelo.** Uma transferência incondicional é recebida com ou sem paralisação; ela se cancela na barganha de Nash e não altera $d_j$. No jogo atual, o que a política tira do proprietário é limitado pela perda que os defensores impõem: $\tau\Pi \le \beta\Sigma$, isto é, $\tau \le \beta/(1-\beta)$, para qualquer coalizão de trabalhadores (limite já conferido nas tabelas, rótulo "limite físico").

**Ligação com o paper de produtividade (PowerOutside), a partir do resumo do dashboard, sem leitura do manuscrito.** Lá, a vantagem econômica rende conforme a forma: a parte portátil melhora o desacordo do próprio jogador; a dependência piora o desacordo dos parceiros. A indispensabilidade do cidadão é dependência do proprietário (ou do Estado) em relação a ele. Uma transferência concedida pela contraparte não altera nenhum dos dois pontos de desacordo. Atenção à notação: $\theta$ aqui é a fração do excedente que o proprietário preserva numa paralisação; lá é a parte portátil da produtividade.

**Nomenclatura da literatura.** "Indispensabilidade" corresponde a poder estrutural (Wright 2000; Silver 2003) e a capacidade disruptiva (Usmani 2018), já usados no memorando. Para a transformação 3: contrato fiscal (Bates e Lien 1985; Levi 1988) e Estado rentista (Ross 2001). Przeworski e Wallerstein (1988) tratam da dependência estrutural do Estado em relação ao capital, o caso simétrico.

## 2. Primeira passagem dos dois períodos sobre o jogo atual

**Alcance.** Contas à mão do agente sobre as fórmulas conferidas do exemplo estático. Sem script, sem revisão e sem derivação independente. Não usar como resultado antes da verificação da seção 5.

Parâmetros: $\alpha = 0{,}75$, $\theta = 0{,}5$ ($\beta = 0{,}25$), $c = 1$. Automação de $a_1 = 0{,}5$ no período 1 para $a_2 = 0{,}9$ no período 2. Trabalhadores neutros ao risco; cada trabalhador de $A$ no período 1 tem a mesma probabilidade de ser deslocado; sem desconto.

1. **Deslocamento.** $q = 1 - L_A(a_2)/L_A(a_1) = 0{,}615$ dos trabalhadores de $A$ vão para os serviços. O salário de quem fica passa de 1,25 para 3,25.
2. **Ideal de um trabalhador de $A$.** Das fórmulas conferidas, $1 - w_A/Y = a\alpha\,\big(1 - \beta/L_A(a)\big)$.
3. **Ideal antes de saber quem será deslocado.** A renda esperada no período 2 é $1 + \beta\Sigma_2/L_A(a_1)$, e a alíquota preferida para o período 2 é
   $$\tau^{v} = \max\Big\{0,\ a_2\alpha\Big(1 - \frac{\beta}{L_A(a_1)}\Big)\Big\} = 0{,}394,$$
   positiva sempre que $a_1 < a_0$. É a fórmula do item 2 com o tamanho do grupo de hoje no lugar do de amanhã.
4. **Depois do deslocamento.** Quem fica ganha 3,25, acima da renda média de 3,08, e prefere alíquota zero. O mediano (serviços) prefere 0,675. Sustenta-se zero (resultado conferido).
5. **O grupo não quer barrar a adoção.** Renda esperada no período 2 de um trabalhador de $A$ de hoje: 1,27 sem adoção (salário mais transferência); 1,87 com adoção e sem imposto; 2,10 com adoção e a alíquota $\tau^v$. A parcela do grupo no excedente é constante e o excedente cresce.
6. **O grupo não consegue barrar a adoção.** O ganho do proprietário com a adoção é 1,14 por período (lucro depois do imposto de 0,42 para 1,56). A perda máxima que uma paralisação do período 1 impõe é $\beta\Sigma_1 = 0{,}15$. Sem imposto, a dissuasão só cabe se $\Sigma_2 \le \Sigma_1/(1-\beta)$, isto é, $a_2 \le 0{,}593$, passo que desloca 8% do grupo.
7. **Serviços.** A renda do trabalhador de serviços cai de 1,036 para 1. O grau de automação que ele prefere é interior, perto de 0,8 (interesse de 0,095 em $a = 0{,}7$; 0,121 em 0,8; 0,097 em 0,85; zero em 0,9): ele quer parar a automação onde quem detém as tarefas restantes ainda quer redistribuição. Ele não tem capacidade para defender esse limite, e quem tem prefere mais automação.
8. **Substituir renda de barganha por transferência.** Se a parcela do grupo cai de $\beta$ para $\beta'$ e uma transferência dirigida repõe a renda, o ganho do proprietário em revogá-la é $(\beta-\beta')\Sigma$ e a perda máxima é $\beta'\Sigma$. A reposição só cabe se $\beta' \ge \beta/2$.

**Leitura do agente.** Dois períodos sobre o jogo atual produzem um desejo sem escolha. O grupo indispensável de hoje quer seguro para amanhã (item 3) e não tem instrumento: nada votado hoje vale amanhã ($\kappa = 0$), o grupo ganha com a automação em média (item 5) e a paralisação de um período destrói menos do que a adoção rende (item 6). O proprietário não enfrenta trade-off: adota e deixa de pagar imposto.

## 3. Consequência para as conjecturas do caminho 2 do memorando

- Conjectura 1 ("adotar e compensar com transferências" não se sustenta): confirmada na primeira passagem, por hipótese do jogo ($\kappa = 0$).
- Conjectura 2 (regras de humano na operação escolhidas em equilíbrio): não sai nesta economia. Quem detém as tarefas restantes prefere mais automação; quem quer o limite são os serviços, sem capacidade (item 7). Sairia se a renda agregada do grupo caísse com a automação, o que exige $\theta$ crescente em $a$, ou com aversão ao risco alta.
- Conjectura 3 (propriedade do capital de IA pelos trabalhadores): não testada. Depende de haver algo que proteja a propriedade sem depender dos trabalhadores, isto é, de $\kappa > 0$ com origem definida.

## 4. Decisão aberta: de onde vem o trade-off

Cabe ao autor. As fórmulas da seção 2 são o passo zero de qualquer opção.

### Opção 1. Estado separado do proprietário (transformação 3). Recomendada.

- **O que é.** O governante deixa de ser o proprietário. Uma regra vale enquanto o Estado depender de quem a quer. O cidadão passa a ter duas formas de indispensabilidade: para o proprietário (produção) e para o Estado (contribuição líquida ao orçamento próprio do Estado). No período 1 a maioria escolhe quem financia o Estado; no período 2 isso define de que lado o Estado fica.
- **Exemplo.** Duas sociedades com 90% das tarefas automatizadas e a mesma renda final para todos. Numa, a renda básica e o orçamento do Estado saem de um imposto sobre o lucro da IA. Na outra, o orçamento do Estado sai de imposto pago pelos trabalhadores e só a renda básica sai do lucro.
- **Ganha.** A conjectura vira resultado com teste próprio (rendas iguais, regime diferente). O corolário da renda básica aparece como escolha do eleitor: tributar a IA redistribui mais hoje e torna o Estado dependente do proprietário amanhã. As três transformações ganham objetos separados.
- **Perde.** Um terceiro ator e um segundo imposto. O jogo político muda, e a verificação dessa parte recomeça; a economia conferida fica.
- **Encarece depois.** É preciso dizer o que o proprietário não consegue comprar: se ele puder pagar sozinho a conta do Estado, a indispensabilidade fiscal dos cidadãos é nula. A transformação 1 entra aí (uma elite exposta à expropriação pelo governante quer um Estado que dependa de mais alguém). Risco de virar tipologia de três parâmetros.
- **Critérios de abandono propostos.** (i) Com rendas finais iguais, o regime muda quando muda quem financia o Estado. (ii) A escolha do mediano sobre quem financia o Estado é interior num conjunto aberto de parâmetros. (iii) O resultado sobrevive a o proprietário poder pagar a conta do Estado, ou o exemplo diz em que condição deixa de valer.
- **Situação.** Conjectura do agente, sem conta feita.

### Opção 2. Tecnologia em que o grupo indispensável pode perder com a automação

- **O que é.** A antiga opção B: derivar $\theta$ do grau de substituição entre tarefas, de modo que a parcela do grupo no excedente caia quando a automação avança.
- **Exemplo.** Com 70% de automação a IA cobre 30% das tarefas dos grevistas; com 90%, cobre 80%.
- **Ganha.** Os trabalhadores passam a escolher entre barrar e consentir; o proprietário, entre um salto grande, que escapa da dissuasão (item 6), e passos pequenos, que podem ser barrados. Religa o modelo às duas trajetórias de automação do projeto e atende o critério 1 do memorando por inteiro.
- **Perde.** A conjectura continua sendo hipótese do jogo ($\kappa = 0$). Só a transformação 2 entra. O sinal pode sair de um parâmetro da tecnologia.
- **Encarece depois.** O Estado separado teria de ser acrescentado por cima, numa terceira rodada.

### Opção 3. Dois períodos sobre o jogo atual, sem acréscimo

- **O que é.** Verificar e redigir a seção 2 como está.
- **Exemplo.** A tabela do item 5, com a inversão entre o que o grupo quer antes (39%) e o que sustenta depois (zero).
- **Ganha.** Barata; usa tudo o que está conferido.
- **Perde.** Nenhum agente escolhe; a conjectura fica como hipótese. Na avaliação do agente, não passa no critério do autor de 11/12/2026.

### Decisões já tomadas e provisórias

### Decisão: como seguir depois do exemplo estático
- **Escolha** (autor, 12/12/2026): exemplo de dois períodos, considerando as três transformações e a conjectura da indispensabilidade.
- **Alternativas descartadas**:
  - Refazer primeiro a tecnologia (opção B do memorando): não escolhida; volta como opção 2 acima.
  - Trocar de linha (opção C do memorando): não escolhida.

### Decisão: persistência das regras entre os períodos (provisória do agente, a confirmar)
- **Escolha**: nenhuma persistência dada; o que sustenta uma regra tem de ser derivado (do papel na produção ou da dependência do Estado).
- **Alternativas descartadas**:
  - Custo de reversão $\kappa$ como parâmetro livre, igual nos dois períodos: descartada porque o período 2 vira o jogo estático com um termo a mais, o período 1 não muda quando quem fica não defende, e $\kappa$ sem origem é o que a conjectura do autor nega.
  - Custo de reversão só para regras herdadas no período 2: gera restrição antecipada das eleições no período 1, mas a assimetria entre os períodos não tem justificativa.

## 5. Abordagem depois da decisão

1. Passo zero (qualquer opção): enunciado só com primitivas para a derivação independente dos itens da seção 2; script em `model/`; revisão `review-python` por agente distinto antes de rodar; resultados em `quality_reports/`.
2. Opção escolhida: especificação no papel, com as decisões de desenho e as alternativas descartadas; exemplo numérico; mesma sequência de verificação.
3. `literature-gap` antes de comprometer a linha. Para a opção 1, procurar modelos formais em que o eleitor escolhe a base tributária sabendo que ela define a dependência do Estado (Estado rentista, contrato fiscal).

## 6. Entrada posterior do autor: microinstituições (12/12/2026)

Contexto: o autor pediu opinião sobre o rascunho "Democracia e IA" do Substack dele e a relação com a agenda (parecer em `quality_reports/2026-12-12_proofread-substack-democracia-e-ia.md`, parte C). Em resposta à leitura do agente, escreveu, literal:

> o take away pro repo acho que é mais amplo. A contribuição pode estar justamente em especificar micro-instituições que vão variar por país. Note que micro-instituicão inclui equilíbrio de expectativas.

No rascunho, o autor define microinstituição "em sentido amplo, incluindo algo como cultura ou instituições informais, que envolve expectativas em equilíbrio de comportamentos desejados ou normativamente aceitos". Em nota de rodapé, diz que nos estudos dele o poder de agenda altera o retorno marginal de ter alguém dependente e de ter boas alternativas externas numa barganha, e que "talvez valha a pena integrar uma coisa com a outra".

**Leitura do agente (não adjudicada pelo autor).**

- Microinstituição como equilíbrio de expectativas é compatível com a decisão provisória da seção 4 (nenhuma persistência dada): o que sustenta a regra continua derivado, agora de um equilíbrio. Microinstituição como regra formal dada por país entra como parâmetro; se o resultado for o sinal desse parâmetro, volta o defeito do diagnóstico de 11/12.
- Ponto de entrada no exemplo conferido: a nota supõe que cada grupo age como um só (`model/exemplo_capacidade_disruptiva.md`, seções 5 e 11). A capacidade de parar a produção é estrutural; usá-la depende de cada trabalhador esperar que os outros parem. Dois países com a mesma indispensabilidade podem jogar equilíbrios de defesa diferentes. Conjectura, sem conta feita: a IA encolhe o conjunto de parâmetros em que o equilíbrio de defesa existe e não altera nada onde ele já não era jogado. (A primeira passagem da seção 7 não confirma a conjectura nessa forma nem atende ao critério de abandono abaixo.)
- Consequência para a seção 4: a opção 1 (Estado separado do proprietário) passa a ser um caso de uma classe mais ampla de fontes de sustentação das regras.
- Riscos: equilíbrios múltiplos sem disciplina (a expectativa explica qualquer desfecho); tipologia; vizinhança ocupada pela literatura de democracia autossustentada.
- Critério de abandono proposto pelo agente: o mesmo choque de IA inverte o ordenamento entre duas microinstituições (a que sustenta melhor a democracia na economia industrial sustenta pior sob IA) num conjunto aberto de parâmetros.
- Literatura citada de memória, a conferir: Weingast (1997); Fearon (2011); Przeworski (2005); Myerson (2004, 2008); Calvert (1995); Greif e Laitin (2004).

## 7. Primeira passagem à mão: jogo de esforço com várias unidades de decisão (12/12/2026)

**Pedido do autor (12/12/2026)**: "Sim, faça", em resposta à pergunta do agente "Faço a primeira passagem à mão do jogo de expectativas sobre o exemplo conferido?".

**Status**: conta à mão do agente, conferida por derivação analítica independente (seção 7.7). Sem verificação numérica por script.

**Enunciado usado nas duas derivações**: `quality_reports/2026-12-12_jogo-expectativas-prompt-derivacao.md`. **Derivação independente**: `quality_reports/2026-12-12_jogo-expectativas-verificacao-analitica.md`.

### 7.1 O que muda em relação ao exemplo conferido

O exemplo (`model/exemplo_capacidade_disruptiva.md`, seção 5) supõe que o grupo $A$ escolhe um único esforço. Aqui o grupo é dividido em unidades de decisão que escolhem o esforço ao mesmo tempo, cada uma comparando o próprio custo com o próprio interesse. Tudo o mais é o exemplo: $Y$, $L_A$, $w_A$, $\Pi$, $d_A = w_A - 1$, $G = \tau\Pi$, custo $\tfrac{c}{2}e^2$ por trabalhador, pago antes da decisão do proprietário, e

$$V_A(\tau) = \tau\,(Y - w_A) - \tfrac{1}{2}\tau^2 Y .$$

Notação: $r = (1-\beta)/\beta$, de modo que $\rho = r^2$ e $G = r\,\tau\,L_A d_A$. O símbolo $\kappa$ fica reservado à persistência da seção 1.

### 7.2 Jogo 1: oposição aditiva

$\nu = L_A/m$ unidades idênticas de massa $m$. A unidade $i$ escolhe $e_i \in [0,1]$; $Z = \sum_i m\,d_A\,e_i$. O proprietário retira a proposta se $G \le Z$, isto é, se $\sum_i e_i \ge \nu r \tau$.

**Equilíbrios de Nash em estratégias puras.**

- *Restrição implementada.* Esforço positivo de quem não muda o desfecho é custo perdido, logo o único perfil possível é $e = 0$. Ele é equilíbrio se nenhuma unidade dissuade sozinha: $\nu r\tau > 1$ (não cabe no período) ou $V_A < \tfrac{c}{2}(\nu r \tau)^2$ (não compensa).
- *Restrição retirada.* $\sum_i e_i = \nu r\tau$ exatamente (com folga, quem se esforça reduz o esforço). Cada unidade com $e_i > 0$ é pivotal e fica se $V_A \ge \tfrac{c}{2}e_i^2$. O conjunto de equilíbrios é $\{e : \sum_i e_i = \nu r \tau,\ 0 \le e_i \le \min\{1, \sqrt{2V_A/c}\}\}$, não vazio se e só se $r\tau \le 1$ e $V_A \ge \tfrac{c}{2}r^2\tau^2$.

**Fronteiras.**

$$\text{existe equilíbrio de defesa} \iff \tau \le \bar\tau(a) = \min\left\{\frac{2(Y - w_A)}{Y + c\rho},\ \frac{\beta}{1-\beta}\right\},$$

$$\text{todo equilíbrio em estratégias puras é de defesa} \iff \tau \le \underline\tau(a,\nu) = \min\left\{\frac{2(Y - w_A)}{Y + c\rho\,\nu^2},\ \frac{\beta}{(1-\beta)\,\nu}\right\},$$

as duas iguais a zero se $w_A \ge Y$.

- $\bar\tau$ é a fronteira do exemplo conferido e independe de $\nu$: o perfil simétrico minimiza o maior esforço individual.
- Para $\underline\tau < \tau \le \bar\tau$ existem os dois equilíbrios. Com $\nu = 1$ a faixa desaparece (é o exemplo); com trabalhadores atomizados ($\nu \to \infty$), $\underline\tau \to 0$ e a ausência de defesa é equilíbrio para toda alíquota positiva.
- Quando os primeiros termos restringem, $\underline\tau/\bar\tau = (Y + c\rho)/(Y + c\rho\nu^2)$.
- Com unidades de tamanhos diferentes, $\underline\tau$ depende só da maior: $\nu$ é o inverso da participação da maior unidade no grupo. Se $L_A < m$, vale $\nu = 1$.
- **Estratégias mistas** (apontado pela derivação independente, conferido pelo agente). Abaixo de $\underline\tau$ existe um equilíbrio misto simétrico do tipo dilema do voluntário: cada unidade dissuade sozinha com probabilidade $p$, com $(1-p)^{\nu-1} = q = \tfrac{c}{2}(\nu r\tau)^2/V_A$, e a restrição é implementada com probabilidade $q^{\nu/(\nu-1)}$. Em $a = 0{,}5$, $\tau = 0{,}004$: $q = 0{,}830$ e a probabilidade é 0,78.

**Eleitor mediano.** Antecipando o jogo, em estratégias puras, a alíquota é $\min\{\tau_{\text{mediano}}, \bar\tau\}$ se a expectativa é de defesa e $\min\{\tau_{\text{mediano}}, \underline\tau\}$ se a expectativa é de ausência de defesa. No painel $\theta = 0{,}5$ do exemplo, em que a dissuasão restringe em todo o intervalo, a alíquota do exemplo é $\bar\tau$, que fica dentro da faixa de equilíbrios múltiplos para todo $\nu > 1$.

### 7.3 Jogo 2: tarefas complementares

$K \ge 2$ equipes de massa $L_A/K$. A produção para quando pelo menos uma equipe está parada, e as paralisações podem ser escalonadas: $Z = \beta\Sigma\cdot\min\{1, \sum_k e_k\}$. A proposta é retirada se $\sum_k e_k \ge r\tau$, com $r\tau \le 1$.

- *Restrição implementada.* Só $e = 0$. É equilíbrio se nenhuma equipe dissuade sozinha: $V_A < \tfrac{c}{2}r^2\tau^2$ ou $r\tau > 1$, isto é, $\tau > \bar\tau(a)$. A comparação por trabalhador é a do exemplo porque a equipe paga o custo e recebe o interesse só dos seus membros. Essa fronteira vale para qualquer função de custo do esforço.
- *Restrição retirada.* $\sum_k e_k = r\tau$, com $e_k \le \sqrt{2V_A/c}$. Existe se e só se $r\tau \le 1$ e $V_A \ge \tfrac{c}{2}r^2\tau^2/K^2$:

$$\tau \le \bar\tau_K(a) = \min\left\{\frac{2(Y - w_A)}{Y + c\rho/K^2},\ \frac{\beta}{1-\beta}\right\}.$$

- Para $\tau \le \bar\tau$, todo equilíbrio em estratégias puras é de defesa. Para $\bar\tau < \tau \le \bar\tau_K$ há os dois equilíbrios; a defesa exige que pelo menos duas equipes dividam a paralisação. Para $\tau > \bar\tau_K$, só a ausência de defesa.
- Abaixo de $\bar\tau$ também existe o equilíbrio misto do dilema do voluntário, agora entre equipes: $(1-p)^{K-1} = \tfrac{c}{2}r^2\tau^2/V_A$.
- Quando $K \to \infty$, o primeiro termo tende a $2(1 - w_A/Y)$, a alíquota em que $V_A = 0$.
- Se as paralisações só valem quando simultâneas, a fração parada é $\max_k e_k$, e as duas fronteiras coincidem com $\bar\tau$. Sobra a multiplicidade sobre qual equipe para.
- Ordenação geral: $\underline\tau \le \bar\tau \le \bar\tau_K$. Os multiplicadores de $c\rho$ no denominador são $\nu^2$, $1$ e $1/K^2$; os expoentes vêm do custo quadrático.

### 7.4 Números

$\alpha = 0{,}75$, $\theta = 0{,}5$ ($\beta = 0{,}25$, $r = 3$, $\rho = 9$), $c = 1$, $m = 0{,}15$. Contas à mão, iguais nas duas derivações.

| $a$ | $Y$ | $L_A$ | $w_A$ | $\nu$ | $\underline\tau$ | $\bar\tau$ | $\underline\tau/\bar\tau$ | $\bar\tau_K$, $K=2$ |
|---|---|---|---|---|---|---|---|---|
| 0,30 | 1,2903 | 0,6774 | 1,1071 | 4,516 | 0,00198 | 0,03560 | 0,056 | 0,1035 |
| 0,50 | 1,6000 | 0,6000 | 1,2500 | 4,000 | 0,00481 | 0,06604 | 0,073 | 0,1818 |
| 0,70 | 2,1053 | 0,4737 | 1,5833 | 3,158 | 0,01136 | 0,09400 | 0,121 | 0,2397 |
| 0,80 | 2,5000 | 0,3750 | 2,0000 | 2,500 | 0,01702 | 0,08696 | 0,196 | 0,2105 |
| 0,85 | 2,7586 | 0,3103 | 2,4167 | 2,069 | 0,01657 | 0,05816 | 0,285 | 0,1366 |
| 0,88 | 2,9412 | 0,2647 | 2,8333 | 1,765 | 0,00696 | 0,01806 | 0,386 | 0,0415 |

- $\bar\tau$ atinge o máximo em $a = (120 - 8\sqrt{10})/129 \approx 0{,}734$ (valor 0,0953) e $\underline\tau$ perto de $a = 0{,}826$ (valor 0,0178). As duas chegam a zero em $a_0 = 8/9$.
- Os tetos de viabilidade ($\beta/(1-\beta) = 1/3$ e $1/(3\nu)$) não restringem em nenhuma linha do jogo 1. No jogo 2 com $K = 4$ o teto $1/3$ restringe em $a = 0{,}7$.
- O exemplo numérico tem $\beta = 1 - \alpha$, o que simplifica $w_A$. Falta repetir com outro par.

### 7.5 Leitura do agente (não adjudicada pelo autor)

1. **A fronteira do exemplo conferido serve de referência nos dois jogos.** Com oposição aditiva, $\bar\tau$ é a maior alíquota para a qual existe equilíbrio de defesa. Com tarefas complementares, é a maior alíquota para a qual todo equilíbrio em estratégias puras é de defesa.
2. **A diferença entre países cabe na faixa entre as fronteiras.** Em $a = 0{,}5$ com quatro unidades, um país com expectativa de defesa sustenta 0,066 e um país com a expectativa contrária sustenta no máximo 0,0048, com a mesma tecnologia e a mesma indispensabilidade.
3. **A conjectura da seção 6 não se confirma na forma em que foi escrita.** A existência do equilíbrio de defesa varia com $a$ exatamente como no exemplo, pelo interesse $V_A$. O efeito da automação sobre a faixa de equilíbrios múltiplos passa por $\nu(a)$, ou seja, pela hipótese sobre o tamanho da unidade de decisão. Com $m$ fixo, o grupo encolhe, cada unidade pesa mais e a faixa estreita ($\underline\tau/\bar\tau$ vai de 0,056 a 0,386): a automação facilita a coordenação e aproxima os países. Com unidades que encolhem junto com o grupo ($\nu$ constante), a razão quase não se move. O sinal repete a hipótese sobre $m$, que é o defeito do diagnóstico de 11/12.
4. **O critério de abandono proposto na seção 6 não é atendido.** $\underline\tau \le \bar\tau$ para todo $a$; as duas curvas não se cruzam.
5. **A estrutura do jogo 1 é a de um bem público com ponto de provisão**, e a multiplicidade é resultado conhecido (Palfrey e Rosenthal 1984; Bagnoli e Lipman 1989; o dilema do voluntário é de Diekmann 1985; todos citados de memória, a conferir).
6. **O que vem da produção é a tecnologia de agregação da paralisação.** Em estratégias puras, com oposição aditiva a expectativa ameaça o que o grupo unido sustenta, e com tarefas complementares ela só acrescenta alíquotas acima de $\bar\tau$. Conjectura, sem conta feita: uma IA que cobre as tarefas de quem para (o $\theta$ crescente em $a$ que a seção 11 do exemplo lista como limite) faz com que uma equipe sozinha deixe de bastar e várias tenham de parar juntas. Nesse caso a ausência de defesa passa a ser equilíbrio em estratégias puras para alíquotas em que antes não era, e a microinstituição se torna decisiva por efeito da IA. A ressalva é o equilíbrio misto de 7.3: mesmo com tarefas complementares há falha de coordenação sobre qual equipe para.

**O que esta passagem não cobre**: quem propõe (o proprietário continua proponente por hipótese, ponto ligado à nota do autor sobre poder de agenda); dois períodos; regra de seleção; carona dentro de cada unidade.

### 7.6 Decisões de desenho desta passagem

Escolhas provisórias do agente. O autor não as confirmou.

#### Decisão: unidade de decisão
- **Escolha**: unidades idênticas de massa fixa $m$ (jogo 1) e $K$ equipes de mesma massa (jogo 2), cada uma agindo como um só jogador.
- **Alternativas descartadas**:
  - Trabalhadores atomizados: descartada porque a ausência de defesa é equilíbrio para toda alíquota e nada depende de $a$.
  - Unidades proporcionais ao grupo ($\nu$ constante): mantida como comparação; a razão entre as fronteiras quase não varia com $a$.

#### Decisão: conceito de solução
- **Escolha**: equilíbrio de Nash em estratégias puras, sem regra de seleção; o resultado é enunciado sobre o conjunto de equilíbrios. O equilíbrio misto simétrico está registrado em 7.2 e 7.3.
- **Alternativas descartadas**:
  - Jogos globais para obter unicidade: não retomada; é a linha abandonada do modelo v2.
  - Seleção por dominância de risco ou de Pareto: não derivada nesta passagem.

#### Decisão: agregação da paralisação
- **Escolha**: dois casos, aditivo e complementar com paralisações escalonadas.
- **Alternativas descartadas**:
  - Complementar com paralisações simultâneas (fração parada igual ao máximo): reproduz a fronteira do exemplo sem faixa de multiplicidade em estratégias puras; registrada em 7.3.

### 7.7 Comparação com a derivação independente

Agente Claude distinto, a partir do enunciado, sem acesso a este plano nem à nota do exemplo, sem código.

| Item | Situação |
|---|---|
| Jogo 1: conjunto de equilíbrios puros; $\bar\tau$ independente de $\nu$; $\underline\tau(a,\nu)$ | Coincide |
| Razão entre as fronteiras (a derivação independente reporta o inverso, de 17,96 a 2,59) | Coincide |
| Tabela de 7.4, seis pontos | Coincide em todas as casas reportadas |
| Máximos: 0,7341 (forma fechada) e 0,826 | Coincide na precisão da conta à mão do agente (0,735 e 0,83) |
| Jogo 2: $\bar\tau$ como fronteira inferior, $\bar\tau_K$ como superior | Coincide |
| Jogo 2, $K = 2$ e $K = 4$ nos seis pontos | Calculados pela derivação independente; refeitos pelo agente, coincidem |
| Variante com paralisações simultâneas | Coincide; as duas derivações chegaram a ela separadamente |

Objeções da derivação independente, conferidas pelo agente contra as primitivas:

| Objeção | Situação |
|---|---|
| "Todo equilíbrio é de defesa" abaixo de $\underline\tau$ vale só em estratégias puras; existe o equilíbrio misto do dilema do voluntário | Confirmada (conta refeita). Incorporada a 7.2, 7.3 e 7.5 |
| Em todo equilíbrio de defesa $Z = G$ exato e todo contribuinte é pivotal; o desempate do proprietário é necessário para a existência; ruído em $G$ ou $Z$ desfaz as fronteiras | Confirmada. Limite não resolvido |
| A variação de $\bar\tau$ com $a$ vem só de $V_A$ | Confirmada; já constava do exemplo (seção 8) |
| O efeito de $a$ sobre $\underline\tau$ depende de $m$ fixo em massa absoluta, sem microfundamento; $m$ e $K$ são parâmetros livres de organização | Confirmada. Leitura 3 |
| Custo afundado com dano condicional: o custo é pago em qualquer desfecho e a perda só ocorre se a paralisação acontece; como ameaça, falta crédito | Confirmada. Herdada da hipótese de solução do exemplo (seção 5). Não resolvida |
| A vantagem do jogo 2 na fronteira superior é reescala de custo embutida na definição de $Z$; os fatores $\nu^2$ e $1/K^2$ vêm do custo quadrático | Confirmada para $\bar\tau_K$. A fronteira inferior do jogo 2 não depende da forma do custo |
| O jogo 2 supõe coordenação de calendário das paralisações | Confirmada. Variante simultânea em 7.3 |
| Sensibilidade a "perda igual a $\beta\Sigma$": com perda igual ao lucro, $\bar\tau(0{,}5) = 0{,}269$ | Confirmada (conta refeita). Decisão de desenho do exemplo |
| $\nu$ não inteiro em cinco dos seis pontos; o enunciado deveria fixar a partição | Confirmada. As fórmulas valem com $\nu$ real quando há unidades de massa $m$ e uma residual |
| Exemplo com $\beta = 1 - \alpha$ | Registrada em 7.4; repetição pendente |

### 7.8 Decisão aberta: o que fazer com a camada de expectativas

A decisão é do autor. Três caminhos, com o que cada um ganha e custa.

**A. Derivar o canal da cobertura das tarefas de quem para.** Especificar uma tecnologia em que a IA cobre as tarefas de equipes paradas, de modo que o número de equipes que precisam parar juntas dependa de $a$. Recomendada pelo agente, como passagem à mão do tamanho desta.
- Ganha: o efeito da IA sobre o papel da expectativa sairia da produção. Previsão por país: antes da IA a defesa se sustenta com uma equipe; depois, depende da expectativa de ação conjunta.
- Custa: a relação entre cobertura e $a$ precisa de microfundação; se for imposta, volta o parâmetro livre. O resultado é sobre conjuntos de equilíbrios e herda o equilíbrio misto e o fio de navalha de 7.7.
- Encarece depois: compromete o paper com enunciados sobre conjuntos de equilíbrios ou com uma regra de seleção.
- Critério de abandono: o número de equipes que precisam parar juntas não sai da tecnologia de tarefas.

**B. Manter unidades idênticas e acrescentar uma regra de seleção** (dominância de risco, por exemplo).
- Ganha: previsão única por país.
- Custa: a estática comparativa em $a$ continua vindo da hipótese sobre o tamanho da unidade (leitura 3).
- Encarece depois: aproxima o modelo da linha de jogos globais já abandonada.

**C. Deixar a expectativa de lado e decidir a seção 4.** A microinstituição entra como regra formal (quem propõe; Estado separado do proprietário).
- Ganha: caminho mais curto até o exemplo de dois períodos; na opção 1 da seção 4 já há um agente com trade-off (o eleitor que escolhe a base tributária).
- Custa: a parte da ideia do autor que trata de expectativas fica fora do modelo.
- Encarece depois: reintroduzir expectativas num modelo de dois períodos já especificado exige refazer a verificação.

## Arquivos a modificar

- [ ] `model/exemplo_dois_periodos.md` (novo): especificação e resultados
- [ ] `model/verificar_exemplo_dois_periodos.py` (novo): verificação numérica
- [ ] `quality_reports/` (novos): enunciado da derivação, derivação independente, revisão do script, tabelas
- [ ] `quality_reports/2026-12-11_caminhos-modelo-pergunta-certa.md`: estado

## Verificação

- [ ] Derivação independente coincide com as fórmulas da seção 2
- [ ] Script revisado (grau A) antes de rodar; comparações numéricas sem falha
- [ ] Critérios de abandono da opção escolhida avaliados um a um
- [x] Seção 7: derivação independente coincide com as fórmulas e os números (12/12/2026)
- [ ] Seção 7: verificação numérica por script (não feita)

## Literatura

Já registrada no memorando (seção 5): Usmani (2018); Wright (2000); Acemoglu e Robinson (2001, "Inefficient Redistribution"); Bell e Korinek (2023); Kulveit et al. (2025); Korinek e Lockwood (2026).

Citadas de memória nesta sessão, a conferir antes de entrar em qualquer texto: Boix (2003); Acemoglu e Robinson (2006); Bates e Lien (1985); Levi (1988); Ross (2001); Dunning (2008); Przeworski e Wallerstein (1988); Silver (2003); Powell (2006); Dixit e Londregan (1995); Drago e Laine (2025, "The Intelligence Curse").

## Estado

1. **Situação atual.** O autor escolheu o exemplo de dois períodos e trouxe a conjectura da indispensabilidade (12/12/2026). O agente traduziu a conjectura para o modelo (seção 1) e fez à mão a primeira passagem dos dois períodos (seção 2), ainda sem verificação. No mesmo dia o autor propôs que a contribuição esteja em especificar microinstituições que variam por país, incluindo equilíbrios de expectativas (seção 6). A primeira passagem à mão do jogo de esforço com várias unidades de decisão está na seção 7, conferida por derivação analítica independente e sem script: a fronteira do exemplo estático se mantém como referência, a expectativa abre uma faixa de equilíbrios múltiplos, e o efeito da automação sobre essa faixa repete a hipótese sobre o tamanho da unidade de decisão. A conferência do exemplo estático no Codex com `gpt-6.3-astra` segue pendente (modelo recusado na conta).
2. **Decisões.** Seção 4, "Decisões já tomadas e provisórias"; seção 7.6 (provisórias do agente, desta passagem).
3. **Próximos passos.** O autor escolheu o caminho A da seção 7.8 e definiu uma sequência em quatro passos para o paper 1 (12/12/2026): seguir pelo plano `quality_reports/plans/2026-12-12_programa-interesses-materiais.md`. A escolha entre as opções 1, 2 e 3 da seção 4 e a leitura da transformação 1 ficam suspensas até o autor dizer onde os dois períodos entram na nova sequência.
4. **Arquivos a ler na retomada.** Este plano; `model/exemplo_capacidade_disruptiva.md`; `quality_reports/2026-12-11_caminhos-modelo-pergunta-certa.md` (seção "Estado" e caminho 2); `quality_reports/2026-12-12_jogo-expectativas-verificacao-analitica.md`.

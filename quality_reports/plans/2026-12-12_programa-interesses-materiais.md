# Plano: paper 1, interesses materiais (sequência do autor de 12/12/2026)

**Status**: APPROVED quanto à sequência (definida pelo autor). Passos 1 e 2 em primeira passagem; passo 3 com especificações candidatas propostas em 14/12/2026, aguardando a escolha do autor; passo 4 não iniciado.
**Data**: 2026-12-12
**Antecedentes**: `quality_reports/plans/2026-12-12_dois-periodos-indispensabilidade.md` (conjectura da indispensabilidade, entrada sobre microinstituições na seção 6, primeira passagem do jogo de expectativas na seção 7); `quality_reports/2026-12-11_caminhos-modelo-pergunta-certa.md` (memorando dos caminhos); `model/exemplo_capacidade_disruptiva.md` (exemplo estático conferido).

## Objetivo

Construir, em quatro passos, o modelo do primeiro paper: o que os interesses materiais e a tecnologia determinam sobre a sustentação das eleições quando a IA avança. A variação de microinstituições entre países fica para um segundo paper.

## Entrada do autor (12/12/2026, literal)

Em resposta às três opções da seção 7.8 do plano anterior:

> Ok, podemos ir da opção A. Mas acho que a sequência deve ser. Começar com o modelo em que tudo é unido. Aí introduzir a divisão dos trabaljhadores e ver como fica. É uma extensão do modelo básico. Depois, quero outra variação, que é a divisão na elite. Há dois tipos de empresas: as que produzem algoritmo de IA, e as que consomem. Tem que ter algum modelo simples que faça a concentração de riqueza se concentrar upstream, não downstream (pode depender de um prâmetro, e aí podemos variar se a concentração aumenta upstream ou nao), e ver tbm como isso impacta a divisão entre elites. E depois juntar tudo, com elites divididas e trabalhadores divididos. Falta micro-insttiuição nas elites, mas pode ficar temporariamente pra depois. Nos termos do texto, podemos começar com macro interesses materiais, e num segundo paper ficar variando as micro-instituições (inclusive variar entre paises na linha do texto etc.).

"O texto" é o rascunho "Democracia e IA" do Substack do autor (parecer em `quality_reports/2026-12-12_proofread-substack-democracia-e-ia.md`).

## Sequência

| Passo | Conteúdo (autor) | Situação |
|---|---|---|
| 1 | Modelo em que tudo é unido: um proprietário, trabalhadores do setor $A$ agindo como um só | Primeira passagem em `model/exemplo_substituicao_e_divisao.md`, conferida por derivação independente e por script (1275 comparações sem falha, 14/12/2026) |
| 2 | Divisão dos trabalhadores, como extensão do modelo básico | Idem, na mesma nota |
| 3 | Divisão da elite: empresas que produzem o algoritmo de IA e empresas que o consomem; modelo simples em que um parâmetro define se a riqueza se concentra a montante ou a jusante; efeito sobre a divisão entre elites | Especificações candidatas propostas em 14/12/2026 (seção do passo 3 abaixo); aguarda a escolha do autor |
| 4 | Tudo junto: elites divididas e trabalhadores divididos | Não iniciado |
| Depois | Microinstituição nas elites | Adiado pelo autor |
| Paper 2 | Variação das microinstituições, inclusive entre países | Adiado pelo autor |

## Leitura do agente (não adjudicada pelo autor)

- **O caminho A exige mexer na tecnologia.** "A IA cobre as tarefas de quem para" é uma hipótese sobre o que o proprietário preserva numa paralisação. É a antiga opção B do memorando (opção 2 da seção 4 do plano anterior), que o autor não havia escolhido em 12/12. A escolha de hoje a traz para dentro do passo 1. O memorando registrava três custos dela: o sinal do resultado pode repetir o sinal do parâmetro de substituição; nenhum agente enfrenta trade-off nessa etapa; IA sem custo marginal com tarefas substituíveis exige uma restrição. A especificação dos passos 1 e 2 responde ao terceiro com um custo de substituição $\chi > 1$ por unidade de trabalho; os dois primeiros são avaliados na nota do modelo.
- **Onde ficam as expectativas no paper 1.** Leitura do agente: o paper 1 reporta o que a tecnologia e os interesses determinam, isto é, o intervalo de alíquotas sustentáveis (a maior com equilíbrio de defesa e a maior em que todo equilíbrio em estratégias puras é de defesa). Qual ponto do intervalo cada país joga é assunto do paper 2.
- **Dois períodos.** A sequência de hoje não menciona o exemplo de dois períodos nem a decisão da seção 4 do plano anterior (de onde vem o trade-off). O agente as trata como suspensas até o autor dizer onde entram. O problema que motivou os dois períodos continua: no modelo estático, se o proprietário puder pagar ao grupo que defende as eleições, nenhuma alíquota positiva se sustenta (`model/exemplo_capacidade_disruptiva.md`, seção 7).

## Passo 3: especificações candidatas para a divisão da elite (proposta do agente, 14/12/2026)

O autor respondeu "Sim, passo 3" em 14/12/2026 à pergunta sobre seguir com o jogo de dissuasão como está. Esta seção substitui o esboço anterior. As contas são à mão, do agente, sem conferência independente; servem para o autor escolher a especificação, e a derivação completa vem depois da escolha.

### 3.1 Estrutura comum

- Um produtor do algoritmo ($U$, a montante) e uma firma usuária ($D$, a jusante), que emprega os trabalhadores do setor $A$ e negocia o salário com eles como no passo 1. Trabalhadores unidos neste passo.
- O imposto $\tau$ recai sobre os dois lucros. O ganho de cada um com a restrição das eleições é $\tau$ vezes o próprio lucro.
- A paralisação atinge $D$ como no passo 1. O que ela faz com $U$ depende de como $U$ é pago. É a decisão de desenho deste passo.

| Forma de pagamento de $U$ | Efeito da paralisação sobre $U$ | Divisão entre as elites |
|---|---|---|
| Participação no lucro de $D$ | Perde na mesma proporção que $D$ | Nenhuma: é o modelo unido para qualquer regra de decisão entre elites |
| Taxa fixa | Nenhum | Permanente: $U$ sempre quer a restrição; $D$ recua quando a oposição supera o ganho dela |
| Preço por uso | Perde quando a produção para; ganha quando $D$ substitui os parados, porque vende a IA que os substitui | Nula até um limiar derivado, presente depois dele |

### 3.2 Regra de decisão entre as elites: três casos de referência

O autor adiou a microinstituição nas elites. Leitura do agente, a confirmar: o passo 3 reporta o resultado sob três regras de referência, sem escolher uma, como o passo 2 reporta um intervalo sem escolher a expectativa.

- **Conjunta**: as elites decidem como uma só, com transferências entre si. A restrição fica se o ganho somado supera a perda somada.
- **Veto**: a restrição precisa das duas. Basta aos trabalhadores fazer uma delas recuar.
- **Basta uma**: a restrição fica se pelo menos uma a quer manter.

### 3.3 Opção 1: taxa fixa, com a parcela a montante $\phi$ como parâmetro

$U$ recebe $\phi\Pi$ e $D$ fica com $(1-\phi)\Pi$; salários, $\Pi$, $D$ e $r$ são os do passo 1. A paralisação custa a $D$ o mesmo fluxo do passo 1 e nada a $U$.

- Conjunta: a fronteira do passo 1, $\bar\tau$.
- Veto: os trabalhadores precisam de $e = (1-\phi)r\tau$, e a fronteira é $\min\{2(Y-w_A)/(Y + c(1-\phi)^2r^2),\ 1/((1-\phi)r)\}$, crescente em $\phi$.
- Basta uma: nenhuma alíquota positiva se sustenta, para qualquer $\phi > 0$.

Maior alíquota sustentável em cada regra, com $\phi = 0{,}6$, $\chi = 2{,}5$, $\alpha = 0{,}75$, $c = 1$ (o ideal do mediano é 0,0625 em $a = 0{,}5$ e 0,6 em $a = 0{,}8$):

| $a$ | Conjunta | Veto | Basta uma |
|---|---|---|---|
| 0,50 | 0,0769 | 0,1136 | 0 |
| 0,80 | 0,0705 | 0,2725 | 0 |

Leitura do agente: o resultado repete a regra de decisão. A concentração a montante ajuda a redistribuição se $D$ tem veto e a elimina se $U$ decide sozinho. No passo 4, a divisão dos trabalhadores entra só como mudança de escala das fórmulas do passo 2 (o ganho a superar passa de $\tau\Pi$ a $\tau(1-\phi)\Pi$).

### 3.4 Opção 2: preço por uso $p$, o mesmo para todo uso da IA

$U$ vende a IA a $p < 1$ por unidade. Uma unidade faz uma unidade de trabalho nas tarefas automatizadas; substituir um trabalhador nas tarefas restantes exige $\gamma > 1$ unidades. O custo de substituição do passo 1 passa a ser $\chi = \gamma p$, e o excedente que $D$ e os trabalhadores dividem passa a $(1-p)\Sigma$. A receita de $U$ é $p\Sigma$.

- Limiar entre os regimes: $a_\chi(p) = \dfrac{\gamma p - 1}{p(\gamma - 1)}$, crescente em $p$.
- Regime de gargalo: $w_A = 1 + \dfrac{(1-p)a}{2(1-a)}$, $\Pi_D = (1-p)\Sigma/2$. A paralisação para a produção, e cada elite perde o próprio lucro inteiro enquanto ela dura. As duas recuam se $e \ge \tau$. As três regras dão a mesma fronteira, $2(Y-w_A)/(Y+c)$. A parcela de $U$ na renda das elites é $2p/(1+p)$.
- Regime de substituição: $w_A = (1+\gamma p)/2$, $\Pi_D = (1-p)\Sigma - \tfrac{\gamma p-1}{2}L_A$. A paralisação custa a $D$ o fluxo $\tfrac{\gamma p-1}{2}L_A$ e rende a $U$ o fluxo $\gamma p L_A$.
  - Veto: fronteira $\min\{2(Y-w_A)/(Y + c\,r_D^2),\ 1/r_D\}$, com $r_D = \Pi_D/(\tfrac{\gamma p-1}{2}L_A)$.
  - Basta uma: zero, porque $U$ nunca recua.
  - Conjunta: zero, porque a paralisação aumenta a renda somada das elites em $w_A L_A$ (a folha salarial deixa de ser paga, e o pagamento pela IA é transferência entre elas).

Com $p = 0{,}5$ e $\gamma = 5$ (o mesmo $\chi = 2{,}5$), $a_\chi(p) = 0{,}75$; as três últimas colunas são a maior alíquota sustentável em cada regra:

| $a$ | $w_A$ | $\Pi_D$ | Receita de $U$ | Ideal do mediano | Conjunta | Veto | Basta uma |
|---|---|---|---|---|---|---|---|
| 0,50 | 1,25 | 0,150 | 0,300 | 0,219 | 0,269 | 0,269 | 0,269 |
| 0,80 | 1,75 | 0,469 | 0,750 | 0,600 | 0 | 0,284 | 0 |

Leitura do agente:

1. Um único preço liga os dois temas do paper. $p$ alto concentra a renda a montante e encarece a substituição: adia o limiar em que os trabalhadores ficam substituíveis. $p$ baixo concentra a renda a jusante e antecipa esse limiar.
2. As elites têm o mesmo interesse até $a_\chi(p)$ e interesses opostos depois: a paralisação passa de perda a receita para $U$. A divisão entre elites liga no mesmo limiar em que a capacidade dos trabalhadores atinge o pico.
3. Em duas das três regras a alíquota sustentada cai a zero de uma vez em $a_\chi(p)$; no passo 1 ela cai aos poucos.
4. Abre um trade-off para um agente, a conferir: se $U$ escolhe $p$ até um teto, pode valer a pena cobrar menos para tornar os trabalhadores substituíveis e escapar do imposto. Conta rápida com $\gamma = 5$, teto 0,6 e $a = 0{,}7$, na regra "basta uma": com $p = 0{,}6$ a alíquota é 0,41 e $U$ fica com 0,353 por unidade de excedente; com $p$ logo abaixo de 0,4545 a alíquota é zero e $U$ fica com 0,4545. Na regra de veto o mesmo corte de preço não compensa nesse ponto.
5. No passo 4 a divisão dos trabalhadores interage com a da elite: uma paralisação parcial, que $D$ cobre comprando IA, é receita para $U$; uma paralisação geral, que para a produção, é perda.

Fragilidades: (a) reinterpreta $\chi$ como preço vezes ineficiência, e o salário no regime de gargalo muda (o excedente negociado é $(1-p)\Sigma$); os passos 1 e 2 valem como estão para $\chi$ dado, e a nota teria de ser relida com o novo excedente. (b) Com custo de recurso nulo para a IA, uma elite integrada nunca empregaria os trabalhadores no regime de substituição; eles estão empregados porque o preço cobrado por $U$ torna a substituição cara para $D$. Um custo de computação positivo por unidade de IA (um parâmetro a mais) remove isso. (c) O preço linear e único faz trabalho: com tarifa em duas partes, $U$ cobraria o uso a custo e extrairia por taxa fixa, e voltaria a opção 1 com substituição barata. A defesa empírica é que a IA é vendida por uso.

### 3.5 Recomendação do agente

Opção 2 como especificação principal, com a opção 1 calculada ao lado como referência (custa uma linha de álgebra) e a participação no lucro citada como o caso sem divisão. Razão: a opção 2 é a única em que a divisão entre elites é derivada, em que há candidato a agente com trade-off e em que o passo 4 não é mudança de escala.

### 3.6 Fora deste passo

- De onde sai o parâmetro ($\phi$ ou $p$): o autor disse que pode ser um parâmetro a variar. O agente o trata como exógeno, lido como o teto dado por uma alternativa aberta ou pelo número de produtores.
- Alcance do imposto: a linha de base supõe que o imposto alcança os dois lucros igualmente. Lucro a montante fora do alcance do imposto doméstico (produtor estrangeiro) é variação entre países, assunto do paper 2.

## Decisões

### Decisão: o que fazer com a camada de expectativas
- **Escolha** (autor, 12/12/2026): caminho A da seção 7.8 do plano anterior, derivar o canal da IA que cobre as tarefas de quem para.
- **Alternativas descartadas**:
  - B, manter unidades idênticas e acrescentar regra de seleção: não escolhida; o autor não registrou a razão. Custo apontado pelo agente: a estática comparativa em $a$ continuaria vindo da hipótese sobre o tamanho da unidade de decisão.
  - C, deixar a expectativa de lado e decidir a seção 4: não escolhida; o autor não registrou a razão.

### Decisão: sequência e divisão em dois papers
- **Escolha** (autor, 12/12/2026): modelo unido; divisão dos trabalhadores; divisão da elite entre quem produz e quem consome o algoritmo; os dois juntos. Paper 1 trata de interesses materiais; paper 2 varia as microinstituições, inclusive entre países.
- **Alternativas descartadas**:
  - Especificar microinstituições que variam por país já no primeiro paper (ideia do próprio autor, registrada na seção 6 do plano anterior): adiada para o segundo paper.
  - Microinstituição nas elites no paper 1: adiada ("pode ficar temporariamente pra depois").

### Decisão: jogo de dissuasão nos passos 3 e 4
- **Escolha** (autor, 14/12/2026): segue como está ("Sim, passo 3"). A objeção do custo da paralisação fica escrita como condição de alcance dos resultados.
- **Alternativas descartadas**:
  - Rever o estágio de dissuasão antes do passo 3: não escolhida; o autor não registrou a razão. Custo apontado pelo agente: uma rodada a mais e a verificação do exemplo antigo refeita nessa parte.

Decisões de desenho dos passos 1 e 2, provisórias do agente, com alternativas descartadas: na nota do modelo.

## Arquivos a modificar

- [ ] `model/exemplo_substituicao_e_divisao.md` (novo): passos 1 e 2
- [x] `model/verificar_exemplo_substituicao_e_divisao.py` (novo): verificação numérica. Revisado em duas rodadas (65/100 e 96/100) e rodado em 14/12/2026
- [ ] `quality_reports/` (novos): enunciado, derivação independente, revisão do script, tabelas
- [ ] Nota do passo 3 (novo arquivo em `model/`), depois das decisões de desenho do autor

## Verificação

- [x] Passos 1 e 2: derivação independente coincide com a conta à mão (12/12/2026; uma correção, na razão entre as fronteiras com massa fixa)
- [x] Passos 1 e 2: script revisado (grau A, 96/100, na segunda rodada) antes de rodar; 1275 comparações numéricas sem falha (14/12/2026). Tabelas em `quality_reports/2026-12-14_substituicao-divisao-resultados.md`; parecer em `quality_reports/2026-12-14_substituicao-divisao-revisao-python.md`
- [ ] Passo 3: decisões de desenho do autor registradas antes da conta
- [ ] `literature-gap` antes de comprometer a linha

## Literatura

Citadas de memória nesta sessão, a conferir antes de entrar em qualquer texto: Acemoglu e Restrepo (2018, modelo de tarefas com automação na margem de custo); Zeira (1998); Leduc e Liu (2019, ameaça de automação e barganha salarial); Hirshleifer (1983, tecnologias de agregação de bem público); Palfrey e Rosenthal (1984); Bagnoli e Lipman (1989); Diekmann (1985).

## Estado

1. **Situação atual.** Passos 1 e 2 feitos à mão e conferidos por derivação analítica independente e por script (`model/exemplo_substituicao_e_divisao.md`, seção 8; `model/verificar_exemplo_substituicao_e_divisao.py`; 1275 comparações sem falha). A revisão do script corrigiu dois pontos da nota: o segundo pico da fronteira superior (0,1086 em $a \approx 0{,}693$) e a desigualdade da fronteira inferior. Com $\chi = 1{,}8$ o vale da alíquota sustentada some; com $\chi = 4$ o grupo perde o interesse entre $a = 0{,}667$ e $a = 0{,}8$. O autor decidiu em 14/12/2026 seguir para o passo 3 com o jogo de dissuasão como está. Para o passo 3 o agente propôs, com contas à mão não conferidas, três formas de pagar o produtor do algoritmo: participação no lucro (sem divisão entre elites), taxa fixa (opção 1) e preço por uso (opção 2, recomendada). Seção "Passo 3" acima.
2. **Decisões.** Seção "Decisões" acima; decisões de desenho dos passos 1 e 2 na nota do modelo, seção 9 (provisórias do agente).
3. **Próximos passos.** (a) Autor escolhe a forma de pagamento do produtor para a especificação principal do passo 3 e diz se aceita reportar três regras de referência entre as elites (conjunta, veto, basta uma). (b) Pendência menor do script: validar mudanças de parâmetros que desalinhem as tabelas transcritas (minor n3 da segunda rodada). (c) Depois da escolha: derivação completa do passo 3 à mão, enunciado só com primitivas, derivação independente, nota em `model/`. (d) Autor diz onde entram os dois períodos.
4. **Arquivos a ler na retomada.** Este plano; `model/exemplo_substituicao_e_divisao.md`; `model/exemplo_capacidade_disruptiva.md`; o plano anterior (seções 6 e 7).

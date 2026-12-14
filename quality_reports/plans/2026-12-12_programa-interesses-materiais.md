# Plano: paper 1, interesses materiais (sequência do autor de 12/12/2026)

**Status**: APPROVED quanto à sequência (definida pelo autor). Passos 1 e 2 em primeira passagem; passos 3 e 4 não iniciados.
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
| 1 | Modelo em que tudo é unido: um proprietário, trabalhadores do setor $A$ agindo como um só | Primeira passagem em `model/exemplo_substituicao_e_divisao.md`, conferida por derivação independente, sem script |
| 2 | Divisão dos trabalhadores, como extensão do modelo básico | Idem, na mesma nota |
| 3 | Divisão da elite: empresas que produzem o algoritmo de IA e empresas que o consomem; modelo simples em que um parâmetro define se a riqueza se concentra a montante ou a jusante; efeito sobre a divisão entre elites | Não iniciado. Esboço do agente abaixo, sem conta |
| 4 | Tudo junto: elites divididas e trabalhadores divididos | Não iniciado |
| Depois | Microinstituição nas elites | Adiado pelo autor |
| Paper 2 | Variação das microinstituições, inclusive entre países | Adiado pelo autor |

## Leitura do agente (não adjudicada pelo autor)

- **O caminho A exige mexer na tecnologia.** "A IA cobre as tarefas de quem para" é uma hipótese sobre o que o proprietário preserva numa paralisação. É a antiga opção B do memorando (opção 2 da seção 4 do plano anterior), que o autor não havia escolhido em 12/12. A escolha de hoje a traz para dentro do passo 1. O memorando registrava três custos dela: o sinal do resultado pode repetir o sinal do parâmetro de substituição; nenhum agente enfrenta trade-off nessa etapa; IA sem custo marginal com tarefas substituíveis exige uma restrição. A especificação dos passos 1 e 2 responde ao terceiro com um custo de substituição $\chi > 1$ por unidade de trabalho; os dois primeiros são avaliados na nota do modelo.
- **Onde ficam as expectativas no paper 1.** Leitura do agente: o paper 1 reporta o que a tecnologia e os interesses determinam, isto é, o intervalo de alíquotas sustentáveis (a maior com equilíbrio de defesa e a maior em que todo equilíbrio em estratégias puras é de defesa). Qual ponto do intervalo cada país joga é assunto do paper 2.
- **Dois períodos.** A sequência de hoje não menciona o exemplo de dois períodos nem a decisão da seção 4 do plano anterior (de onde vem o trade-off). O agente as trata como suspensas até o autor dizer onde entram. O problema que motivou os dois períodos continua: no modelo estático, se o proprietário puder pagar ao grupo que defende as eleições, nenhuma alíquota positiva se sustenta (`model/exemplo_capacidade_disruptiva.md`, seção 7).

## Passo 3: esboço do agente para a divisão da elite (sem conta feita)

Registrado para o autor reagir quando o passo 3 começar. Nada aqui foi derivado.

- Um produtor do algoritmo (a montante) e firmas usuárias (a jusante) que empregam os trabalhadores do setor $A$. O excedente do setor é dividido entre os dois por um parâmetro $\phi \in [0,1]$, a parcela a montante, que pode sair do número de produtores concorrentes ou da barganha sobre a licença.
- O imposto recai sobre os dois lucros. A paralisação atinge diretamente o lucro da firma usuária. Quanto dela chega ao produtor depende da forma da licença: taxa fixa (o produtor não perde nada com a paralisação) ou cobrança por uso (perde na proporção).
- Conjectura: com concentração a montante e licença de taxa fixa, quem ganha mais com restringir as eleições é quem os trabalhadores não conseguem atingir. A divisão entre elites seria entre uma elite exposta à paralisação e uma elite fora do alcance dela.
- Decisões de desenho que caberão ao autor nesse passo: de onde sai $\phi$; a forma da licença; quem propõe a restrição.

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

Decisões de desenho dos passos 1 e 2, provisórias do agente, com alternativas descartadas: na nota do modelo.

## Arquivos a modificar

- [ ] `model/exemplo_substituicao_e_divisao.md` (novo): passos 1 e 2
- [ ] `model/verificar_exemplo_substituicao_e_divisao.py` (novo): verificação numérica, depois de revisão por agente distinto
- [ ] `quality_reports/` (novos): enunciado, derivação independente, revisão do script, tabelas
- [ ] Nota do passo 3 (novo arquivo em `model/`), depois das decisões de desenho do autor

## Verificação

- [x] Passos 1 e 2: derivação independente coincide com a conta à mão (12/12/2026; uma correção, na razão entre as fronteiras com massa fixa)
- [ ] Passos 1 e 2: script revisado (grau A) antes de rodar; comparações numéricas sem falha
- [ ] Passo 3: decisões de desenho do autor registradas antes da conta
- [ ] `literature-gap` antes de comprometer a linha

## Literatura

Citadas de memória nesta sessão, a conferir antes de entrar em qualquer texto: Acemoglu e Restrepo (2018, modelo de tarefas com automação na margem de custo); Zeira (1998); Leduc e Liu (2019, ameaça de automação e barganha salarial); Hirshleifer (1983, tecnologias de agregação de bem público); Palfrey e Rosenthal (1984); Bagnoli e Lipman (1989); Diekmann (1985).

## Estado

1. **Situação atual.** Passos 1 e 2 feitos à mão e conferidos por derivação analítica independente, sem script (`model/exemplo_substituicao_e_divisao.md`). Com um custo de substituição $\chi$ por unidade de trabalho, o modelo unido tem um regime de gargalo e um de substituição; a oposição máxima sobe e depois cai; o grupo mantém o interesse na redistribuição em todo grau de automação se $\chi < \alpha/(1-\alpha)$. Com o grupo dividido em equipes, o número de equipes que precisam parar juntas sai da tecnologia, e a partir de um limiar derivado a ausência de defesa passa a ser equilíbrio. A conferência levantou uma objeção ao jogo político herdado de novembro: o ganho do proprietário com a restrição supera sempre o interesse do grupo, e a dissuasão depende de o custo da paralisação ser desvinculado do prêmio salarial perdido (nota, seção 6, item 7).
2. **Decisões.** Seção "Decisões" acima; decisões de desenho na nota do modelo, seção 9 (provisórias do agente).
3. **Próximos passos.** (a) Autor decide se o jogo de dissuasão segue como está nos passos 3 e 4 ou se é revisto antes. (b) Passo 3: o agente propõe duas ou três especificações simples para a divisão da elite, com os trade-offs, e o autor escolhe. (c) Script de verificação dos passos 1 e 2, revisado antes de rodar; repetir os números com outro $\chi$. (d) Autor diz onde entram os dois períodos.
4. **Arquivos a ler na retomada.** Este plano; `model/exemplo_substituicao_e_divisao.md`; `model/exemplo_capacidade_disruptiva.md`; o plano anterior (seções 6 e 7).

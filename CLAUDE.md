# IA-dem — AI Automation, Regime Type, and Crossed Fragility

## Coerção tecnológica e abertura dos pesos chineses

Ao retomar esta frente, ler primeiro a seção [Estado do modelo de coerção e abertura](quality_reports/plans/2026-12-14_preferencias-marginais-e-abertura.md#estado). Ela reúne as decisões de Manoel e distingue as propostas anteriores. A alternativa A está decidida. Os resultados principais usam adoção única e a multiplicidade é caracterizada separadamente, sem mecanismo de seleção. Consultar o registro antes de apresentar uma questão como pendente.

## Linha atual (desde 11/12/2026)

As seções "Modelo (reformulado — v2)", "Resultados", "Review status" e "Plano de trabalho" abaixo descrevem versões abandonadas (selectorate, fragilidade cruzada) e ficam como histórico. A linha em vigor:

- **Decisão do autor (11/12/2026)**: derivar o poder político dos trabalhadores do lugar deles na produção (capacidade disruptiva) e, sobre isso, perguntar se "adotar a IA e compensar os perdedores" é um equilíbrio político. Registro, alternativas descartadas e literatura: `quality_reports/2026-12-11_caminhos-modelo-pergunta-certa.md`.
- **Exemplo numérico do caminho 1 (concluído em 12/12/2026)**: `model/exemplo_capacidade_disruptiva.md`, com script `model/verificar_exemplo_capacidade_disruptiva.py` e tabelas em `quality_reports/2026-12-11_exemplo-capacidade-disruptiva-resultados.md`. Fórmulas conferidas por derivação independente e por solução numérica. Leitura do agente: com tarefas complementares a capacidade disruptiva se concentra em vez de cair, e o exemplo estático, sozinho, não passa no critério do autor.
- **Decisão do autor (12/12/2026)**: seguir com um exemplo de dois períodos, considerando três transformações da industrialização que a IA pode reverter (riqueza da elite menos vulnerável à expropriação; produção dependente da cooperação de muitos; financiamento do Estado dependente de muitos) e a conjectura de que a democracia de massas depende da distribuição da indispensabilidade econômica, mesmo condicionalmente à distribuição da riqueza.
- **Estado e decisão aberta** (de onde vem o trade-off no exemplo de dois períodos, três opções): `quality_reports/plans/2026-12-12_dois-periodos-indispensabilidade.md`. Ler antes de retomar. Traz o texto literal do autor, a tradução para o modelo e a primeira passagem à mão, ainda sem verificação.
- **Decisão do autor (12/12/2026, depois do rascunho "Democracia e IA")**: o paper 1 trata de interesses materiais, em quatro passos: modelo unido; divisão dos trabalhadores; divisão da elite entre empresas que produzem e que consomem o algoritmo de IA; os dois juntos. A IA cobre as tarefas de quem para (caminho A). A variação de microinstituições entre países fica para um segundo paper. **Estado corrente**: `quality_reports/plans/2026-12-12_programa-interesses-materiais.md`. Ler primeiro. O exemplo de dois períodos não aparece na nova sequência; o agente o trata como suspenso até o autor dizer onde entra.
- **Antecedentes que continuam valendo**: jogo político do esboço de 23/11/2026 (`model/mudanca_estrutural_ia_democracia.tex`, seção 2) e notas sobre trabalho relacional em `notes/`.
- **Critério do autor para qualquer caminho de modelo**: nada de resultado óbvio ou mecânico; exige microfundação e um agente que enfrente um trade-off.

## Projeto

Paper teórico-formal na tradição OEP sobre como trajetórias de automação por IA afetam a estabilidade de democracias vs. autocracias. **Autor**: cientista político (não economista). A economia é premissa importada; a contribuição é a camada política.

**Benchmark de exposição**: Hirsch & Shotts (2025) AJPS; Myerson (2008) APSR. Ver `Papers/references/benchmark_library.md` Gênero 1.

**Materiais de referência**:
- `notes/lit-review-tech-shocks-politics.md` — lit review sistemática: 5 eixos (regimes, eleições, redistribuição, protesto, captura), ~30 papers
- `notes/calibration_literature.md` — valores empíricos para parâmetros do modelo (ω_R, ω_T2, C_A/C_D, σ_A/σ_D, B, δ), já na notação do modelo reformulado
- `notes/dasgupta-ramirez-2025-relevance.md` — evidência empírica do mecanismo threshold
- `notes/finseraas-nyhus-2025-relevance.md` — evidência da armadilha da prosperidade
- `notes/policy-implications-draft.md` — notas de policy implications (draft, precisa rechecar contra modelo final)

## Pergunta central

> Dadas duas trajetórias de automação — deslocamento rápido vs. threshold (O-Ring) — qual tipo de regime é mais frágil sob cada cenário, e por quê?

## Modelo (reformulado — v2)

- Premissa econômica: Gans & Goldfarb (2026), O-Ring Automation
- 2 períodos, 3 estados θ ∈ {R, T, N} (rápido, threshold, sem choque), não observado
- Choque individual: d_{it} ~ Bernoulli(ω_t), absorvente. Sinal composto bayesiano (d_i + s_i)
- **Primitiva única**: tamanho do selectorate (coalizão de apoio, Bueno de Mesquita et al.). Dela derivam três consequências:
  - (1) Informação: selectorate grande → protesto como sinal claro (C_D < C_A)
  - (2) Velocidade: selectorate pequeno → decreto; grande → legislação (lag)
  - (3) Política fiscal: compensação sai do selectorate. Em democracia, selectorate inclui eleitores (elites + trabalhadores) — se não sofrem, não querem pagar. Em autocracia, selectorate é elite pequena — se não vê crise, não autoriza gasto; ditador que gastar sem justificativa visível é removido pela elite.
- Protesto expressivo + safety in numbers h(π). Incumbente estratégico com Bayesian updating
- Mecanismo de queda único: π > π̄_x^fall (protesto excede resiliência institucional)
- **Fragilidade cruzada**: gradual → democracia estável (vê crise e compensa a tempo), autocracia cai (crise moderada invisível para elite, acumula deslocados sem compensação). Threshold → democracia cai (prosperidade da complementaridade elimina voz política, nenhuma infraestrutura de compensação montada, lei chega tarde), autocracia estável (crise massiva impossível de ignorar, elite vê e autoriza, decreto imediato)
- **Armadilha da prosperidade**: sob threshold t=1, complementaridade faz maioria prosperar → eleitores bloqueiam compensação preventiva → democracia vulnerável quando limiar é cruzado
- Formal: global games (Morris & Shin 2003), F logística, h(π)=π linear (baseline)
- Notação: x ∈ {D,A} para regime, i para worker, F para CDF de ruído
- Plano completo: `quality_reports/plans/2026-05-01_reformulacao-modelo.md`

## Resultados (paper.Rmd — v2, modelo reformulado)

| Resultado | Conteúdo | Status |
|-----------|----------|--------|
| L1 | Dictator's dilemma (ω̄_A derivado de σ_A) | Escrito, prova em Appendix A |
| R1 | Composição absorvente (Ω₂^R > Ω₂^T) | Escrito |
| P1-P2 | Democratic/Autocratic fragility patterns | Escrito |
| P3 | Crossed fragility | Escrito |
| P4 | Welfare cost (composição) | Escrito |
| C1 | Sweet spot de C_A | Escrito, prova em Appendix A, verificado numericamente |
| P5 | σ_A amplification | Escrito, prova em Appendix A, verificado numericamente |
| Rk2 | Standing compensatory capacity | Escrito (Sec 5) |
| D1-D3 | Multi-state equilibrium (state-specific protest, prior concentration) | Escrito, Appendix B, verificado analítica + numericamente (5/5 PASS) |
| Rk_cred | Credible commitment (D×R) | Escrito, Appendix B |

**Parâmetro atualizado**: π̄_A^fall = 0.06 (era 0.05). Margem R×A t=1: 0.009.

**Lean verification**: pendente para modelo reformulado (v1 tinha 17/17, mas modelo mudou)

## Review status

### Formal Model Review (v4, 2026-04-02)

| Dimensão | Score |
|----------|-------|
| Design | 8/10 |
| Apresentação técnica | 7.5/10 |
| Exposição | 7.5/10 |
| **Global** | **7.7/10** |

Parecer completo: `quality_reports/2026-04-02_review-formal-model-v4.md`

### Edmans Review (v2 reformulado, 2026-05-02)

| Dimensão | Score | Evolução vs v1 |
|----------|-------|-----------------|
| Contribution | 7.5/10 | +0.5 |
| Execution | 7.5/10 | -0.5 |
| Exposition | 7.5/10 | -0.5 |
| **Global** | **7.5/10** | **+0.0** |

**Decisão editorial**: R&R major. Recomendação: JOP/BJPS após resolver prioridades.
**Prioridades Edmans (todas resolvidas 2026-05-02)**:
1. ~~Endogeneizar ω̄_A~~ — FEITO (derivado de σ_A, A8 transformado)
2. ~~Expandir bib 35-40 refs~~ — FEITO (44 refs)
3. ~~Eliminar redundância 4 cenários~~ — FEITO (proofs condensadas)
4. ~~Completar Sec 5 (Policy)~~ — FEITO (Rk2 + two scenarios)
5. ~~Números no abstract~~ — FEITO (25% vs 91% approval)

Parecer completo: `quality_reports/2026-05-02_edmans-review-v2.md`

## Plano de trabalho

~~1-9~~: FEITOS (exemplos numéricos, modelo formal, microfundações, paper formatado).

10. **(PRIORITÁRIO — REFORMULAÇÃO)** Reformulação do modelo. Primitivas: C_A > C_D (custo de protesto → informação) + velocidade de resposta (autocracia rápida, democracia lenta). Dictator's dilemma (informacional) + lag regime-específico. 3 estados: θ ∈ {R, T, N}. Protesto expressivo v_i = perda presente + δ·E[perda futura]. B = benefit (compensação universal). Título-semente: "AI and Regime Stability: Responsiveness and Speed to Economic Shocks". Plano: `quality_reports/plans/2026-05-01_reformulacao-modelo.md`. Status: conceitual COMPLETO, implementação pendente.
11. **(Suspenso)** Desconto temporal δ ∈ (0,1]. Depende da reformulação — δ já entra na nova estrutura via utilidade intertemporal.
12. **(Futuro)** Instrumentos mistos — especialização endógena.
13. **(Futuro)** Incerteza sobre trajetória — agora parte do modelo base (θ ∈ {rápido, threshold} não observado).
14. **(Suspenso)** Populismo P9 — plataforma endógena. Sketch: `model/07_populism_platform_choice_sketch.md`. Decisão pendente: texto principal vs appendix. Aguarda reformulação.

## Verificação Formal (Lean 4)

```bash
cd formal_proofs && lake build
```

Arquivos em `formal_proofs/FormalProofs/`: Basic, Remarks, Prop1-Prop7, CoordinationConditions.
Imports em `FormalProofs.lean`. Dashboard e proof index com hashes de conteúdo.

L1-L2 (global games) formalizados via biblioteca SupermodularGames (dependência local em `../../../SupermodularGames`). CoordinationLemmas.lean faz a ponte: importa `participationRate_strictAntiOn` (L2) e `coordination_unique_cutoff` (L1), e deriva `rapid_coordination_succeeds` e `threshold_coordination_fails`. CoordinationConditions.lean verifica as condições algébricas (dominance regions, q*, single-crossing).

## Versionamento

Versões do paper são gerenciadas via **git tags** (não arquivos separados).

- Arquivo ativo: `paper.Rmd` (sempre a versão em desenvolvimento)
- Para ver uma versão anterior: `git show v1.0:paper.Rmd`
- Para comparar versões: `git diff v1.0 v2.0 -- paper.Rmd`
- Para listar todas as tags: `git tag -l 'v*' --sort=-v:refname`
- Para criar nova tag: `git tag -a v2.0 -m "descrição da versão"`
- Para ver detalhes de uma tag: `git show v1.0` (mostra mensagem + commit)

| Tag | Data | Descrição |
|-----|------|-----------|
| v1.0 | 2026-05-02 | Modelo original: global games, heterogeneidade beta, capacidade fiscal. 17/17 Lean. Edmans 7.5/10. Pré-reformulação selectorate. |

## Agenda de pesquisa (papers futuros)

**Paper 2: AI Surveillance and Repressive Capacity**
- IA → vigilância → η_R ↑ → crossed fragility shrinks
- Status: ideação feita, formalização pendente

**Paper 3: Interação automação × surveillance**
- Status: conceitual apenas

**Extensão do paper 1: Sistema eleitoral e resiliência democrática**
- φ₀ como determinado pelo sistema eleitoral (PR vs majoritário)

## Regras para este projeto

- A economia é INPUT. Não tentar melhorar o modelo de automação.
- Trajetórias de renda são exógenas. Rápida: y_1=y_2=w_E-L (deslocamento uniforme). Threshold: y_1=w_E+β_i (complementaridade heterogênea); em t=2, E é MISTO — fração deslocada (y=w_E-L) e fração ainda em complementaridade (y=w_E+β_i). **NÃO** tratar threshold t=2 como deslocamento uniforme de todos em E.
- Editar paper.Rmd (canônico), não paper.md (gerado).
- Um modelo unificado com regime como parâmetro, não dois modelos separados.
- N passivo no baseline; N ativo é extensão pós-MVP.
- Exemplo numérico ANTES de modelo geral (Varian).
- **Separação implementação/revisão**: Quem implementa, NÃO revisa. Quem revisa, NÃO implementa. Agentes diferentes para cada papel.
- **Código em disco**: Todo código (simulação, análise, figuras) DEVE ser salvo em arquivo (script) no projeto. NUNCA rodar código inline (via Bash) sem antes salvar o script. Reprodutibilidade exige script em disco.
- **Validação obrigatória**: Todo código em R deve ser validado por agente com skill `review-r`. Todo código em Python deve ser validado por agente com skill `review-python`. Validação ANTES de rodar/commitar.
- **Resultados SEMPRE em disco**: Todo resultado de simulação, calibração ou análise numérica DEVE ser salvo em arquivo `.md` (tipicamente `quality_reports/`). NUNCA deixar resultados apenas no output do terminal. Salvar ANTES de reportar ao usuário.

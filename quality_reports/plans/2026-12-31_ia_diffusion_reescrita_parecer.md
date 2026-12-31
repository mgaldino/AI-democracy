# Plano: reescrever AI Diffusion conforme o parecer de 31/12/2026

**Status**: COMPLETED (pedido de Manoel em 31/12/2026)
**Data**: 2026-12-31

## Objetivo

Reescrever [ia_diffusion.Rmd](../../ia_diffusion.Rmd), hoje igual à tag `ia-diffusion-v2.1`, atendendo ao [parecer](../2026-12-31_review-formal-model.md). O Sonnet 5.6 implementa. A sessão principal revisa contra o parecer. A versão anterior está preservada na tag.

## Decisões de Manoel (31/12/2026)

### Tabela 4
- **Escolha**: mover a tabela e a discussão da regressão para o apêndice.
- **Alternativa descartada**: manter no corpo, porque a regressão não testa nenhuma previsão do modelo.

### Proposição 4(b)-(c)
- **Escolha**: mover para o apêndice. O pedido literal diz "proposicoes 2b-c". A Proposição 2 não tem partes (b) e (c), e o parecer propunha mover a 4(b)-(c), portanto a leitura adotada é a 4.
- **Alternativa descartada**: manter no corpo, porque são ferramentas para localizar participações.

### Forma fechada
- **Escolha**: acrescentar o caso especial em forma fechada antes da Proposição 3.
- **Alternativa descartada**: deixar para depois, como o parecer recomendava. Manoel autorizou incluir agora.

### Payoff de Pequim
- **Escolha**: nenhum parâmetro de aversão ao lucro americano. O texto declara a hipótese e não reporta limite, já que o limite exigiria o parâmetro.
- **Alternativa descartada**: acrescentar o peso w.

### Decisões anteriores que continuam valendo
Manter exceções e o custo político Z. Só Pequim decide a publicação. Nenhuma seleção de equilíbrio nem probabilidades. Ordem de apresentação: todo par, depois garantias e possibilidades, depois simplificações sob unicidade. Compradores descontam a 10% em todas as ilustrações. Notação da v2.1 (C, O, K, r, f_r, sobrescritos all, none, req, P, S, D). O centro do artigo é como a possibilidade de coerção muda a relação entre liderança tecnológica, participação de mercado e poder.

## Implementation brief (English, for the implementer)

### Ground rules
1. Edit only: `ia_diffusion.Rmd`, `model/ia_duas_artigo.py`, `model/ia_reversao_certificado.py`, `model/figuras_ia_duas.R`, `model/LEIA_IA_DUAS.md`, and new files under `quality_reports/ia_diffusion_reescrita_parecer/`. Never touch `ia_diffusion.md`, `ia_diffusion_referencia.md`, the shared solvers (`model/ia_permanente.py`, `model/ia_h_comum.py`), the ZIP in `output/`, or any review file. Do not commit.
2. Do not run new or modified Python or R code, and do not render the PDF, until the reviewer approves the code. Unmodified code may be read freely.
3. Results, parameters and existing numbers stay as they are. Never invent a number, a case, a citation or a historical fact. A number that depends on code not yet run goes in as a marker of the form `@@NAME@@`.
4. The paper is atemporal. No trace of revision ("now", "previously", "we have removed", "in this version").
5. Style: first person singular. Plain, connected sentences that spell out each inference. State what is the case. Avoid the constructions "not X but Y" and "X, not Y" unless a reader would really hold X. No em dashes in prose. No sentence starting with a symbol. "If and only if" or "exactly when" in place of "iff" in the body. Avoid filler and rhetorical questions beyond the section headings.
6. No methodological or causal overclaim. Keep every scope condition the paper has, in the place where the reader needs it.

### Reading order
This file, then the editorial letter (first part of `quality_reports/2026-12-31_review-formal-model.md`), then the whole of `quality_reports/review-formal-model/297e9d0addda/adjudication.md` (the disposition of each finding is what to implement), then the manuscript in full. The three full reports contain draft wording that can be used after checking it against the model. Line numbers L in all these files refer to the frozen copy `quality_reports/argument_contracts/ia_diffusion/297e9d0addda/ia_diffusion.Rmd`.

### Numbering
- Lemma 1: a cheaper fallback at a given share (before Proposition 1).
- Proposition 1: unchanged.
- Lemma 2: common rules lower both extreme shares (before Proposition 2).
- Proposition 2: unchanged claims.
- Lemma 3: closed-form special case (immediately before Proposition 3).
- Proposition 3 and Corollary 1: unchanged claims.
- Old Proposition 4(a): Remark 1 in the body.
- Old Proposition 4(b)-(c): Proposition A.1 in Appendix A.5.
Use theorem environments (amsthm). Inside them write LaTeX, since Pandoc does not process Markdown there (escape percent signs).

### Priority 1. The mechanism
**Lemma 1.** Fix a share n>0 feasible under both policies, with p(n)>0 and a_O(n)<1. Release lowers the partner's loss by nd, lowers its concession, a_O(n)<a_C(n), raises the risk that a demand ends in suspension, Q_O(n)>Q_C(n), and raises the valuation at which Washington demands, T_O(n)>T_C(n). Hence π_O(n)≤π_C(n). Short proof in the text or in A.2. Then say in plain English what it means and that this is the step on which the paper turns.

**Lemma 2.** From L181 and L579-L581, with its own proof block. No ratio restriction.

**New figure (thresholds).** Two panels with the initial US share on the horizontal axis and Washington's valuation on the vertical axis. Curves T_C(n) and T_O(n). A horizontal band shows the valuations the election can produce. Panel A, Table 1's economy at μ=0.64 (band 0.59 to 0.69): at the closed share of 20.03% T_C lies below the band and T_O above it, a shift of the curve at given sales. Panel B, the 80/83 economy of A.5 at its own μ and e: at 80% both thresholds lie below the band and at 83% both lie above it, a movement along the curves. Mark the relevant equilibrium shares. The data come from a new CSV written by `model/ia_duas_artigo.py`. The body should also report the full equilibrium sets of the 80/83 example, {0.80, 0.8138, 0.84} and {0.7893, 0.8205, 0.83}.

**Abstract.** Insert the missing step (Washington stops asking). Keep it under about 200 words.

### Priority 2. Figure 1 carries the headline
In Table 1's economy the closed schedule coincides with the prior rule. Prove it in A.7 and replace the disclaimer at L921. Proof to write out and check:
- On [B_C-h/(1+r), 0.21], T_C(n)=c(1-n/2)/[(1-n)(B_C+h-n/2)]-n(1-n/2). The first term has log derivative 1/[(1-n)(2-n)]+1/[2(B_C+h)-n], and bounds on that interval show that T_C increases there.
- The mandatory closed share is below 0.2004, and T_C(0.2004)<0.585, the lowest valuation at μ=0.635.
- By Lemma 2 every open share under the schedule lies strictly below the largest closed share, which is the mandatory one for every μ in [0.635, 0.650]. Every administration therefore demands there, so the mandatory open share is the only solution and the schedule yields the same outcomes as the prior rule.
- So all six comparisons hold throughout 0.635≤μ≤0.650, 0.12≤K/v≤0.23, v>0.
Add an exact rational check of the numerical bounds to `model/ia_reversao_certificado.py`. State the limit in the text: over these shares the schedule never varies, so this economy does not show a rule that reacts to sales, and the market of A.4 does.
Figure 1: the middle row represents both imposed rules (label and caption say so), the 14.03% fixed-risk share appears in the figure or its caption, and the bars have a stated scale or go away. The body tells the headline story in this economy. The A.4 market stays in the appendix and is named once in the body as the case in which the schedule reacts to sales.

### Priority 3. Commitment and Beijing's payoff
- After Washington's preference condition (L287-L291): in a complete-deterrence pair release yields (m1+m2)B_O, while a binding promise of ordinary service made before the first purchase with closed weights would yield (m1+m2)B_C, larger by (m1+m2)d. Release is a second best. At μ=0.64 in Table 1's economy: 0.4146 under retention, 0.4200 with release, 0.5400 with the promise. Reason why the promise is unavailable: buyers sign before the election, and the administration in office cannot bind the next one. Flag this reason in your report for the author's approval.
- State in the model section that American sales and profits do not enter Beijing's payoff. No new parameter and no bound.

### Priority 4. Cuts
- Table 4 and the text on it (L403-L430) go to a new Appendix A.8. The body section becomes "What evidence would test the mechanism?", built from L399-L401 and L432-L440, with one sentence pointing to A.8.
- Old Proposition 4(b)-(c), the function J_C and the local test (L385, L389-L397) go to A.5. The body keeps Remark 1, Figure 3 with one sentence saying what its curves are, the interval of complete deterrence (0.631386 to 0.699856), and the special case in which only intermediate stakes let suppliers gain. The comparison at L387 joins the discussion of Washington's preference. Place this short section before "When does Beijing pay for release?".
- Table numbers in the text are typed by hand. Recheck every reference to a table, figure, proposition, lemma and appendix section.

### Priority 5. Standard form
- Model section: list the five players, display the payoffs (partner, Washington, Beijing, developer), name the solution concept (perfect Bayesian equilibrium with one common forecast of adoption for each access regime, mentioning beliefs after unexpected shares), then a subsection that solves the game backward, keyed to the stages of Figure 2.
- Number the assumptions (Assumption 1, 2, ...). Introduce I_j before the continuity assumption. Define "admissible".
- Define all rules together where they first appear (prior rule, closed schedule, common rule, discretion), in a small table saying what is held fixed and the resulting frequency. One label for each. "Policy" or "access" for Beijing's choice only, "demand" for Washington's. "Mandatory" everywhere in place of "forced".
- A notation table at the start of the appendix. No symbol is renamed.
- One headed proof for each result, numbered steps, end mark. The 80/83 example moves to A.3 with the rest of the proof of Proposition 2. The proof of Proposition 3 announces the step on any finite discount rate, and L722 moves after the proof. List the six comparisons and name the topology.
- Number the displays that are cited again.

### Lemma 3 (closed form)
Statement to prove. If you find it false or incomplete, say so in the report and do not patch it silently.

Suppose exceptions never occur (Pr(Z>m2 n)=1 for every feasible n), G is continuous with support [-e,e], 0<e≤μ, and
B_C(B_C/2+h) < c < 2(B_O/2+h)^2.
Then 0<a_j<1 on I_j and both thresholds, T_j(n)=m2[c/(B_j+h-n/2)-n], decrease in n. Let n_j^all be the share under mandatory demands and α_j=a_j(n_j^all). If
(i) T_C(max{n_O^all, B_C-h/(1+r)}) ≤ μ-e and μ+e ≤ T_O(B_O),
(ii) n_C^all < B_O,
(iii) α_C-α_O < K/v < α_C,
(iv) (m1+m2)(B_O-n_C^all) > α_C[μ-T_C(n_C^all)],
then the closed share is n_C^all, the open share is n_O^all under both imposed rules and B_O under discretion, each of them unique, and all six comparisons of Proposition 3 hold. The rate r is any finite nonnegative rate.

Explain each condition in one plain sentence. The upper bound on c means that more sales make Washington more willing to demand, so in this class the reversal owes nothing to sales discouraging demands. More generally, without exceptions T_j'(n)=m2[c/(2(B_j+h-n/2)^2)-1], so sales discourage demands exactly when c exceeds twice the square of B_j+h-n/2 (finding D-10). Give a numerical instance: the A.4 market with μ=0.27 and e=0.004 in place of 0.01. Check it by hand. The lemma is a special case and does not replace Proposition 3. The abstract may then speak of conditions.

### Other findings
Implement every finding marked `safe` in the adjudication, minor ones included. For the rest:
- D-02: one sentence saying which results use exceptions. Keep them.
- D-05, X-09: keep the section order. One sentence in the introduction on how the two questions relate, one in the section on sales saying that the test compares equilibrium sets and is theoretical.
- D-07: say openly that the financing and the demand are scenarios, and add a sentence on R≤0 (release happens without payment). No new cases.
- D-11: add a Partner column to Table 1. Definition: firms' net earnings on both dates, undiscounted, less the cost of alignment, change upon release under discretion. Extend `model/ia_duas_artigo.py` to compute it for the five rows and for the induced-demand economy, and mention the latter in one sentence of the body.
- D-12: one sentence setting aside partner policies before the first purchase.
- D-14, T-21: keep the eight common units. Trim the repeated setup in A.1.
- X-12, T-03, T-05: notation table only.
- X-13: Table 1 stays in the introduction.
- X-15: join the arms-transfer sentences into one that serves the definition of μ, keeping both citations.
- T-09: call the ratio restriction a benchmark, state in words the elasticity reading, and say that only Proposition 1 and uniqueness under mandatory demands use it.
- T-13: Figure 3 on a common vertical axis, or with the band of complete deterrence shaded in both panels, with the endpoint shares labelled.
- E-02: extend the disclosure. The examples of Table 5 came from an exploratory search. The A.4 and 80/83 parameters were chosen to give round shares. Repeat the disclosure in the note to Table 1.
- E-03: "gain customers" where customers are meant.

### Deliverable of stage 1
The edited files, with markers where code has to run, plus `quality_reports/ia_diffusion_reescrita_parecer/relatorio_implementacao.md`: a table with one row for each of the 56 findings (ID, what was done, where), a list of markers, doubts about any proof, sentences that need the author's approval, and anything left undone.

## Verificação (sessão principal)
- [x] Revisar o código com review-python e review-r antes de executar
- [x] Conferir as provas novas por derivação própria e por agente que não viu este plano
- [x] Conferir cada um dos 56 achados no texto novo
- [x] Conferir números, referências cruzadas, citações e PDF

## Estado

### Situação atual
A versão atual é `ia_diffusion.Rmd`, registrada na tag `ia-diffusion-v3.0`. A `ia-diffusion-v2.1` guarda a anterior. O ZIP de replicação foi refeito e testado em pasta isolada. O Sonnet 5.6 implementou e a sessão principal revisou contra o parecer: os 56 achados estão resolvidos, com 85 verificações numéricas sem falha e o pipeline completo rodando. O corpo tem 16 páginas e o PDF, 35.

### Decisões
As de Manoel estão no início deste plano, com as alternativas descartadas. Decisões de execução:
- **Regra fechada no mercado principal**: provar que ela coincide com a regra anterior (A.7) e contar o resultado central nesse mercado. Descartado: contar no mercado de A.4, porque obrigaria a trocar o exemplo da introdução.
- **Lema 3**: apresentado como caso especial. Descartado: substituir a Proposição 3 por ele, porque a proposição cobre mercados em que a regra fechada reage às vendas.
- **Símbolos**: tabela de notação no apêndice. Descartado: renomear, porque quebraria a correspondência com o código e as provas.
- **Extensão**: corpo limitado a 16 páginas por cortes de repetição. Descartado: mover os Lemas 1 e 2 para o apêndice, porque o parecer pediu o mecanismo no corpo.
- **Sete trechos novos** (seção 8 da revisão): Manoel os aprovou como estão em 31/12/2026 ("Podem ficar"). Alternativa descartada: ajustá-los ou retirá-los.
- **Leitura "2b-c" = 4(b)-(c)**: informada a Manoel, que não a contestou.

- **Introdução**: por decisão de Manoel, o Rmd usa os §§1 a 4 e 8 de `ia_diffusion.md`, literais, com o miolo da versão da IA entre eles. Descartado: usar a introdução inteira dele, porque os §§5 a 7 têm trechos que ele ainda quer reescrever; e esperar, porque manteria a introdução da IA. Manoel aprovou seis correções de inglês, duas ressalvas (preços fixos e coerção chinesa fora do modelo) e o título dele, "AI as a Technological Chokepoint: Competition between the United States and China". As correções estão no Rmd; `ia_diffusion.md` não foi alterado.

### Próximos passos
1. Reescrita integral do artigo por Manoel.

### Arquivos a ler na retomada
- `quality_reports/ia_diffusion_reescrita_parecer/verificacao_pacote.md` (para refazer o ZIP: `empacotar.sh`, na mesma pasta)
- `quality_reports/ia_diffusion_reescrita_parecer/revisao_contra_parecer.md`
- `quality_reports/ia_diffusion_reescrita_parecer/relatorio_implementacao.md`
- `quality_reports/2026-12-31_review-formal-model.md`

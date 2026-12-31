# Adjudication of the three reports on AI Diffusion (ia-diffusion-v2.1)

## 1. Source and contract

- Artifact: `quality_reports/argument_contracts/ia_diffusion/297e9d0addda/ia_diffusion.Rmd`, SHA-256 `297e9d0adddaa3754c7c8868661ab595195317b9ec57aedc2fbf08e82a65c242`, identical to the live manuscript
- Contract: `ia_diffusion:297e9d0addda:round1`, status PASS, SHA-256 `62d0027ef0d8ae0aa7d29c5a0c9d56479346c549999583ff55076f62fc6e08a8`
- R1: `quality_reports/review-formal-model/297e9d0addda/design.md`, SHA-256 `a861c611dcd11469cb58cb76ab2461c66a32140a46c8366948864efae0d8a738`
- R2: `quality_reports/review-formal-model/297e9d0addda/technical-writing.md`, SHA-256 `e6325f99fc5091017d0eeb70c873a9703c23ceef02129af8a117eb742d9ab54d`
- R3: `quality_reports/review-formal-model/297e9d0addda/exposition.md`, SHA-256 `a21033316dcc351d206be939e439af22b6230a570af646dc2949b24a9297c956`
- R4: `quality_reports/argument_contracts/ia_diffusion/297e9d0addda/section_reads/section_S01_framing.md`, SHA-256 `60cfbf269f07e8cef0029ba24e9c5e0de06100c34a5df00fc4a29b083787efd5`
- R5: `quality_reports/argument_contracts/ia_diffusion/297e9d0addda/section_reads/section_S05_equilibrium_sets.md`, SHA-256 `9996f5d69bdd2b415f39e33f00f67e908437774ece35a444ea204429fbac7f2b`

## 2. Executive disposition

56 findings: 45 confirmed, 11 partial, 0 refuted, 0 unresolved. 8 touch a decision already recorded by the author.

Severity is the reviewer's. Where I lower it, the reasoning says so. D-06 and X-07, D-08 and X-03, X-08 and T-08, X-11 and T-04, X-12 and T-05, X-04 and T-16, X-06 and T-02, X-17 and T-06, D-14 and T-21 describe overlapping problems from two dimensions. E-01 to E-03 come from the section reads behind the contract, in the editor's wording.

## 3. Findings

| ID | Severity | Status | Held | Proposed fix | Finding |
|---|---|---|---|---|---|
| D-01 | major | CONFIRMED | no | safe | The commitment problem that makes release valuable to Washington is never stated, and no commitment benchmark is given. |
| D-02 | major | PARTIAL | yes | owner_decision | The baseline contains components the headline does not need, and the exception stage generates most of the paper's side conditions. |
| D-03 | major | PARTIAL | no | needs_design | The abstract says "I identify conditions" for the reversal. The paper gives a restatement in endogenous alignment levels and an existence result on an unspecified open set. |
| D-04 | major | CONFIRMED | no | owner_decision | Beijing's payoff omits any distaste for American commercial success, the feature that makes the title question a puzzle. |
| D-05 | major | PARTIAL | yes | owner_decision | Proposition 2 is presented as telling what sales reveal, but its antecedent is not observable and its conclusion follows by eliminating the only other channel. |
| D-06 | major | CONFIRMED | no | owner_decision | The regression does not bear on the model and dilutes a one-model paper. |
| D-07 | major | PARTIAL | no | needs_design | The empirical premise of the question is not documented. |
| D-08 | major | CONFIRMED | no | safe | The flagship economy is disclaimed for the headline comparison, and a second economy is introduced to carry it, although the first already does. |
| D-09 | minor | CONFIRMED | no | safe | The closed schedule has no institutional interpretation, so the meaning of "if Washington responds to sales as before" is unclear. |
| D-10 | minor | CONFIRMED | no | safe | Whether higher sales discourage demands under a fixed rule is central to the argument and is shown only by examples with opposite signs. |
| D-11 | minor | CONFIRMED | no | safe | The target of coercion has a payoff function and its welfare is never reported. |
| D-12 | minor | CONFIRMED | no | owner_decision | The partner government is passive before the first purchase, although each adoption raises national exposure in a way the firm ignores. |
| D-13 | minor | CONFIRMED | no | safe | The generality of the mechanism is conceded in one sentence and never used. |
| D-14 | minor | PARTIAL | no | owner_decision | Two microfoundations add objects that vanish immediately. |
| X-01 | major | CONFIRMED | no | safe | The step that drives the paper, a higher threshold for demands at a given share after release, is never stated in the main text. The reader gets the first link at L141, the second in words after Proposition 2, and the third only in the appendix. |
| X-02 | major | CONFIRMED | no | safe | The abstract omits the link between a smaller concession and safer service. As written, the sentence suggests the opposite of what L31 says about demands that Washington maintains. |
| X-03 | major | CONFIRMED | no | safe | The main figure illustrates the prior rule, while the abstract and Proposition 3 emphasize the closed schedule. The headline comparison has no figure or table. |
| X-04 | major | CONFIRMED | no | safe | The main text uses four numerical economies and switches among them with vague pointers. The parameters of the third appear only in A.4. |
| X-05 | major | CONFIRMED | no | safe | The introduction relies on terms it has not explained (alignment, administrations, equilibrium forecasts), states its contribution in the ninth paragraph, and places literature between two steps of the argument. |
| X-06 | major | PARTIAL | yes | owner_decision | Proposition 4(b)-(c) is a method for locating equilibrium shares. It follows the multi-country extension, takes most of a page to state and has little political content. Table 2 and "How to check a guarantee" are similarly mechanical. |
| X-07 | major | CONFIRMED | no | owner_decision | The regression is tied to no prediction of the model, and the text says its regressor measures neither relevant quantity. The abstract and introduction do not announce it. |
| X-08 | major | CONFIRMED | no | safe | The players are never listed and no objective function is displayed in the model section. Setup and solution are mixed, and the order of the solution is not explained. |
| X-09 | minor | CONFIRMED | yes | owner_decision | The paper leads with the financing puzzle and then spends its first results section on what sales reveal. The relation between the two questions is not explained. |
| X-10 | minor | CONFIRMED | no | safe | Compressed sentences omit the inference that links them, and several pronouns lack a clear referent. The closing paragraph leaves the direction of change unstated. |
| X-11 | minor | CONFIRMED | no | safe | Several labels refer to overlapping rules, and "closed rule" is used a page before the closed schedule is defined. The American share is also called forecast, base, customer base and adoption. |
| X-12 | minor | CONFIRMED | yes | owner_decision | The notation is heavy, has no summary table and reuses letters. |
| X-13 | minor | PARTIAL | no | owner_decision | The introduction reports a five-row table of payoffs indexed by μ, which is defined on p. 4, with two rows that differ only between 0.631 and 0.64. |
| X-14 | minor | CONFIRMED | no | safe | Robustness remarks interrupt the main argument, and frequent pointers to the appendix break the reading. |
| X-15 | minor | PARTIAL | no | safe | Literature paragraphs list findings without saying what each implies for this model. The arms-trade citations support no claim in the paper. |
| X-16 | minor | CONFIRMED | no | safe | Formal statements are set in ordinary text, so it is unclear where they end. Definitions and comments sit inside Proposition 4. |
| X-17 | minor | CONFIRMED | no | safe | The appendix repeats the setup, splits the proof of Proposition 2 between A.3 and A.5, and files computational checks under "Proofs". The disclosure that examples came from a search appears only on p. 29. |
| X-18 | minor | CONFIRMED | no | safe | Small matters of form. Forced page breaks leave blank space and separate the discussion of Figure 3 from the figure. The captions of Tables 1 and 4 touch the top rule. "I" alternates with "we", "iff" appears in prose, and one sentence starts with a symbol. |
| T-01 | major | CONFIRMED | no | safe | The general ordering result for common rules carries the paper's central distinction and has no number. |
| T-02 | major | CONFIRMED | no | safe | Proposition 4 packs three claims, two sets of hypotheses, six definitions and several remarks into one statement. |
| T-03 | major | PARTIAL | yes | owner_decision | Own-equilibrium and same-share comparisons are told apart only by whether an argument is printed. |
| T-04 | major | CONFIRMED | no | safe | One concept has several names and one name covers several concepts. |
| T-05 | major | CONFIRMED | yes | owner_decision | Symbols collide, worst of all $R$ (income) and $R_A$ (alignment) in the same payment condition. |
| T-06 | major | CONFIRMED | no | safe | The proof of Proposition 2 is split across two appendix sections, with its last claim proved inside the section on Proposition 4. |
| T-07 | major | CONFIRMED | no | safe | The step that proves Proposition 3 for every finite discount rate is missing from the outline, follows a remark, and is one dense paragraph. |
| T-08 | major | CONFIRMED | no | safe | Players and payoffs are never collected, and the equilibrium concept has no name. |
| T-09 | major | PARTIAL | no | safe | The ratio restriction, the only assumption beyond regularity behind Proposition 1, has no substantive motivation. |
| T-10 | major | CONFIRMED | no | safe | The distinction between a move across equilibria and a change of decision has no diagram. |
| T-11 | minor | CONFIRMED | no | safe | Proposition 3 refers to "all six comparisons" without listing them and to an open set without a topology. |
| T-12 | minor | CONFIRMED | no | safe | Propositions 1 and 2 carry examples and commentary in the statement. |
| T-13 | minor | CONFIRMED | no | safe | Figure 3 hides the condition it could show. |
| T-14 | minor | CONFIRMED | no | safe | Figure 1 repeats nine numbers with bars whose scales are not given, and omits the benchmark used in the text. |
| T-15 | minor | CONFIRMED | no | safe | Assumptions are unnumbered and dispersed, and two terms are used without a definition. |
| T-16 | minor | CONFIRMED | no | safe | The numerical economies have no names and their parameters are dispersed. |
| T-17 | minor | CONFIRMED | no | safe | No displayed equation has a number, and cross-references are verbal. |
| T-18 | minor | CONFIRMED | no | safe | "Guarantee" is used as a technical term before it is defined. |
| T-19 | minor | CONFIRMED | no | safe | The first row of Table 1 shows $-0.1200$ three times for unrelated reasons. |
| T-20 | minor | PARTIAL | no | safe | Table 2 mixes outcomes with release imposed and outcomes of the full game. |
| T-21 | minor | CONFIRMED | yes | owner_decision | The eight common units of work play no role, and A.1 repeats the model almost verbatim. |
| E-01 | minor | CONFIRMED | no | safe | The conclusion states the reversal 'with US prices and margins fixed and other Chinese hosting profits set aside' (L450). The abstract (L22) and the introduction (L41) state it without these qualifiers. |
| E-02 | minor | CONFIRMED | no | safe | The exploratory search is disclosed for the examples in Table 5 (L876). The origin of the A.4 construction (L661-L668) and of the induced-demand economy (L919) is not stated. |
| E-03 | minor | CONFIRMED | no | safe | 'Suppliers gain' means customers at L22 and L37 and profit at L86. |

## 4. Evidence and reasoning

### D-01 · CONFIRMED · major

> The commitment problem that makes release valuable to Washington is never stated, and no commitment benchmark is given.

- Location: L45, L202-L206, L287-L291
- Evidence of the defect:
  - L45 says a rival can make American service more reliable 'without any American promise of restraint'. No passage states what Washington would earn from such a promise.
  - L287-L291 gives the condition for Washington to prefer release to retention. Binding itself before the first purchase is never compared with either.
- Evidence against:
  - none
- Checks:
  - check_editor.py, section B
- Reasoning: The algebra is one line. In a complete-deterrence pair release yields (m1+m2)B_O and ordinary service promised in advance with closed weights yields (m1+m2)B_C. The benchmark also states the opposite side of the paper's claim that Washington welcomes release: release is a second best for a government that cannot tie its own hands.
- Disposition (safe): Add the benchmark as a remark after L291 and say in one sentence why the promise is unavailable. Which reason to give is the author's choice.

### D-02 · PARTIAL · major

> The baseline contains components the headline does not need, and the exception stage generates most of the paper's side conditions.

- Location: L123-L127, L143-L156, L172-L181, L620, L661-L669
- Evidence of the defect:
  - The construction that proves Proposition 3 sets Z=2 almost surely (L661), so exceptions never occur in it.
  - The ratio restriction and the caveats at L172, L210 and L220 exist because exceptions are possible.
- Evidence against:
  - The paper's own proof that the converse of Proposition 2 fails already sets Z=2 (L620). Exceptions are not what drives that part.
  - Exceptions do carry two results that no simpler version delivers: the funded gain at L583-L585 and the uniquely induced demand at L919. The reviewer concedes both.
  - The author decided on 18 December 2026 to keep the possibility of exceptions, with Z as the domestic political cost imposed by advocates of containing China.
- Checks:
  - check_editor.py, section C
- Reasoning: The factual part holds: the headline does not need exceptions, the electoral shock or discounting. The recommendation to remove exceptions from the baseline meets a recorded decision of the author and is not forwarded as a correction. The reviewer also describes the single-pair claim as the failure of Proposition 2's converse; these are two claims in the paper.
- Disposition (owner_decision): No change to the baseline without the author. A sentence saying which results use exceptions is compatible with the decision taken.

### D-03 · PARTIAL · major

> The abstract says "I identify conditions" for the reversal. The paper gives a restatement in endogenous alignment levels and an existence result on an unspecified open set.

- Location: L22, L276-L281, L684, L710-L724, L921-L923
- Evidence of the defect:
  - The abstract says 'I identify conditions'. Proposition 3 asserts that a nonempty relatively open set of primitives exists and does not describe it.
  - The displayed condition at L278 is written in expected alignment levels, which are equilibrium objects.
- Evidence against:
  - L276-L279 gives an exact condition for Beijing's three choices at given forecasts, L206 the exact condition for Washington's preference, and L287-L291 its form under complete deterrence.
  - L921-L923 gives an explicit region in mu and K/v for the five comparisons with the prior rule.
- Checks:
  - check_editor.py, section D: numerical search over random markets, no formal proof
- Reasoning: The word 'conditions' promises more than existence. The proposed characterization follows step by step when I rederive it, and it survives a numerical search. It is proved only for p=1, r=0 and a valuation known in advance, so it is a special case and would not replace Proposition 3 as stated for each finite discount rate.
- Disposition (needs_design): Either adjust the verb in the abstract or add the special case as a proposition after an independent proof check.

### D-04 · CONFIRMED · major

> Beijing's payoff omits any distaste for American commercial success, the feature that makes the title question a puzzle.

- Location: L127, L200, L270
- Evidence of the defect:
  - Beijing's payoff contains the cost of alignment and the cost of publication (L127, L200). American sales and profits do not enter, and the text does not say so.
  - L270 adds Chinese hosting profits, a different object.
- Evidence against:
  - none
- Checks:
  - check_editor.py, section E
- Reasoning: The paper is entitled to the omission. The project record of 16 December 2026 lists it among proposed hypotheses, without a decision by the author. What is missing is the statement of the choice, since the title question is puzzling only to a reader who assumes that Beijing dislikes American commercial success.
- Disposition (owner_decision): State the assumption in one sentence. Reporting the largest tolerated weight on American profits is optional and belongs to the author.

### D-05 · PARTIAL · major

> Proposition 2 is presented as telling what sales reveal, but its antecedent is not observable and its conclusion follows by eliminating the only other channel.

- Location: L164, L212-L234, L440
- Evidence of the defect:
  - The section title asks what American sales reveal, while the antecedent of Proposition 2 quantifies over all equilibrium pairs and cannot be read from observed sales (L440).
- Evidence against:
  - The limits are stated in the text: L210, L220 and L440.
  - The proof uses that at a common share release weakly raises risk given a demand (L605-L609), which is a property of the model and the source of the substantive message at L222.
  - The author approved this order of presentation: results for every pair, then guarantees and possibilities, then simplifications under uniqueness (plan of 14 December 2026).
- Checks:
  - Read L599-L622
- Reasoning: The title of the section overstates what an observer can learn. The proposition is correct and has content.
- Disposition (owner_decision): Change the section title or add one sentence saying that the test is theoretical. The rank of Proposition 2 is the author's choice.

### D-06 · CONFIRMED · major

> The regression does not bear on the model and dilutes a one-model paper.

- Location: L399-L430
- Evidence of the defect:
  - L430 says voting distance 'measures neither beliefs nor mu' and that even a direct measure 'could mask opposite effects'.
  - No predicted slope is stated, and the abstract and introduction do not mention the regression.
- Evidence against:
  - none
- Checks:
  - Text search for the regression in L20-L88
- Reasoning: Two independent reviewers reach the same point (D-06 and X-07), and the paper supplies the evidence for it. Whether a descriptive table belongs in the paper is a choice about the paper's identity.
- Disposition (owner_decision): Move Table 4 to an online appendix, or keep it and say what a reader should take from it.

### D-07 · PARTIAL · major

> The empirical premise of the question is not documented.

- Location: L25-L47, L127, L403
- Evidence of the defect:
  - The introduction gives no case of Beijing paying for or encouraging a release and no case of Washington conditioning AI access on alignment.
  - The model assumes R>0 (L127) and does not discuss release that developers would choose unpaid.
- Evidence against:
  - The opening is framed as a supposition and L33 calls the market hypothetical, so the paper does not claim that either event took place.
- Checks:
  - Text search for cases in L20-L88 and for DeepSeek in the whole file
- Reasoning: The paper makes no false claim. A reader still needs a reason to regard the case R>0 as the relevant one. Cases have to be documented by sources, which neither the reviewer nor I supplied.
- Disposition (needs_design): Search for documented cases, or say openly that both are scenarios, and add a sentence on R<=0.

### D-08 · CONFIRMED · major

> The flagship economy is disclaimed for the headline comparison, and a second economy is introduced to carry it, although the first already does.

- Location: L56, L272-L285, L661-L703, L921
- Evidence of the defect:
  - L921: 'It does not test retention under the entire closed schedule.' L56 sends the reader to Proposition 3 for the rule featured in the abstract.
  - In Table 1's economy the closed schedule demands alignment for sure at every open share when mu=0.64, so it reproduces the prior rule and all six comparisons hold there.
- Evidence against:
  - none
- Checks:
  - check_editor.py, section A (exact) for the demand at every share, section B2 (floating point) for the six comparisons
- Reasoning: The manuscript is accurate, since it says the test was not run. The test can be run exactly and is passed. For every mu in [0.635, 0.650] the threshold stays below the lowest valuation at every share an open equilibrium under the schedule can have, because those shares lie below the largest closed share (L581). One limit must accompany the result: over the relevant shares the schedule never varies in this economy, so it does not show a rule that actually reacts to sales. The A.4 market does.
- Disposition (safe): Extend the region at L921 with a written proof and let Figure 1 carry the headline. Keep the A.4 market as the case in which the schedule reacts to sales.

### D-09 · CONFIRMED · minor

> The closed schedule has no institutional interpretation, so the meaning of "if Washington responds to sales as before" is unclear.

- Location: L166-L170, L274-L279
- Evidence of the defect:
  - The closed schedule reacts to elections and sales, ignores the new fallback and need not be optimal (L276). No institution or thought experiment is named that would behave so.
- Evidence against:
  - none
- Checks:
  - none
- Reasoning: The reader needs to know whether the comparison is between two possible worlds or a decomposition of one change.
- Disposition (safe): Say that the schedule is a counterfactual that isolates the change in the decision at a given share, or name an institution.

### D-10 · CONFIRMED · minor

> Whether higher sales discourage demands under a fixed rule is central to the argument and is shown only by examples with opposite signs.

- Location: L181, L283, L448
- Evidence of the defect:
  - Whether larger sales discourage demands under a fixed rule is shown only by two examples with opposite signs (L283).
- Evidence against:
  - none
- Checks:
  - Rederived by hand: with p=1, T_j'(n)=m2[c/(2 l_j(n)^2)-1], with l_j(n)=B_j+h-n/2
- Reasoning: The one-line condition is right when exceptions never occur: sales discourage demands exactly when c>2 l_j(n)^2. It does not cover the general case.
- Disposition (safe): Add the condition as a remark, with its scope.

### D-11 · CONFIRMED · minor

> The target of coercion has a payoff function and its welfare is never reported.

- Location: L123, L202, L919
- Evidence of the defect:
  - The partner has a payoff (L123) and its change upon release is not reported in Table 1 or elsewhere.
- Evidence against:
  - none
- Checks:
  - check_editor.py, section E: gain at mu=0.64, loss in the induced-demand economy, undiscounted
- Reasoning: The two signs are informative: the partner gains where the demand disappears and loses where release provokes one.
- Disposition (safe): Add a partner column to Table 1 after stating whether buyers' second-date surplus is discounted. The numbers in the report are undiscounted.

### D-12 · CONFIRMED · minor

> The partner government is passive before the first purchase, although each adoption raises national exposure in a way the firm ignores.

- Location: L129-L141
- Evidence of the defect:
  - Each adoption raises the loss the partner faces, firms take the aggregate as given (L129), and the partner has no action before the first purchase.
- Evidence against:
  - none
- Checks:
  - none
- Reasoning: The omission is legitimate and is not explained.
- Disposition (owner_decision): One sentence justifying a passive partner before adoption is enough.

### D-13 · CONFIRMED · minor

> The generality of the mechanism is conceded in one sentence and never used.

- Location: L90, L444-L452
- Evidence of the defect:
  - L90 concedes that any equally cheap independent offer would have the same effect. The conclusion does not return to it.
- Evidence against:
  - none
- Checks:
  - none
- Reasoning: The point bears on what the paper contributes beyond AI and on what is specific to model weights.
- Disposition (safe): Add a short paragraph in the conclusion.

### D-14 · PARTIAL · minor

> Two microfoundations add objects that vanish immediately.

- Location: L92, L127, L200, L270, L635-L639
- Evidence of the defect:
  - The eight common units enter no later expression.
- Evidence against:
  - The developer, R and phi are used again at L270, for hosting profits and forgone rent that varies with the closed share, and at L635-L639.
- Checks:
  - Text search for R, phi and tau
- Reasoning: The criticism holds for the units and not for the developer. The units were made explicit in answer to an earlier report, so removing them reopens a point the author has settled.
- Disposition (owner_decision): See T-21.

### X-01 · CONFIRMED · major

> The step that drives the paper, a higher threshold for demands at a given share after release, is never stated in the main text. The reader gets the first link at L141, the second in words after Proposition 2, and the third only in the appendix.

- Location: L141, L151-L156, L170, L222, L609, L622
- Evidence of the defect:
  - L170 says the two frequencies 'can differ' at the same share and gives neither direction nor reason.
  - The ordering T_O(n)>T_C(n), from which the direction follows, is written only in the appendix (L609, L622).
- Evidence against:
  - none
- Checks:
  - check_editor.py, section E: signs of the effort and threshold comparisons in random markets
  - Rederived by hand
- Reasoning: L33, L208 and L222 give parts of the step in words. The complete step, a smaller concession at given sales and therefore a higher threshold for demanding, is absent from the body. The proposed Lemma 1 is correct with its side conditions, p(n)>0 and a_O(n)<1.
- Disposition (safe): Add the lemma before Proposition 1. This is the single most useful change in the paper.

### X-02 · CONFIRMED · major

> The abstract omits the link between a smaller concession and safer service. As written, the sentence suggests the opposite of what L31 says about demands that Washington maintains.

- Location: L22, L31
- Evidence of the defect:
  - L22: service becomes safer 'by reducing what a partner would concede to avert a cutoff'. L31 says a demand Washington maintains 'can become more likely to end in suspension'.
- Evidence against:
  - none
- Checks:
  - none
- Reasoning: The intermediate step, that Washington stops asking, is missing from the abstract, so the sentence reads as the opposite of L31.
- Disposition (safe): Insert the step. The author writes the sentence.

### X-03 · CONFIRMED · major

> The main figure illustrates the prior rule, while the abstract and Proposition 3 emphasize the closed schedule. The headline comparison has no figure or table.

- Location: L53-L61, L283-L285, L921
- Evidence of the defect:
  - Figure 1 shows the prior rule. The abstract and Proposition 3 feature the closed schedule, which has no figure or table.
- Evidence against:
  - none
- Checks:
  - check_editor.py, sections A and B2
- Reasoning: Same resolution as D-08. The reviewer's warning about the thin margin at 0.21 is right, and the margin does not matter for the result, since equilibrium shares under the schedule stay below the largest closed share.
- Disposition (safe): Relabel the middle row of Figure 1 once the proof in D-08 is written.

### X-04 · CONFIRMED · major

> The main text uses four numerical economies and switches among them with vague pointers. The parameters of the third appear only in A.4.

- Location: L224-L226, L238, L272, L283-L293, L311-L336, L397
- Evidence of the defect:
  - The body uses four economies and refers to them as 'the earlier example', 'this example' and 'Return to Figure 1'. The parameters of the A.4 market appear only in the appendix.
- Evidence against:
  - none
- Checks:
  - Text search for example references in the body
- Reasoning: Checked against the list of parameters in A.4, A.5 and A.7.
- Disposition (safe): Use Table 1's economy as the thread and name the others.

### X-05 · CONFIRMED · major

> The introduction relies on terms it has not explained (alignment, administrations, equilibrium forecasts), states its contribution in the ninth paragraph, and places literature between two steps of the argument.

- Location: L31-L47
- Evidence of the defect:
  - 'Alignment' is used at L31 and explained at L123. The first 'I show' is in the ninth paragraph (L41). L39 places the sanctions literature between two steps of the argument.
- Evidence against:
  - none
- Checks:
  - none
- Reasoning: Each statement can be read off the text.
- Disposition (safe): Useful for the introduction the author is rewriting.

### X-06 · PARTIAL · major

> Proposition 4(b)-(c) is a method for locating equilibrium shares. It follows the multi-country extension, takes most of a page to state and has little political content. Table 2 and "How to check a guarantee" are similarly mechanical.

- Location: L230-L264, L340-L397
- Evidence of the defect:
  - Proposition 4(b)-(c), the alignment function at L385 and the local test at L389-L397 are tools for locating shares and take about two pages of the body.
- Evidence against:
  - Proposition 4(a) states a substantive result: higher stakes weakly lower the smallest and the largest share.
  - The special case at L397, in which only intermediate stakes let suppliers gain, is political content.
  - The author approved an order of presentation that keeps guarantees and possibilities in the body.
- Checks:
  - none
- Reasoning: The body can lose 4(b)-(c) without losing a claim of the abstract. What remains in the body is the author's choice.
- Disposition (owner_decision): Candidate for the appendix, together with T-02.

### X-07 · CONFIRMED · major

> The regression is tied to no prediction of the model, and the text says its regressor measures neither relevant quantity. The abstract and introduction do not announce it.

- Location: L399-L430
- Evidence of the defect:
  - Same passages as D-06.
- Evidence against:
  - none
- Checks:
  - Same as D-06
- Reasoning: Duplicates D-06. Counted once in the priorities.
- Disposition (owner_decision): See D-06.

### X-08 · CONFIRMED · major

> The players are never listed and no objective function is displayed in the model section. Setup and solution are mixed, and the order of the solution is not explained.

- Location: L90-L162, L202-L205, L528
- Evidence of the defect:
  - The players are not listed. In the body only Washington's payoff is displayed, on p. 7. The partner's objective is written inline at L528.
- Evidence against:
  - none
- Checks:
  - Read all displays between L90 and L206
- Reasoning: Payoffs are given in words at L123-L127, so nothing is missing for a patient reader. The presentation departs from what readers of formal papers expect.
- Disposition (safe): List the players and display the payoffs.

### X-09 · CONFIRMED · minor

> The paper leads with the financing puzzle and then spends its first results section on what sales reveal. The relation between the two questions is not explained.

- Location: L22, L25-L41, L164-L234, L281
- Evidence of the defect:
  - The paper opens with why Beijing would pay and answers first what sales reveal, without saying how the questions are ordered.
- Evidence against:
  - none
- Checks:
  - none
- Reasoning: The diagnosis holds. The remedy touches a recorded preference of the author: the centre is how the possibility of coercion changes the relation between technological leadership, market share and power, and Beijing's financing alone would put that mechanism in the background.
- Disposition (owner_decision): One sentence stating the hierarchy is compatible with either order.

### X-10 · CONFIRMED · minor

> Compressed sentences omit the inference that links them, and several pronouns lack a clear referent. The closing paragraph leaves the direction of change unstated.

- Location: L226, L228, L268, L307, L383, L395, L440, L452
- Evidence of the defect:
  - L226 uses 'the entire fall', 'the closed rule' and 'the thresholds' without naming their referents. L452 leaves open whether the demand is dropped, reduced or created.
- Evidence against:
  - none
- Checks:
  - none
- Reasoning: I had to consult A.5 to recover the inference at L226.
- Disposition (safe): Write out the inference at the cited lines.

### X-11 · CONFIRMED · minor

> Several labels refer to overlapping rules, and "closed rule" is used a page before the closed schedule is defined. The American share is also called forecast, base, customer base and adoption.

- Location: L166-L170, L226, L274-L276, L831
- Evidence of the defect:
  - 'The closed rule' is used at L226 and the 'closed schedule' is defined at L274. L831 and L843 use 'unchanged decision rule' and 'the closed decision'.
- Evidence against:
  - none
- Checks:
  - Text search for the four labels
- Reasoning: Four labels for one object that Proposition 3 needs the reader to separate from the prior rule.
- Disposition (safe): Define all rules at L166 and use one label for each.

### X-12 · CONFIRMED · minor

> The notation is heavy, has no summary table and reuses letters.

- Location: L196, L270, L297, L385
- Evidence of the defect:
  - R, R_A and R(n_C) are three objects. J counts countries and J_C(n) is alignment.
- Evidence against:
  - none
- Checks:
  - Text search for the symbols
- Reasoning: The collisions exist. The current notation was approved by the author on 31 December 2026; R, R_A and J were not discussed individually in that record.
- Disposition (owner_decision): A notation table is safe. Renaming symbols needs the author.

### X-13 · PARTIAL · minor

> The introduction reports a five-row table of payoffs indexed by μ, which is defined on p. 4, with two rows that differ only between 0.631 and 0.64.

- Location: L49-L86
- Evidence of the defect:
  - Table 1 is indexed by mu before mu is defined.
- Evidence against:
  - L56 and L82 describe mu in words as Washington's mean valuation of alignment.
  - The rows at 0.631 and 0.64 carry a distinct message, stated at L86: suppliers gain while buyers fall.
- Checks:
  - none
- Reasoning: The two rows are not redundant. Whether the table belongs in the introduction is a matter of taste.
- Disposition (owner_decision): Optional.

### X-14 · CONFIRMED · minor

> Robustness remarks interrupt the main argument, and frequent pointers to the appendix break the reading.

- Location: L208, L270, L293
- Evidence of the defect:
  - Three robustness remarks stand inside the main sections, and the body has 24 pointers to the appendix.
- Evidence against:
  - none
- Checks:
  - Count of 'Appendix' in the body: 24
- Reasoning: The remarks are useful scope conditions. Gathering them costs nothing.
- Disposition (safe): One robustness paragraph.

### X-15 · PARTIAL · minor

> Literature paragraphs list findings without saying what each implies for this model. The arms-trade citations support no claim in the paper.

- Location: L39, L43-L47
- Evidence of the defect:
  - The sentences on arms transfers at L43 support no claim of the model.
- Evidence against:
  - L39 links the cited findings to the model's sequence of threat, concession and exception, and L45 ends by stating the difference from strategic restraint.
- Checks:
  - none
- Reasoning: The criticism holds for L43 and is too broad for L39 and L45.
- Disposition (safe): Cut or connect the two sentences at L43.

### X-16 · CONFIRMED · minor

> Formal statements are set in ordinary text, so it is unclear where they end. Definitions and comments sit inside Proposition 4.

- Location: L174-L177, L214-L220, L299-L303, L344-L369
- Evidence of the defect:
  - Propositions are bold run-in text in roman type with no end mark. Definitions and comments sit inside Proposition 4.
- Evidence against:
  - none
- Checks:
  - No theorem environment in the source
- Reasoning: Read off the source and the PDF.
- Disposition (safe): Use theorem environments.

### X-17 · CONFIRMED · minor

> The appendix repeats the setup, splits the proof of Proposition 2 between A.3 and A.5, and files computational checks under "Proofs". The disclosure that examples came from a search appears only on p. 29.

- Location: L503-L505, L599-L622, L831-L845, L874-L939
- Evidence of the defect:
  - L622 defers the remaining claim of Proposition 2 to A.5. The disclosure of the search is at L876 and absent from the note to Table 1 (L82).
- Evidence against:
  - none
- Checks:
  - Text search for 'exploratory'
- Reasoning: Overlaps T-06. The disclosure in the note to Table 1 is a cheap gain in transparency.
- Disposition (safe): Join the proof and repeat the disclosure in the note.

### X-18 · CONFIRMED · minor

> Small matters of form. Forced page breaks leave blank space and separate the discussion of Figure 3 from the figure. The captions of Tables 1 and 4 touch the top rule. "I" alternates with "we", "iff" appears in prose, and one sentence starts with a symbol.

- Location: L53, L192, L295, L338, L375, L65, L248, L407, L886, L129, L212, L342, L533
- Evidence of the defect:
  - Five manual page breaks in the body. Tables 1, 2, 4 and 5 lack the space that Table 3 has after its caption (L314). 'I', 'we' and 'us' alternate. The sentence at L533 starts with a symbol.
- Evidence against:
  - none
- Checks:
  - Page 3 of the PDF inspected: the caption touches the top rule of Table 1
  - Search for newpage and smallskip in the source
- Reasoning: Matters of form.
- Disposition (safe): Mechanical corrections.

### T-01 · CONFIRMED · major

> The general ordering result for common rules carries the paper's central distinction and has no number.

- Location: L181, L579-L581, L585, L734, L849
- Evidence of the defect:
  - The result that any continuous common rule strictly lowers both extreme shares is stated in a paragraph and used at L585, L734 and L849.
- Evidence against:
  - none
- Checks:
  - Read L579-L581
- Reasoning: It is what makes Proposition 2 informative: a gain in all pairs cannot come from a common rule. It needs no ratio restriction.
- Disposition (safe): Give it a number and place it before Proposition 2.

### T-02 · CONFIRMED · major

> Proposition 4 packs three claims, two sets of hypotheses, six definitions and several remarks into one statement.

- Location: L344-L369
- Evidence of the defect:
  - The statement contains three claims, a change of hypotheses at L346, six definitions and several remarks. alpha_j is defined there and next used in the body at L385.
- Evidence against:
  - none
- Checks:
  - Text search for alpha_j
- Reasoning: Read off the statement.
- Disposition (safe): Split, or move (b)-(c) to the appendix with X-06.

### T-03 · PARTIAL · major

> Own-equilibrium and same-share comparisons are told apart only by whether an argument is printed.

- Location: L162, L177, L218, L395
- Evidence of the defect:
  - A suppressed argument is what separates equilibrium values from values at a common share (L162).
- Evidence against:
  - Propositions 1 and 2 are not ambiguous where it matters: Proposition 2 prints the argument (L218) and L395 states the contrast in words with arguments on both sides.
- Checks:
  - Read L174-L177 and L214-L218
- Reasoning: Adjudicated severity: minor. A star on equilibrium values would help and touches a notation the author has just approved.
- Disposition (owner_decision): Optional change of notation.

### T-04 · CONFIRMED · major

> One concept has several names and one name covers several concepts.

- Location: L82, L92, L166-L170, L214, L226, L228, L274, L831, L843
- Evidence of the defect:
  - 'Policy' means Beijing's access choice at L82, L92 and L228 and Washington's demands in the title of Proposition 2 (L214). 'Forced' and 'mandatory' alternate.
- Evidence against:
  - none
- Checks:
  - Counts in the whole file: forced 8 plus one capitalized use at L886, mandatory 9
- Reasoning: Same root as X-11. The two meanings of policy meet in the paper's central proposition.
- Disposition (safe): One word for Beijing's choice and one for Washington's.

### T-05 · CONFIRMED · major

> Symbols collide, worst of all $R$ (income) and $R_A$ (alignment) in the same payment condition.

- Location: L127, L196-L200, L276, L297, L385
- Evidence of the defect:
  - The payment condition v R_A > K = (1+phi) R puts two unrelated objects under one letter.
- Evidence against:
  - none
- Checks:
  - Text search for the symbols
- Reasoning: Same as X-12. Adjudicated severity: minor, since every symbol is defined.
- Disposition (owner_decision): Renaming R_A is the change with the largest benefit if the author reopens the notation.

### T-06 · CONFIRMED · major

> The proof of Proposition 2 is split across two appendix sections, with its last claim proved inside the section on Proposition 4.

- Location: L605-L622, L831-L845
- Evidence of the defect:
  - The last claim of Proposition 2 is proved inside the section on Proposition 4. No proof has an end mark.
- Evidence against:
  - none
- Checks:
  - L622: 'A.5 proves the remaining claim of Proposition 2'
- Reasoning: Read off the text.
- Disposition (safe): One headed proof for each result.

### T-07 · CONFIRMED · major

> The step that proves Proposition 3 for every finite discount rate is missing from the outline, follows a remark, and is one dense paragraph.

- Location: L659, L722-L724
- Evidence of the defect:
  - The outline of the proof announces three steps. The extension to every finite discount rate, which the statement claims, is a dense paragraph after an unrelated remark.
- Evidence against:
  - none
- Checks:
  - Read L659 and L722-L724
- Reasoning: The step is present and two readers found no error in it. Its place invites a referee to think it is missing.
- Disposition (safe): Announce the fourth step and split the paragraph.

### T-08 · CONFIRMED · major

> Players and payoffs are never collected, and the equilibrium concept has no name.

- Location: L123-L129, L203, L521, L528
- Evidence of the defect:
  - Same as X-08. In addition the equilibrium concept has no name and beliefs after unexpected shares appear only at L521.
- Evidence against:
  - none
- Checks:
  - Text search for 'perfect' and 'Bayesian'
- Reasoning: L129 states the requirements in full, so the concept is defined and unnamed.
- Disposition (safe): Name the concept after checking that the name fits the requirement of a common forecast for each regime.

### T-09 · PARTIAL · major

> The ratio restriction, the only assumption beyond regularity behind Proposition 1, has no substantive motivation.

- Location: L172-L174, L446
- Evidence of the defect:
  - The text gives no political reason to expect the probability of an exception to rise at most proportionally with sales.
- Evidence against:
  - The elasticity reading the reviewer asks for is in the text in words: 'at most proportionally with sales' (L172, L446).
- Checks:
  - none
- Reasoning: What is missing is a motivation, or the word benchmark, and a line saying that Proposition 2 does without the restriction outside its own statement.
- Disposition (safe): Add the motivation.

### T-10 · CONFIRMED · major

> The distinction between a move across equilibria and a change of decision has no diagram.

- Location: L210-L228
- Evidence of the defect:
  - The 80/83 example is told in prose, and the body does not report the full equilibrium sets.
- Evidence against:
  - none
- Checks:
  - check_editor.py, section E: three shares under each policy
- Reasoning: A plot of the induced share against the forecast shows the three crossings at once.
- Disposition (safe): Add the diagram. It can share a figure with the lemma in X-01.

### T-11 · CONFIRMED · minor

> Proposition 3 refers to "all six comparisons" without listing them and to an open set without a topology.

- Location: L281, L716
- Evidence of the defect:
  - 'All six comparisons' are not listed. The topology that gives meaning to an open set of probability laws is at L716.
- Evidence against:
  - none
- Checks:
  - none
- Reasoning: Read off the statement.
- Disposition (safe): List them and name the topology in a footnote.

### T-12 · CONFIRMED · minor

> Propositions 1 and 2 carry examples and commentary in the statement.

- Location: L174, L220
- Evidence of the defect:
  - Propositions 1 and 2 contain an example and a comment.
- Evidence against:
  - none
- Checks:
  - none
- Reasoning: Read off the statements.
- Disposition (safe): Move both to the text.

### T-13 · CONFIRMED · minor

> Figure 3 hides the condition it could show.

- Location: L377-L381
- Evidence of the defect:
  - The two panels use different vertical scales, so the interval of complete deterrence cannot be seen.
- Evidence against:
  - none
- Checks:
  - Table 5: 0.631386 and 0.699856
- Reasoning: Read off the figure and Table 5.
- Disposition (safe): Common axis with the band shaded.

### T-14 · CONFIRMED · minor

> Figure 1 repeats nine numbers with bars whose scales are not given, and omits the benchmark used in the text.

- Location: L51-L61
- Evidence of the defect:
  - The bars carry no scale and the 14.03% benchmark used in the text is absent from the figure.
- Evidence against:
  - none
- Checks:
  - Page 3 of the PDF inspected
- Reasoning: Read off the figure.
- Disposition (safe): Show the decomposition 20.03, 14.03, 21.00.

### T-15 · CONFIRMED · minor

> Assumptions are unnumbered and dispersed, and two terms are used without a definition.

- Location: L129, L147, L160, L276
- Evidence of the defect:
  - Continuity on 'the feasible adoption intervals' is assumed at L147 before the interval is introduced at L160. 'Admissible' is not defined.
- Evidence against:
  - none
- Checks:
  - Text search for 'admissible': L129, L276 and L281 in the body, L659, L716, L718 and L798 in the appendix, none a definition
- Reasoning: Read off the text.
- Disposition (safe): Reorder and define.

### T-16 · CONFIRMED · minor

> The numerical economies have no names and their parameters are dispersed.

- Location: L82, L268, L283, L397, L876, L900
- Evidence of the defect:
  - Table 1's parameters are at L876 and L900. L268 cites a threshold of 0.20 without its components.
- Evidence against:
  - none
- Checks:
  - 0.12/0.60=0.20
- Reasoning: Same root as X-04.
- Disposition (safe): One parameter table with names.

### T-17 · CONFIRMED · minor

> No displayed equation has a number, and cross-references are verbal.

- Location: L133-L160, L605, L618, L849
- Evidence of the defect:
  - No display is numbered. L849 refers to 'A.5's inversion assumptions' inside A.5.
- Evidence against:
  - none
- Checks:
  - No tag or label in the source
- Reasoning: Read off the source.
- Disposition (safe): Number the displays cited again.

### T-18 · CONFIRMED · minor

> "Guarantee" is used as a technical term before it is defined.

- Location: L181, L212
- Evidence of the defect:
  - 'Guarantee' is used at L181 and defined at L212.
- Evidence against:
  - none
- Checks:
  - none
- Reasoning: Read off the text.
- Disposition (safe): Define it with the equilibrium sets.

### T-19 · CONFIRMED · minor

> The first row of Table 1 shows $-0.1200$ three times for unrelated reasons.

- Location: L73
- Evidence of the defect:
  - The first row of Table 1 shows -0.1200 three times. Two entries are 2(0.21-0.27) and the third is the publication cost.
- Evidence against:
  - none
- Checks:
  - 2(0.21-0.27)=-0.12 and K=1.2 x 0.10=0.12
- Reasoning: A coincidence that can mislead.
- Disposition (safe): Explain it in the note. Changing R would alter other entries.

### T-20 · PARTIAL · minor

> Table 2 mixes outcomes with release imposed and outcomes of the full game.

- Location: L244-L266
- Evidence of the defect:
  - Table 2 mixes outcomes given release with outcomes that depend on Beijing.
- Evidence against:
  - The note to the table says which rows impose release, and L266 gives the test for actual expansion.
- Checks:
  - none
- Reasoning: Nothing is wrong or missing. Two panels would read better.
- Disposition (safe): Optional.

### T-21 · CONFIRMED · minor

> The eight common units of work play no role, and A.1 repeats the model almost verbatim.

- Location: L92, L503-L505
- Evidence of the defect:
  - The eight common units enter no later expression, and A.1 repeats the setup.
- Evidence against:
  - none
- Checks:
  - Text search for the units
- Reasoning: The units entered in answer to an earlier report and the author accepted them.
- Disposition (owner_decision): Trimming A.1 is safe. The units are the author's choice.

### E-01 · CONFIRMED · minor

> The conclusion states the reversal 'with US prices and margins fixed and other Chinese hosting profits set aside' (L450). The abstract (L22) and the introduction (L41) state it without these qualifiers.

- Location: L22, L41, L450
- Evidence of the defect:
  - The qualifiers at L450 are absent from L22 and L41.
- Evidence against:
  - none
- Checks:
  - Text search
- Reasoning: L208 and L270 show that both assumptions matter for the sign of the result.
- Disposition (safe): Carry the first qualifier to the introduction.

### E-02 · CONFIRMED · minor

> The exploratory search is disclosed for the examples in Table 5 (L876). The origin of the A.4 construction (L661-L668) and of the induced-demand economy (L919) is not stated.

- Location: L661-L668, L876, L919
- Evidence of the defect:
  - L876 limits the disclosure to Table 5.
- Evidence against:
  - none
- Checks:
  - Text search for 'exploratory'
- Reasoning: The provenance of an existence example does not affect its validity. The disclosure should cover all of them.
- Disposition (safe): One sentence, after confirming the origin in the project records.

### E-03 · CONFIRMED · minor

> 'Suppliers gain' means customers at L22 and L37 and profit at L86.

- Location: L22, L37, L86
- Evidence of the defect:
  - At mu=0.631 suppliers lose customers and earn more, so the two meanings diverge inside Table 1.
- Evidence against:
  - none
- Checks:
  - Table 1, second row: 21.59% to 21.00% and +0.0975
- Reasoning: The ambiguity sits in the sentence that previews Proposition 2.
- Disposition (safe): Write 'gain customers' where customers are meant.

## 5. Owner decisions and fixes that need design

- Touch a recorded decision: D-02, D-05, X-06, X-09, X-12, T-03, T-05, T-21
- Belong to the author: D-02, D-04, D-05, D-06, D-12, D-14, X-06, X-07, X-09, X-12, X-13, T-03, T-05, T-21
- Need design work before any edit: D-03, D-07
- Unsafe as proposed: none

## 6. Unresolved items

None.

## 7. Verdict

**READY_FOR_IMPLEMENTATION**, checked at 2026-12-31T10:57:55-03:00.

- The artifact and the contract share the hash of the live manuscript.
- Confirmed and partial findings exist and none is unresolved.
- Findings marked owner_decision or needs_design are not forwarded as corrections.

The verdict is technical. The author asked for a report, so no edit to the manuscript is authorized by it.

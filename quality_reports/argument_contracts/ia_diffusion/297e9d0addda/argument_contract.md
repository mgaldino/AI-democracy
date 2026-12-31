# Argument contract

## 1. Source-bound identity

- Contract ID · `ia_diffusion:297e9d0addda:round1`
- Artifact · `ia_diffusion.Rmd` (tag `ia-diffusion-v2.1`) · SHA-256 `297e9d0adddaa3754c7c8868661ab595195317b9ec57aedc2fbf08e82a65c242`
- PDF · SHA-256 `33717801f5ea466bfebefcac1d8d3af70a13b363c574e7b5c9bce7088cb741fe`
- L = line of the Rmd. p. = PDF page.

## 2. Document profile

AI Diffusion under the Threat of Economic Coercion · en · 30 pages · 14646 words in source · profile formal

|ID|Section|Locator|Reader|Function|
|---|---|---|---|---|
|S01|Abstract, introduction, conclusion|L21-86, L442-452; pp. 1-3, 14|reader-S01-S06|question, contribution, headline example|
|S02|The model, A.1|L88-162, L501-545; pp. 3-5, 16-17|reader-S02|primitives, timing, equilibrium|
|S03|What do American sales reveal, A.2, A.3|L164-234, L547-639, L831-845; pp. 6-8, 17-21, 27|reader-S03|necessity of fewer demands, inference from expansion|
|S04|When does Beijing pay, A.4|L236-336, L641-770; pp. 8-11, 21-25|reader-S04|financing, response rules, one release in several countries|
|S05|Which market shares, A.5, A.7|L340-397, L774-851, L874-939; pp. 11-13, 25-30|reader-S05|equilibrium sets and verification of illustrations|
|S06|Country data, A.6|L399-440, L855-870; pp. 13-14, 28|reader-S01-S06|descriptive association, measurement and designs|

## 3. Thesis, question, and contribution

**Thesis.** A rival may pay to release its model weights because a cheaper fallback lowers the concession a partner would make to avert a US cutoff. When Washington then finds the demand not worth the American sales it risks, American service becomes safer, American suppliers can gain customers, and both governments can prefer release.

**Question.** Why would a rival pay to make a leading power's exports more reliable, and what does a rise in American sales reveal about Washington's demands?

**Contribution.** Separates two sources of a gain in American customers after release: a move between equilibria under an unchanged rule for demands, and a change in Washington's decision at a given level of sales. Shows that guaranteed expansion requires the second at every closed equilibrium share, and that allowing it can reverse Beijing's decision to finance release.

**Claim type.** theoretical: necessity results (Propositions 1 and 2), existence on an open set (Proposition 3), characterization (Proposition 4), possibility illustrations and a descriptive association

## 4. Core claims

- **C01** A buyer may start with the American supplier even if certain of a later cutoff, because the first service is delivered and only the experience with the Chinese supplier is forgone. *(derived, for firms with g>h/(1+r))*
- **C02** Under the ratio restriction on exceptions, at any constant demand probability release lowers the American share. Under discretion, for any pair of equilibrium shares, n_O>=n_C implies a lower demand frequency at n_O than at n_C. *(necessity, conditional on (1-p)/n nonincreasing)*
- **C03** If expansion is guaranteed (every pair in E_C x E_O, release imposed, fixed mu), then at every closed equilibrium share the open demand frequency is strictly lower than the closed one at that same share. *(necessity, no ratio restriction. The converse fails)*
- **C04** A gain in a single pair can occur with no change in any administration's decision at either customer base. This requires multiple equilibria under both policies. A continuous common rule can permit such a gain but never guarantee it. *(possibility by example plus general exclusion of a guarantee)*
- **C05** Expansion requires q_C>(2+r)d/(h+d) and is impossible if h<=(1+r)d. At fixed US prices and margins expansion raises supplier profit. Beijing pays exactly when v R_A>K=(1+phi)R. *(derived)*
- **C06** For each finite buyer discount rate there is a nonempty relatively open set of the other primitives on which Beijing retains under both the prior rule and the closed schedule and pays under discretion, with a higher American share, lower expected alignment and Washington better off before the election, for every admissible combination of continuations sharing the same closed equilibrium. *(existence)*
- **C07** One release can raise the American share in one country and lower it in another even if only mu_i differs. Guaranteed worldwide expansion given release is equivalent to a comparison of weighted extreme shares. *(possibility and exact test, additive payoffs and separable national decisions)*
- **C08** Raising mu weakly lowers the smallest and largest share in each regime (a). Under extra assumptions the threshold-mean curve M_j finds every equilibrium share (b) and gives exact conditions for complete deterrence (c). *((a) standing model only. (b), (c) unique share under mandatory demands, p>0, 0<a_j<1, G strictly increasing on [-e,e], mu>=e)*
- **C09** Countries farther from the United States in UN voting were more likely to record a moderate or large rise in Chinese providers' traffic share in RAND data (23.1 points per SD). Microsoft estimates are imprecise. *(descriptive association)*
- **C10** Randomized early help with the local model lowers the treated group's first American purchases by d relative to late recipients under the listed conditions, and does not identify the effect of public release. *(derived design result)*

## 5. Claim → evidence → scope map

|Claim|Locator|Evidence|Scope|
|---|---|---|---|
|C01|L25-27, L131-133, L509-511|Adoption cutoff g=h f_r(q)|h<B_O, first service delivered before any cutoff|
|C02|L174-177, L556-577|Proof by monotone required and actual probabilities of uninterrupted service|Ratio restriction. A.2 gives a counterexample outside it (L583-585)|
|C03|L212-220, L605-622|Comparison of residuals S_O and S_C at a closed root|Release imposed in every pair. Fixed mu|
|C04|L181, L220-228, L579-581, L611-618, L831-845|80%/83% example and ordering of extrema|Single pair. No selection|
|C05|L183-206, L587-597, L624-639|Direct algebra|Fixed US prices and margins, other hosting profits omitted in the baseline|
|C06|L274-285, L643-724|Construction at r=0.10, compactness argument, family for any finite r|Set may differ by r. Figure 1 and Table 3 illustrate discretion against the prior rule only (L921)|
|C07|L297-309, L726-745, Table 3|Separability and two-country constructions|Unrestricted country decisions, no common constraint on exceptions|
|C08|L344-369, L776-790|Monotone residual and inversion|Hypotheses at L346 apply to (b) and (c) only|
|C09|L403-430, Table 4|Linear probability models, HC3|Existing restrictions alone could explain the pattern. Excluding Russia and Belarus the interval includes zero|
|C10|L434-438, L857-868|Subtraction of thresholds at a common risk|Perfect delivery, common r, q and h, uniform types, interior thresholds|

**Scope conditions**

- 0<h<B_O<B_C<1
- US prices and margins fixed across regimes
- Other Chinese hosting profits omitted in the baseline, sensitivity at L270 and L635-639
- Two purchases, one election between them
- Only buyers discount
- American technology unchanged, training complete
- Examples illustrate possibilities and say nothing about prevalence (L876)

## 6. Profile-specific contract

**players**

- Beijing
- Chinese developer
- unit mass of firms with private type x uniform on [0,1]
- Washington
- partner government

**timing**

- 1 Beijing offers tau, developer accepts or refuses
- 2 first purchase, delivery, share n public
- 3 election reveals beta
- 4 Washington chooses ordinary service or certification
- 5 partner chooses alignment a, certification follows
- 6 only after failure Washington learns Z and grants an exception or suspends
- 7 second purchase

**information**

- x private
- beta public after the election
- Z learned only after failure
- payment reveals no private information

**actions_strategies**

- tau
- accept or refuse
- supplier at each date
- demand or ordinary service
- a in [0,1]
- exception or suspension

**equilibrium_concept**

Described without a standard name: sequentially optimal actions after every public history, correct forecasts by atomistic firms, the same adoption forecast within each access regime, stated tie rules (L129), composition after unexpected shares in A.1 (L521). All admissible forecasts compared, none selected.

**assumptions**

- A cutoff erases the return to repeating the American supplier and leaves delivered work untouched
- Switching free, experience supplier-specific, gain h
- Effort cost ca^2/2, failure with probability 1-a
- p continuous on feasible intervals
- Independence of beta, Z and types
- Release changes one primitive, B_j

**propositions**

- Proposition 1 (ratio restriction)
- Proposition 2 (no ratio restriction)
- Proposition 3 (existence for each finite r)
- Corollary 1
- Proposition 4(a), (b), (c)

**mechanisms**

- Cheaper fallback lowers the partner's loss at a given base, hence its concession
- A smaller concession raises Washington's threshold for a demand
- Fewer demands lower cutoff risk and raise first American purchases
- Beijing pays to avert the concession

**comparative_statics**

- Share weakly falls in constant demand probability and rises in B (Proposition 1)
- Extreme shares weakly fall in mu (Proposition 4a)
- At fixed risks a higher r lowers the value of a given risk reduction (L190, L591)
- Lower m_2 at a fixed share weakly lowers the threshold for a demand (L208, L595)

## 7. What the document does not claim

- No claim that the reversal is generic, common or empirically prevalent
- No equilibrium selection and no probabilities over equilibrium pairs
- Fewer demands are necessary and not sufficient for expansion
- A single gain does not reveal a change of decision at fixed sales
- Imposed rules need not be optimal after release
- Figure 1 and Table 3 do not test the closed schedule
- The country association does not identify the mechanism
- No optimal pricing response by American suppliers is derived
- No statement on the partner government's preference over release was found
- Washington has no veto over release
- [S01] A rise in American sales does not by itself show that Washington changed its decision at the original share (L35)
- [S01] Numbers are hypothetical (L33, L49)
- [S02] No selection among forecasts and no probabilities over them (L129, L545)
- [S03] Fewer demands do not suffice for expansion (L373, L577)
- [S03] A gain in one pair does not reveal a change of decision at a fixed share (L210, L220)
- [S04] No claim of genericity or prevalence (L876)
- [S04] Figure 1's region does not test the closed schedule (L921)
- [S05] No order between arbitrary shares at different means (L344)
- [S06] The association does not identify the mechanism (L430)
- [S06] Voting distance measures neither beliefs nor mu (L430)

## 8. Terminology

|Use|Avoid|Reason|
|---|---|---|
|expansion (more initial American customers)|higher supplier profit, higher Washington payoff|The three can move in different directions (Table 1)|
|guaranteed / possible|likely, typical|Quantifiers over equilibrium pairs, with no probabilities|
|prior rule / closed schedule (a common rule) / discretion|old policy|The prior rule fixes decisions at n_C. The closed schedule lets them vary with share|
|influence = expected additional alignment A_j|overall US power|Defined at L194|
|q (risk taken as given), Q_j (cutoff risk given a demand), q_j (unconditional risk)|risk without an index|Release weakly raises Q at a common share while q can fall|

## 9. Reconciliation log

- **Does the abstract's reversal concern the prior rule or the closed schedule?** The closed schedule. 'Responds to sales as before' (L22, L41, L450) is L274. Proposition 3 covers both rules.
- **Does Figure 1 illustrate the headline reversal?** Only its prior-rule half. L56 and L921 say so. The closed-schedule illustration is the A.4 market, summarized at L283-285.
- **Does 'suppliers gain' mean customers or profit?** Customers at L22 and L37. Profit at L86 and in Table 1.
- **Is 85.52% confirmed?** Yes. The S05 reader recomputed it from A.7.
- **Do the textual ambiguities listed in the section map change any formal claim?** No. Either reading of each leaves the propositions and stated limits unchanged. They are recorded as wording and may be raised as exposition.
- **Is the abstract's last joint-gain sentence universal?** It is supported by Proposition 3 as an existence result on the conditions the abstract mentions. Table 1 shows markets where Beijing pays and Washington loses.

Wording left open by the text

- [S01] L452 'a different American demand' does not state the direction of the change
- [S01] L47 'on the very task it could perform' does not say how this relates to the ninth unit only American AI covers (L92)
- [S05] L876 states the exploratory search for Table 5's examples only. The origin of the induced-demand economy (L919) and the A.4 construction (L661-668) is not stated
- [S06] L403, L426-430: no sentence says what slope the model predicts or whether Table 4 is suggestive evidence or a demonstration of limits
- [S06] L430 'existing restrictions' is unspecified
- [S06] L434-436, L857-859: which access regime generates the common risk q in the experiment
- [S06] L440 'variation in access': Chinese access regime or access to American service

## 10. Gate verdict

**PASS** · round 1 · 2026-12-31T10:28:55-03:00

- Five independent section readers covered all six substantive sections in full
- Readers rederived the displayed formulas and followed every proof step by hand. None failed
- Preferred specification is not applicable in the statistical sense. The baseline is constant K, fixed margins and discretion
- Remaining ambiguities concern wording and do not alter a formal claim
- PASS records interpretive fidelity. It does not certify the proofs

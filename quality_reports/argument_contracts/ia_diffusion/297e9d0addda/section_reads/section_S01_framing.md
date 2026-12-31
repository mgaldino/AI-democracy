# Section read S01: abstract, introduction, conclusion

- Source: `ia_diffusion.Rmd`, SHA-256 `297e9d0adddaa3754c7c8868661ab595195317b9ec57aedc2fbf08e82a65c242` (confirmed).
- Scope: Rmd lines 21-86 (PDF pp. 1-3) and 442-452 (PDF p. 14), with Figure 1 and Table 1 (PDF p. 3). The whole paper was read to resolve cross-references.
- Locators: "L" = Rmd line, "p." = PDF page.
- This report records what the text says. It does not judge quality.
- "Reader arithmetic" marks a number computed by this reader from quantities printed in the paper.

## 1. Thesis of the section

A rival (Beijing) may pay for the release of Chinese model weights because a cheaper fallback lowers what a partner would concede to avert a US cutoff, and Washington may then find the demand for alignment not worth the American sales it risks. Forgoing the demand makes American service safer, so American suppliers can gain customers even though their competitor got cheaper (L22, L31-33, L41).

Two different things can lie behind a gain in American customers:

1. A move to another equilibrium along an unchanged rule for demands (L22, L35, L448).
2. A change in Washington's decision at a given level of sales. If the gain is guaranteed across all equilibrium comparisons, this change must occur at every original equilibrium share (L22, L37, L448).

The paper says the distinction "can determine whether Beijing pays" (L22, L450).

## 2. Claims

### Abstract (L22, p. 1)

| ID | Claim | Locator | Evidence offered | Scope or hedge |
|---|---|---|---|---|
| A1 | Firms switch suppliers freely; only repeat customers benefit from experience | L22, p. 1 | Assumption (L94, L98) | Stated without hedge. Applies to both suppliers (L94) |
| A2 | Release makes the fallback cheaper | L22, p. 1 | Assumption $B_O<B_C$ (L94-97) | None |
| A3 | Release can make American service safer by reducing what a partner would concede | L22, p. 1 | Mechanism (L31-33, L222); Table 1 | "can" |
| A4 | Suppliers can gain customers under an unchanged policy rule if higher sales discourage demands | L22, p. 1 | Prop. 2, second statement; L181; A.5 example | "can", "if" |
| A5 | If suppliers gain under every equilibrium comparison, some administrations must abandon demands at each original equilibrium share | L22, p. 1 | Prop. 2 | "if ... then", "some" |
| A6 | This distinction can determine whether Beijing pays | L22, p. 1 | Prop. 3 | "can" |
| A7 | Conditions exist under which Beijing declines if Washington responds to sales as before, yet pays if Washington reconsiders at a given level of sales | L22, p. 1 | L276-279; Prop. 3; A.4 | "I identify conditions under which" |
| A8 | American suppliers gain customers and both governments prefer release | L22, p. 1 | Prop. 3 | No hedge inside the sentence; it follows A7 |
| A9 | One release can have opposite commercial effects across countries | L22, p. 1 | Corollary 1; Table 3 | "can" |

### Introduction (L25-86, pp. 1-3)

| ID | Claim | Locator | Evidence offered | Scope or hedge |
|---|---|---|---|---|
| I1 | A buyer may sign with the American supplier even if certain of a cutoff, because the first service is already delivered | L25-27, p. 1 | Insurer example; $h<B_O$ (L98); A.1 (L511) | Depends on fit: "The better the fit ... the more willing" |
| I2 | Starting with the American supplier forgoes experience with the Chinese one, even with free switching | L27, p. 1 | Same | None |
| I3 | Release makes the Chinese option better today and as a later fallback | L29, L31, p. 1 | Assumption (L90, L94) | None |
| I4 | For a given American customer base, the partner has less to lose and may concede less; a maintained demand can become more likely to end in suspension | L31, p. 1 | $\mathcal L_C(n)-\mathcal L_O(n)=nd$ (L139-141, L519); $Q_O\ge Q_C$ (L579) | "For a given base", "may", "can" |
| I5 | Washington may judge the remaining concession too small to justify risking sales; forgoing the demand makes service safer | L33, p. 1 | $T_j$ (L151-154); Figure 1 | "may" |
| I6 | In the example, cheaper Chinese AI costs 6 points at unchanged risk, safer access adds 6.97, net +0.97 | L33, p. 1 | L49-61; A.7 (L911) | "hypothetical market" |
| I7 | Even under the same rule before and after release, a change of equilibrium could generate a gain | L35, p. 1 | Prop. 2; A.5 (L831-843) | "could" |
| I8 | If suppliers gain under every combination of forecasts, some administrations must abandon demands at each share sustainable with closed weights, holding sales fixed | L37, p. 2 | Prop. 2 | "guaranteed", "every combination" |
| I9 | The prospect of third-party help can discourage coercion | L39, p. 2 | Peksen and Peterson 2016; Cilizoglu and Bapat 2020 | "can"; first source reports an association |
| I10 | A threat can secure a concession without sanctions; continued service can also follow an exception or no demand | L39, p. 2 | Drezner 2003; model (L125) | "can" |
| I11 | If Washington adjusts demands to sales as with closed weights, Brazil may concede enough to make publication a poor investment | L41, p. 2 | Prop. 3; A.4 closed schedule (L686-703) | "may" |
| I12 | Letting Washington reconsider at a given level of sales can reverse Beijing's decision; Beijing pays, suppliers gain customers, Washington prefers release | L41, p. 2 | Prop. 3 | "can reverse" |
| I13 | These comparisons can hold across all equilibrium forecasts | L41, p. 2 | Prop. 3, last sentence | "can" |
| I14 | One release can expand sales in one country and shrink them in another even if only the value Washington places on a further concession differs | L43, p. 2 | Corollary 1; Table 3 | "can", "even if only" |
| I15 | Here a rival can make American service more reliable without any American promise of restraint | L45, p. 2 | Model: sequentially optimal decisions (L129) | "can"; contrasted with cited work on second-sourcing and restraint |
| I16 | The local model can win business for its American competitor on the very task it could perform | L47, p. 2 | Contrast with Bessler 2026 | "can" |
| I17 | Numerical setup: $B_C=27\%$, $B_O=21\%$, $h=0.17$, $r=10\%$; certain cutoff leaves +0.045 at $g=0.20$ and -0.055 at $g=0.10$ | L49, p. 2 | Stated values | "hypothetical", "about" |
| I18 | At 61.04% risk the marginal advantage is about 0.07 and the share 20.03%; at fixed risk release would leave 14.03% | L51, p. 2 | $n=B_j-hf_r(q)$ (L133); A.7 (L911) | "Holding risk fixed" |
| I19 | Prior rule after release: alignment falls, risk 76.15%, share 11.33%; Beijing declines and the share stays at 20.03% | L59, p. 3 | Figure 1; L272; A.7 (L911) | Counterfactual "would" |
| I20 | Under discretion no demand after any electoral outcome; Beijing pays; share 21%; Washington values added business more than lost influence | L61, p. 3 | Figure 1; Table 1 at $\mu=0.64$ (+0.0054) | Specific to $\mu=0.64$ |
| I21 | From $\mu=0.64$ to $0.68$ firms and suppliers match, but Washington no longer welcomes release | L86, p. 3 | Table 1 (+0.0054 to -0.0040); $\mu^*=0.662919$ (L911) | Two table rows |
| I22 | At $\mu=0.631$ American service loses buyers but suppliers gain, because fewer suspensions raise earnings on remaining business | L86, p. 3 | Table 1 (21.59% to 21.00%; profit +0.0975); L188 | One table row |

### Figure 1 and Table 1 (p. 3)

- **Figure 1** (L53-57). Dot plot with three rows and three columns, each column on its own scale. The plotted values match the text.

| Row | US share | Cutoff risk | Alignment |
|---|---|---|---|
| Closed | 20.03% | 61.04% | 0.237 |
| Open, prior rule | 11.33% | 76.15% | 0.141 |
| Open, discretion | 21.00% | 0.00% | 0.000 |

- **Figure 1 caption**: both open rows assume release; the prior rule fixes each administration's decision at the closed share; "Proposition 3 also considers a rule that lets demands respond to sales as before."
- **Table 1** (L63-84). Five separate games that differ only in $\mu$, each with unique adoption under each policy. Payoff changes compare release under discretion with retention, net of publication cost for Beijing. Open outcomes are counterfactual at $\mu=0.35$ and $\mu=0.80$, where Beijing retains.

### Conclusion (L444-452, p. 14)

| ID | Claim | Locator | Evidence offered | Scope or hedge |
|---|---|---|---|---|
| C1 | A buyer can profit from a relationship it knows will end | L444, p. 14 | A.1; L98 | "can" |
| C2 | If the exception probability rises at most proportionally with sales, even maintaining the American share requires less frequent demands | L446, p. 14 | Prop. 1, part 2 | Conditional "If"; "in equilibrium" |
| C3 | Higher sales can reflect a change of equilibrium; Washington may demand less often under the same rule | L448, p. 14 | L181; Prop. 2; A.5 | "can", "may" |
| C4 | For guaranteed expansion, some administrations must abandon demands at each original equilibrium share, sales held fixed | L448, p. 14 | Prop. 2 | "guaranteed" |
| C5 | A worldwide guarantee requires at least one such market | L448, p. 14 | Corollary 1; L305; L732 | None |
| C6 | The distinction can determine whether Beijing pays: it may decline under the old response to sales, yet pay if Washington reconsiders at the same sales level | L450, p. 14 | Prop. 3 | "can", "may"; "With US prices and margins fixed and other Chinese hosting profits set aside" |
| C7 | Suppliers can gain customers and Washington can value those sales more than the influence it gives up | L450, p. 14 | Prop. 3; Table 1 at $\mu=0.64$ | "can" twice |
| C8 | A partner whose concession alone would not justify the expense may face a different American demand because Beijing pays for worldwide release | L452, p. 14 | Aggregation (L309, L641, L736-743) | "may" |
| C9 | Assessing the power conferred by technological leadership requires knowing buyers' loss in a suspension, the business Washington would sacrifice, and what the partner would concede | L452, p. 14 | Introduced by "therefore" from C8 | None |

## 3. What the section explicitly does not claim

- That a rise in American sales shows Washington changed its decision at the original share. It can come from a change of equilibrium under the same rule (L35, p. 1; L448, p. 14).
- That Figure 1 covers both rules in Proposition 3. The caption says Proposition 3 "also considers" the rule that responds to sales (L56, p. 3). A.7 states that the Figure 1 region "does not test retention under the entire closed schedule" (L921, p. 30).
- That Table 1 describes one release across five countries. "Each row is a separate game" (L82, p. 3).
- That all "Open" columns in Table 1 occur on the path of play. They are counterfactual in the first and last rows (L82, p. 3).
- That arms sales or alliances measure the value of the extra concession (L43, p. 2).
- That Washington promises restraint (L45, p. 2).
- That the numbers describe a real market. "Hypothetical" (L33, p. 1; L49, p. 2). A.7 adds that the examples "say nothing about prevalence" (L876, p. 29).
- That the financing result allows US prices or other Chinese hosting profits to change (L450, p. 14).

Not found in S01:

- The partner government's own preference over release. "Both governments" (L22) refers to Beijing and Washington (compare L41 and Prop. 3). No statement on the partner's payoff change was found elsewhere either.
- Any preview of Proposition 4.
- Any preview of the country-data section (S06) in the abstract, introduction or conclusion.

## 4. Textual ambiguities

### Genuine (not settled by the text)

1. **"a different American demand" (L452, p. 14).** The direction is not given.
   - Reading (a): the partner is relieved of a demand, as in market B of Table 3.
   - Reading (b): any change, including a new demand induced by release. The paper allows this at L198 (p. 7) and shows an example at L919 (p. 30).
   - No illustration was found of a country whose concession alone falls short of the cost and whose demand changes because of worldwide release. In Table 3, market A faces no demand under either policy. Market B alone would cover the cost ($0.60\times0.23939\simeq0.1436>K=0.12$, reader arithmetic from L876 and L917). In A.4 the second country also has ordinary service under both policies (L745, p. 24).

2. **"on the very task it could perform" (L47, p. 2).**
   - Reading (a): "task" is the firm's whole recurring job, for which the Chinese option is a usable substitute. This fits "recurring task" (L94) and "the same task" (L434).
   - Reading (b): "task" is work the local model fully covers. The model says both suppliers cover eight units and "Only American AI covers a ninth" (L92, p. 3), and buyers of American AI differ by how much of the ninth they need.
   - Usage elsewhere favors (a), but the text does not say how "could perform" relates to the uncovered ninth unit.

### Checked and settled elsewhere (do not treat as open)

| Phrase | Possible misreading | What settles it |
|---|---|---|
| "suppliers gain under every equilibrium comparison" (L22); "suppliers gain under every combination" (L37) | Gain in profit | Context is customers ("gain customers", "guaranteed expansion"); Prop. 2 is stated for $n$ (L214-219) |
| "This distinction" (L22, L450) | One pair versus all pairs | The next sentence in both places contrasts responding to sales as before with reconsidering at the same sales; Prop. 3 formalizes it |
| "unchanged policy rule" (L22); "same rule" (L35, L448) | The prior rule, whose demand frequency is constant | L35 says "for every possible customer base"; this is the common rule (L169). Under the prior rule and Prop. 1's restriction release strictly lowers the share (L176) |
| "both governments prefer release" (L22); "Washington itself prefers release" (L41) | After the election | Prop. 3: "strictly better off before the election" (L281); $U_j$ is pre-election (L202) |
| "Washington values the additional business" (L61) | The 6.97 points from 14.03% to 21% | The comparison uses $\Delta n$ from 20.03% to 21% and both margins (L206, L387, L911) |
| "value Washington places on a further concession" (L43) | Realized $\beta$ | Corollary 1: only $\mu_i$ differs (L299) |
| "A local Chinese copy reduces that share to 21%" (L49) | Share at the anticipated risk | It is $B_O$, the share with secure service (L92, L900) |

## 5. Terms that must be used consistently

| Term | Meaning in the paper | Watch for |
|---|---|---|
| Share / initial share | $n$: initial US customers among all firms (L82, L131) | Formal results on "expansion" concern this only. It excludes second-period purchases |
| Sales, customers, business | Mostly $n$ in S01; "sales" at stake is the renewal margin $m_2n$ | Expected total sales also depend on $1-q$ (L591). At $\mu=0.631$ initial customers fall while profit rises |
| Suppliers "gain" | Customers at L22, L37, L41, L450; **profit** at L86 ("its suppliers gain") | Same verb, two outcomes, inside S01 |
| Expansion | $n_O>n_C$ | Strict |
| Guaranteed / possible | Every pair / at least one pair in $E_C\times E_O$, at fixed $\mu$, **with release imposed** (L212) | Not "every pair in which Beijing pays" (L212, L268) |
| Risk / cutoff risk | $q_j=\pi_jQ_j$, unconditional probability of a cutoff | $Q_j$ is conditional on a demand (L156). L31's "more likely to end in suspension" is $Q_j$ |
| Demand | Washington's demand for alignment (certification) | A.2 uses "Inverting demand" for buyer demand (L560) |
| Demand frequency | $\pi_j$, over elections | "Some administrations" = a positive-probability set of electoral outcomes |
| Alignment / concession | $a_j$ if pressed; $A_j=\pi_ja_j$ expected | Figure 1's "alignment" is $A_j$ |
| Influence | Expected additional alignment; loss is $R_A$ (L194) | Washington's preference uses the option value $V_C-V_O$, net of enforcement costs (L206), not $R_A$ |
| Release / publication / open weights | Regime O | Table 1's "Decision" is Beijing's |
| Retain | Beijing keeps weights closed | Tie rule: retain (L129) |
| Policy | Access regime $j$ (L92) or Washington's rule for demands ("policy rule", L22; "change in policy", L214) | Two senses |
| Prior rule / common rule / closed schedule / discretion | L168-170, L274 | "Responds to sales as before" = closed schedule. Figure 1 shows the **prior rule** |
| Exception, suspension/cutoff, ordinary service, certification | L123-125 | Continued service has three routes: no demand, success, exception |

## 6. Previews compared with the formal results

Labels: MATCH; OMITS QUALIFIER (preview wording is broader because a condition is missing); COMPRESSED (a step is missing); NARROWER.

| Preview | Support | Verdict | Detail |
|---|---|---|---|
| A3 (L22) | L31-33; L222; $T_j$; Table 1; Prop. 3 | COMPRESSED | See 6.1 |
| A4 (L22) | Prop. 2 second statement; L181; A.5 (L831-843, p. 27) | OMITS QUALIFIER | See 6.2 |
| A5 (L22), I8 (L37), C4 (L448) | Prop. 2 (L214-220, p. 7); A.3 (L605-609) | OMITS QUALIFIER | See 6.3 |
| A6 (L22), C6 first sentence (L450) | Prop. 3 | MATCH | Existence claim: "can" |
| A7 (L22) | L276-279; Prop. 3 (L281, p. 9); A.4 tests (L653-657) | NARROWER on rules, OMITS QUALIFIER on conditions | See 6.4 |
| A8 (L22) | Prop. 3 | OMITS QUALIFIER | See 6.4 |
| A9 (L22) | Corollary 1 (L299, p. 10); Table 3; A.4 (L745) | OMITS QUALIFIER (wording) | See 6.7 |
| I1 (L25-27), C1 (L444) | A.1 (L511, p. 16); $h<B_O$ (L98, p. 4) | MATCH | Holds for firms with $g>h/(1+r)$; I1 states the dependence on fit |
| I4 (L31) | L139-141; A.3 (L609) | MATCH | "For a given base" retained |
| I6, I17-I20 (L33, L49-61) | A.1; A.7 (L904-911); L272 | MATCH | Figures reproduce from the printed formulas (reader arithmetic): 0.0697, 20.03%, 14.03%, +6.97, +0.97 |
| I7 (L35) | Prop. 2 second statement; L181; L224-226; A.5 | MATCH | "could"; names the change of equilibrium |
| I11 (L41) | Prop. 3; A.4 (L686-703) | MATCH | "may" |
| I12 (L41) | Prop. 3 | MATCH, minor omission | "before the election" and "given US prices and margins fixed" missing (6.5) |
| I13 (L41) | Prop. 3, last sentence | OMITS QUALIFIER | See 6.6 |
| I14 (L43) | Corollary 1 | MATCH | "even if only" kept |
| I19 (L59) | L272; A.7 | MATCH for the prior rule only | See 6.8 |
| I21, I22 (L86) | Table 1; A.5 (L793-796); A.7; L188 | MATCH | |
| C2 (L446) | Prop. 1, part 2 (L177, p. 6) | MATCH, comparison left implicit | See 6.9 |
| C3 (L448) | L181; Prop. 2; A.5 | MATCH | "can", "may". A.4's market has the opposite pattern (L283) |
| C5 (L448) | L305; Corollary 1; A.4 (L732) | MATCH | "such market" = one with guaranteed expansion. Relies on Corollary 1's additive payoffs and separable decisions (L297) |
| C6, C7 (L450) | Prop. 3 | MATCH | Carries the price and hosting qualifiers |
| C8 (L452) | L309; A.4 (L736-743) | Follows from aggregation | No proposition or example states it (Part 4, item 1) |
| C9 (L452) | None formal | Interpretive | See 6.10 |

### Quotations where preview and result differ

**6.1 Safer service (A3).**
- Preview: "It can make American service safer by reducing what a partner would concede to avert a cutoff." (L22)
- Body: "Buyers cannot count on greater compliance to make American service safer. What can reassure them is Washington's willingness to forgo a demand." (L222)
- Difference: the abstract omits the intermediate step, Washington forgoing the demand. If the demand is maintained, the smaller concession weakly raises cutoff risk at the same share ($Q_O\ge Q_C$, L609; L31).

**6.2 Gain under an unchanged rule (A4).**
- Preview: "American suppliers can gain customers under an unchanged policy rule if higher sales discourage demands for alignment." (L22)
- Formal: "An expansion in a single pair can occur with no change in any administration's decision at either of the two customer bases." (L220) "Such a rule can permit a gain for some pair of forecasts ... but can never guarantee it." (L181) "A gain without a switch at either base requires multiple equilibria under both policies." (L228)
- Difference: the abstract does not mention "some pair" or multiple equilibria. The introduction supplies "a change of equilibrium" (L35).
- Separate route: outside Prop. 1's restriction, a gain can also occur with demands unchanged and more frequent exceptions (L179, L583-585).

**6.3 Guaranteed expansion (A5, I8, C4).**
- Preview: "if suppliers gain under every equilibrium comparison, then at each original equilibrium share some administrations must abandon their demands." (L22)
- Formal: "If expansion is guaranteed, then at every closed equilibrium share a positive fraction of administrations that would have demanded alignment with closed weights forgo the demand with open weights." (L214) "Here we impose release in every pair. Observing payment would restrict the comparison to pairs in which Beijing pays." (L212)
- Difference: none of the three previews says that release is imposed in every pair. They also do not say that the converse fails (L220), though their "must" states necessity only.

**6.4 Beijing's reversal and joint gains (A7, A8).**
- Preview: "I identify conditions under which Beijing declines to pay if Washington responds to sales as before, yet pays if Washington reconsiders its demand at a given level of sales. American suppliers gain customers and both governments prefer release." (L22)
- Formal: "For each finite buyer discount rate, there is a nonempty relatively open set of the remaining primitives on which Beijing strictly prefers retention under both the prior rule and the closed schedule. Under discretion Beijing strictly prefers release. Release then raises the initial American share, reduces expected additional alignment and leaves Washington strictly better off before the election." (L281)
- Differences:
  - The abstract mentions only the closed schedule. Prop. 3 covers the prior rule too (preview narrower).
  - The last abstract sentence has no "can" or "there". It holds on Prop. 3's set. The exact test for Beijing's reversal (L276-279) does not by itself deliver it. Table 1 shows Beijing paying while Washington is worse off ($\mu=0.631$, $0.68$) and while American suppliers lose customers ($\mu=0.631$).
  - Existence on an open set is not stated.

**6.5 Prices and hosting profits.**
- Conclusion: "With US prices and margins fixed and other Chinese hosting profits set aside" (L450).
- The abstract (L22) and introduction (L41) make the same claim without this qualifier. The model fixes margins and omits hosting profits (L127, L208, L270).

**6.6 All forecasts (I13).**
- Preview: "These comparisons can hold across all equilibrium forecasts." (L41)
- Formal: "All six comparisons hold for every admissible combination of continuations with the same closed equilibrium across rules." (L281)
- Difference: the introduction drops "with the same closed equilibrium across rules".

**6.7 Opposite effects (A9).**
- Preview: "One release can have opposite commercial effects across countries." (L22)
- Formal: "A single release can increase the initial American share in one country and reduce it in another even if only $\mu_i$ differs." (L299)
- Difference: "commercial effects" is wider than the initial share. No supplier profit by country is reported with Table 3. The introduction's version (L43) uses "American sales".

**6.8 What Figure 1 illustrates (I19).**
- The headline contrast (L22, L41, L450) is between the **closed schedule** and discretion. Figure 1 and L59-61 contrast the **prior rule** with discretion.
- Appendix: "This illustration compares discretion with the prior rule. It does not test retention under the entire closed schedule." (L921, p. 30)
- The illustration of the closed schedule is the separate market in A.4 (L283-285, p. 9; L661-703, pp. 21-22).
- The caption flags the other rule (L56). The introduction does not say that Figure 1's market is not shown to deliver the closed-schedule comparison.

**6.9 Maintaining the share (C2).**
- Preview: "even maintaining the American share requires less frequent demands in equilibrium." (L446)
- Formal: "Under discretion, for any pair of equilibrium shares, $n_O\ge n_C$ implies $\pi_O(n_O)<\pi_C(n_C)$." (L177)
- Difference: the conclusion does not name the comparison (release versus retention) or discretion. The restriction itself is stated correctly.

**6.10 What an assessment requires (C9).**
- The list covers buyers' loss, sacrificed business and the partner's concession. It does not include Washington's valuation of alignment ($\mu$), the only parameter that varies in Table 1 (L82) and Corollary 1 (L299), or the domestic cost of exceptions $Z$.

## 7. Questions for the synthesizer

1. Should the contract state the headline result as "closed schedule versus discretion" and record Figure 1 as evidence for the prior-rule half only?
2. Should "guaranteed" always carry "given release, at fixed $\mu$"? S01 omits both; L212 imposes them.
3. Should "suppliers gain" be split into "gain customers" and "earn more", given the two uses inside S01 (L22/L37 versus L86)?
4. Is A8 to be recorded as an existence claim on Prop. 3's open set? The abstract's wording leaves it as a bare declarative.
5. Do the readers of the propositions find support for C8 beyond L309 and L736-743, or an example of it?
6. Should the price and hosting qualifiers in the conclusion (L450) be attached to the abstract and introduction versions of the same claim?
7. Prop. 4 and S06 have no preview in S01. Is that recorded as a fact about the paper's framing?

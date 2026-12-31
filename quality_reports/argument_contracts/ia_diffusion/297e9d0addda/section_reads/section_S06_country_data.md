# Section read S06: "What can country data tell us about AI diffusion?" and Appendix A.6

- Source: `ia_diffusion.Rmd`, SHA-256 `297e9d0adddaa3754c7c8868661ab595195317b9ec57aedc2fbf08e82a65c242` (confirmed).
- Scope: Rmd lines 399-440 (PDF pp. 13-14) with Table 4 (p. 13), and Appendix A.6, Rmd lines 855-870 (PDF p. 28). The whole paper was read to resolve cross-references.
- Locators: "L" = Rmd line, "p." = PDF page.
- This report records what the text says. It does not judge quality. The replication files named at L422 were not opened, so the estimates were not checked against code.

## 1. Thesis of the section

Observed adoption or web traffic does not reveal the mechanism: neither the buyer's fallback nor the concession a partner avoided (L401). Countries farther from the United States in UN voting were more likely to record a moderate or large gain in Chinese providers' traffic share in the RAND data, while the Microsoft estimates are imprecise (L426-428, Table 4). The paper says existing restrictions alone could explain that pattern and that voting distance measures neither beliefs nor $\mu$ (L430).

Testing the model needs other evidence:

- firm-level measures taken before the first purchase (L432);
- a randomized offer of help, which identifies a private effect at one coverage rate (L434-438, A.6);
- separate records of demands, concessions, failures and exceptions (L440).

The section answers its title question by stating limits. No single sentence gives the answer.

## 2. Claims

### Main text (L399-440)

| ID | Claim | Locator | Evidence offered | Scope or hedge |
|---|---|---|---|---|
| D1 | Identical final shares in Table 3 conceal opposite changes | L401, p. 13 | Table 3: A falls 29% to 25%, B rises 19.04% to 25% | Refers to the synthetic example |
| D2 | If the insurer buys American twice, visits to Chinese websites reveal neither its fallback nor any concession avoided | L401, p. 13 | Follows from the model | Conditional "If" |
| D3 | RAND maps changes in Chinese providers' share of national traffic to tracked language model websites around the release of DeepSeek R1; Microsoft reports DeepSeek's share in 2025 | L403, p. 13 | Wang and Siler-Evans 2026, Fig. 2; Microsoft 2026, p. 10 | RAND: Jan-Aug 2025 versus Mar-Dec 2024 (L422) |
| D4 | 114 (RAND) and 145 (Microsoft) country classifications recovered | L403, p. 13 | Map readings by the author | Intervals "omit uncertainty in map readings" (L422) |
| D5 | In RAND, one SD more distance goes with a 23.1-point higher probability of a moderate or large gain | L426, p. 13 | Table 4: 23.1 [7.9, 38.3], 53/109 | "conditional on income and continent" |
| D6 | Top band only: 18.0 points | L426, p. 13 | [3.6, 32.5], 19/109 | Same model, narrower outcome |
| D7 | Dropping countries flagged for manual review on either map: 19.2 points | L426, p. 13 | [-3.3, 41.7], 42 cases in 88 countries | Interval includes zero; the text prints the interval without saying so |
| D8 | Excluding Russia and Belarus: 17.7 points | L428, p. 13 | Table 4: [-0.4, 35.8], 51/107 | "the interval includes zero" |
| D9 | Those two and, in Microsoft, Iran are absent from OpenAI's December 2026 list | L428, p. 13 | Linked OpenAI page | The list "cannot establish access in 2025" |
| D10 | All three Microsoft estimates are imprecise | L428, p. 13 | 8.2 [-5.6, 21.9]; 6.0 [-14.3, 26.3]; 4.4 [-12.8, 21.7] | All three intervals include zero |
| D11 | Anticipated sanctions can depress demand for dollar securities | L430, p. 13 | Bianchi and Sosa-Padilla 2025 | "can" |
| D12 | Existing restrictions alone could explain the pattern | L430, p. 13 | Stated | "could" |
| D13 | Voting distance measures neither beliefs nor $\mu$ | L430, p. 13 | Stated | None |
| D14 | Even with a direct measure of $\mu$, a single slope could mask opposite effects across markets | L430, p. 13 | Table 1 | "could" |
| D15 | Domestic policy matters: Chinese firms more exposed to state priorities adopted Llama 2 more slowly | L430, p. 13 | Gao et al. 2026 | Finding about Chinese firms and an American model |
| D16 | To test the insurance mechanism, ask about savings from the local copy, experience lost on switching, and cutoff likelihood if weights stay closed; record time to renewal and cost of capital; verify the copy could run after suspension | L432, p. 13 | Maps to $d$, $h$, $q_C$, $r$ | Asked "before its first purchase" |
| D17 | With $d=0.06$, $h=0.17$, $r=0.10$ the common closed-policy risk must exceed about 54.78% | L432, p. 13 | $(2+r)d/(h+d)$ (L190; A.2, L591) | Necessary condition for expansion; reproduces from the formula (reader arithmetic) |
| D18 | An upper bound on risk below the threshold rules out expansion in that task's market even if release eliminates risk | L432, p. 13 | Same bound | One insurer's belief counts "only if buyers share it and it is correct" |
| D19 | Comparing first purchases after a randomized early offer identifies the effect of the offer at that coverage | L434, p. 14 | A.6 (L857) | "at that coverage"; fixed fraction; others helped only after the second decision |
| D20 | The early offer lowers the American share by $d$ | L436, p. 14 | A.6 (L859-866) | Holds if the offer alone delivers the lower cost on both dates, American prices and experience gains stay fixed, and both groups share discount rate, perceived risk and a uniform type distribution with interior thresholds |
| D21 | If assistance changes what firms learn, the experiment may no longer isolate the price effect | L436, p. 14 | A.6 (L866) | "may" |
| D22 | Universal release reverses the private effect exactly when $h[f_r(q_C)-f_r(q_O)]>d$ | L438, p. 14 | A.6 (L868); L185 | "exactly when" |
| D23 | Varying the fraction offered would test responses to assistance; the model gives no basis for extrapolating from partial coverage to public release | L438, p. 14 | A.6 (L868, L870) | Explicit limit |
| D24 | Across countries one election reveals demands conditional on a common shock; recovering frequencies requires averaging over $G$ | L438, p. 14 | A.6 (L870) | Explicit limit |
| D25 | Record demands, concessions, failures and exceptions separately | L440, p. 14 | Recommendation | None |
| D26 | Testing decisions at a fixed base requires independent variation in access at a predetermined share | L440, p. 14 | Relates to Prop. 2 | "requires" |
| D27 | Establishing a guarantee requires bounds on both equilibrium sets | L440, p. 14 | Relates to $E_C$, $E_O$ (L212, L230-233) | "requires" |

### Table 4 as printed (L405-424, p. 13)

| Sample | RAND: moderate or large gain | Cases/N | Microsoft: DeepSeek share above 5% | Cases/N |
|---|---|---|---|---|
| All eligible countries | 23.1 [7.9, 38.3] | 53/109 | 8.2 [-5.6, 21.9] | 84/136 |
| Eligible in both | 23.2 [7.1, 39.4] | 51/105 | 6.0 [-14.3, 26.3] | 57/105 |
| Listed by OpenAI | 17.7 [-0.4, 35.8] | 51/107 | 4.4 [-12.8, 21.7] | 81/133 |

Details in the note (L422) and footnote (L426):

- **Model**: linear probability; percentage points per SD of diplomatic distance; controls for log GDP per capita and continent indicators (Americas pooled); HC3 standard errors.
- **Distance**: absolute gap in UN General Assembly ideal points on final votes, scaled by the SD across the 105 countries in both samples. Votes and GDP per capita are from 2023.
- **RAND outcome**: pools the +5 to +10 and +10 or more percentage point bands.
- **Exclusions**: the US and China, then three countries in RAND and seven in Microsoft missing income or votes. Counts reconcile: 114-2-3=109 and 145-2-7=136. The OpenAI rows drop two and three countries (107, 133), consistent with L428.
- **Outcomes differ in kind**: RAND is a change in share; Microsoft is a level in 2025.

### Appendix A.6 (L855-870, p. 28)

| ID | Claim | Locator | Evidence offered | Scope or hedge |
|---|---|---|---|---|
| E1 | Design: treated firms get the improved Chinese option on both dates; controls only after the second decision; fixed coverage; randomization independent of permanent type | L857 | Stated | Common $r$ and $q$; one firm's assignment leaves the aggregate environment unchanged |
| E2 | The offer shifts the first US purchase threshold by exactly $-d$ | L859-865 | A.1 with $B_O$ for early and $B_C$ for late recipients | "Perfect delivery, common $h$ and unchanged American prices"; interior thresholds follow from $0<h<B_O<B_C<1$ |
| E3 | The risk adjustment cancels | L866 | Same risk, discount rate and return to experience in both groups | An intervention that changes experience, US prices or beliefs differently "would not isolate that private channel" |
| E4 | Under universal release the contrast is $-d+h[f_r(q_C)-f_r(q_O)]$; the sign reverses exactly when the second term exceeds $d$ | L868 | A.2 | Risks "need not agree" across policies |
| E5 | An individual-offer experiment at one coverage cannot by itself identify the political effect of coverage | L868 | Follows from E4 | "by itself" |
| E6 | In one election all markets share the same $\varepsilon$, so cross-market variation compares decisions conditional on that draw | L870 | Demand indicator $\mathbf 1\{\varepsilon>T_j(n)-\mu_i\}$ | At a given share $n$ |
| E7 | The two policy regimes supply no decision rule for intermediate coverage rates | L870 | Stated | None |

### Main text against A.6

The main text and A.6 agree in scope. L436 lists the conditions A.6 uses, and L438 restates E4-E7. No broader preview was found.

## 3. What the section explicitly does not claim

- That traffic data reveal a buyer's fallback or an avoided concession (L401, p. 13).
- That the RAND association identifies the model's mechanism. "Existing restrictions alone could explain the pattern" (L430, p. 13).
- That voting distance measures beliefs or $\mu$ (L430, p. 13).
- That the OpenAI list shows access in 2025 (L428, p. 13).
- That the intervals reflect uncertainty in reading the maps (L422, p. 13).
- That a single slope would settle the matter even with a direct measure of $\mu$ (L430, p. 13).
- That one insurer's belief rules out expansion, unless it is shared and correct (L432, p. 13).
- That the randomized offer identifies the effect of public release or the political effect of coverage (L438, p. 14; L868-870, p. 28).
- That one election recovers demand frequencies (L438, p. 14; L870, p. 28).

Not found:

- A statement that the model predicts a positive slope of Chinese gains on diplomatic distance.
- A reason for the 5% cutoff in the Microsoft outcome.
- A definition of what DeepSeek's share is a share of in the Microsoft data.
- A statement on whether either source captures locally run copies of released weights.
- An explicit statement that DeepSeek R1 is an instance of the model's release (regime O).

## 4. Genuine textual ambiguities

1. **Role of Table 4 in the argument (L403, L426-430, p. 13).**
   - Reading (a): suggestive evidence for the paper's account, followed by caveats.
   - Reading (b): an illustration of why such data cannot test the account.
   - The section asks whether Chinese providers gain more in distant countries, reports an association, then says other factors could explain it. It does not say what the model would predict. The title and L401 favor (b), but no sentence settles it.

2. **"existing restrictions" (L430, p. 13).**
   - Reading (a): limits on where US services are offered, as in the OpenAI list discussed just before (L428).
   - Reading (b): US government restrictions already in force, contrasted with the "anticipated sanctions" in the previous sentence.
   - Reading (c): any restriction, including host-country ones.
   - The text does not specify.

3. **Access regime during the experiment (L434-436, p. 14; L857-859, p. 28).**
   - Reading (a): weights are already public and help is what lets firms use them at lower cost.
   - Reading (b): weights stay closed and the offer gives selected firms the improvement privately.
   - A.6 assigns $B_O$ to early and $B_C$ to late recipients at a common risk $q$ but does not say which regime generates $q$. L870 says the two regimes supply no rule for intermediate coverage. The $-d$ result holds under either reading, given the listed conditions.

4. **"independent variation in access at a predetermined share" (L440, p. 14).**
   - Reading (a): variation in the Chinese access regime $j$ (closed or open), which is the comparison in Prop. 2 at fixed $n$. "Access regime" is used this way at L503-505.
   - Reading (b): variation in access to American service, the more frequent use of "access" (L112-114, L137, L505).
   - Prop. 2 points to (a). The sentence does not say so.

### Checked and settled elsewhere

| Phrase | Possible misreading | What settles it |
|---|---|---|
| "final shares in Table 3" (L401) | Second-period shares | Table 3 reports firms "initially choosing American AI" (L313); "final" means after release under discretion |
| "must exceed ... about 54.78%" (L432) | Sufficient for expansion | L190 and L591: necessary only |
| "opposite effects across markets (Table 1)" (L430) | One release in several countries | Table 1 rows are separate games (L82); Corollary 1 and Table 3 give the single-release version |
| "The early offer lowers the American share by $d$" (L436) | Effect on the national share | A.6: difference between early and late groups (L861-863) |

## 5. Terms that must be used consistently

| Term | Use in S06 | Watch for |
|---|---|---|
| Share | (i) Chinese providers' share of national web traffic (RAND); (ii) DeepSeek's share or "market share" (Microsoft); (iii) the American share $n$ of initial purchases (model, experiment) | Three different quantities. RAND is a change, Microsoft a level |
| Gain | RAND: increase in Chinese traffic share of at least 5 points | In S01, "gain" refers to American suppliers |
| Diplomatic distance / voting distance | Absolute gap in UN ideal points from the US | Same variable, two names. Not a proxy for $\mu$ or beliefs (L430) |
| Risk | "common closed-policy risk" = $q_C$, the unconditional cutoff risk with closed weights | In A.6 a common $q$, regime not stated |
| Policy | "closed-policy", "policy contrast" = access regime | S01 also uses "policy rule" for Washington's demands |
| Release | "universal release", "public release" = regime O; also "the release of DeepSeek R1" (a model launch) | The paper does not equate the two |
| Private effect / price effect / private contrast / individual contrast / private channel | The $-d$ effect of the early offer (L436, L438, L859, L866, L868) | Five labels for one object |
| Effect of the offer / political effect of coverage | First is identified by the experiment; second is not (L434, L868) | Keep separate |
| Demand | Washington's demand for alignment (L438-440) | "demand for dollar securities" (L430) is market demand |
| Access | US service availability (L428) or variation in regime (L440) | See ambiguity 4 |
| Base | "fixed base" = a given American share $n$ | Same as "customer base" in Prop. 2 |

## 6. Questions for the synthesizer

1. Should the contract record Table 4 as a descriptive association with no stated model prediction? See ambiguity 1.
2. S01 does not preview this section. Should its role be recorded as separate from the formal claims?
3. Should the contract keep "gain in Chinese traffic share" apart from "loss of American initial share"? The section does not link them.
4. Does any other section say which regime applies in the A.6 experiment? None was found.
5. The 54.78% threshold uses Figure 1's hypothetical values. Should it be recorded as an illustration of the test and not as an empirical benchmark?

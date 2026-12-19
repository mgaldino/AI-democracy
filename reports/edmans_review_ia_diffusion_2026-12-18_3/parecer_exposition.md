# Exposition review under the Edmans framework

## Score 8/10

**I recommend targeted revisions to the exposition.** The paper gives a political scientist a reason to care about equilibrium multiplicity. An increase in the incumbent’s sales can accompany fewer demands even if no administration changes its decision at the original customer base. A gain across every pair of forecasts has a stronger political implication. The introduction states this distinction clearly. The formal presentation gives more prominence to the accounting of extrema than to the inference that motivates it. Reversing those priorities would make the contribution easier to evaluate.

**Scope.** I read the full English manuscript, lines 1–696, including A.1–A.7, and the layout-preserving text of all 22 PDF pages. I checked both SHA-256 digests against the Markdown and JSON contract `ia_diffusion:4e8b72c9f99a:round1`. The source digest is `4e8b72c9f99af64d9f88ad0b9c28a5dcfe84496355f51c59ff82715d0b9fcba7` and the PDF digest is `8965c9f0f848397eda052a36834ea2377cf9779f45c4037eeda5165b664e28f4`. I found no substantive reason to depart from the contract. References below use source lines and printed pages. This review evaluates exposition. It does not certify the proofs, rerun calculations, inspect graphical rendering pixel by pixel, or independently verify the texts of cited works.

## Assessment by dimension

### Clarity · Good

#### Writing quality

The insurer on page 1 earns its space. It explains why a buyer might knowingly start a relationship that will end, what free switching leaves at stake, and why the first sale is safe when Washington decides whether to enforce a threat. Figure 2 then locates the election and the exception decision precisely (lines 25–33, 86–119, 346–350, 481–495). I would keep this sequence.

**EXP-01 · High priority · Make the principal inference part of Proposition 2.** Lines 218–235 on page 7 classify outcomes using extrema. The statement most likely to interest an IR reader comes after the proposition, on page 8 (237–248), and the example establishing its limit comes on pages 11–12 (360–366). Reading only the numbered results, a referee could think the central contribution is a way to subtract minima and maxima. Give the political implication its own paragraph inside Proposition 2 and follow it immediately with the example. A.3 and A.5 (560–566, 637–643) support this wording.

> If every open share exceeds every closed share, then at each closed equilibrium share a positive fraction of administrations that would have demanded alignment now refrain. This implication holds without the restriction on exception costs in Proposition 1. A fall in demands at each original share need not suffice for expansion.
>
> In a separate example, every administration demands alignment at an 80% share under either policy. None demands it at 83% under either policy. Comparing 80% with 83% gives a gain. Comparing 84% with 83% gives a loss. The model assigns no probability to either comparison.

Keep the accurate funding qualification at line 366 beside the example. One comparison permits Beijing to pay if \(0.5v>C\). The other implies retention. A possible **funded** gain requires the same pair to support both decisions (235, 577).

#### Economic and political significance

**EXP-02 · Medium priority · Let one number explain the political trade-off.** The abstract and introduction have no quantitative illustration (22–45). For a theory paper, that is defensible. Here the calculation at line 426 is unusually useful because it shows how much political protection has to offset commercial substitution. The comparison below could replace the generic sentence about deriving conditions in the abstract or close the paragraph at line 33.

> In one hypothetical market, cheaper Chinese service costs American suppliers six percentage points of first purchases at unchanged risk. The disappearance of US demands restores 6.99 points. Beijing pays for release and Washington welcomes it.

The label “hypothetical” is essential (657). Keep the 23.1 percentage point association out of the abstract. It measures a different outcome. In Figure 1's caption (56, p. 3), add “Under the prior rule Beijing would retain the weights, leaving the US share at 20.01%.” This gives the 11.13% counterfactual its proper interpretation on first encounter, as Table 2 already does (254, 295).

**EXP-03 · Medium priority · Connect common experience to the policy comparison.** The equal repeat gain \(h\) for both suppliers across policies is explicit (90–94, 481), and A.1 handles the buyer types away from the margin. The reader has to connect the cancellation in line 129 to the private effect on page 13. One sentence on each step after the equation would connect these arguments.

> With uninterrupted access the marginal firm earns the same experience bonus whichever supplier it repeats. A cutoff costs an American starter the bonus it would have earned by starting with China. Holding cutoff risk fixed, a cheaper Chinese option therefore shifts the initial US share down by exactly \(d\).

This follows under the stated uniform type distribution, interior cutoffs and two equally weighted purchases. Preserve the qualification about assistance changing experience at lines 417–426 and 653. The proposed individual experiment at one coverage cannot recover Washington’s response.

#### Precision of language

**EXP-04 · High priority · Keep the counterfactuals distinct in the labels.** “Prior rule” (56–59, 160, 250–256) could be read as the “same rule” from lines 35 and 177. The author explicitly distinguishes them. Different labels would help readers retain the distinction. At the first appearance of the prior rule write “Freeze the demands Washington would make at the original share for each election outcome.” Label the second exercise “Keep the same schedule of demands across customer bases.” The first holds frequency fixed as the share changes. The second lets frequency move along a common schedule. A.5 imposes the closed schedule as a comparison and makes no optimality claim at all open histories (643). For the separate calculation at line 51 use “hold cutoff risk fixed.” The three operations give different predictions.

**EXP-05 · High priority · Correct two potentially misleading statements.**

* “It increases strictly from \(B_O\) to \(B_F\)” (164, p. 5) sounds as if those are the levels of adoption at every fixed demand frequency. The proof establishes an ordering (538–542). Write “At fixed \(\lambda\), \(N(B_F,\lambda)>N(B_O,\lambda)\). At fixed \(B\), the share weakly decreases as \(\lambda\) rises.”
* “Certain certification” and “certainty of certification” (307, 596, 692) can mean certain success. That reading would eliminate cutoff risk, contradicting the 11.13% illustration. Use “Washington always requires certification” throughout. At line 321 replace “It occurs” with “Complete deterrence occurs” to remove the competing antecedent concerning an indifferent administration.

**EXP-06 · Medium priority · Name the outcome and the conditioning event.** In Table 1 (67–82), “US firms” can mean customers or suppliers. Use “US supplier profit change” and group the payoff changes under a single heading. At line 150 describe \(Q_j\) as “the risk buyers would face if Washington required certification.” That definition remains interpretable when \(\pi_j=0\). At line 438, “benefit” invites a welfare interpretation, although A.7 (694) reports government gains for Washington and Beijing and alignment for the partner. A supported ending would be “A single worldwide release can spare one partner a concession while shifting business toward Chinese suppliers in another market.”

### Length · Appropriate

#### Introduction

The introduction takes about a page and a half, well under six pages. It moves from a buyer’s problem through the political mechanism to prior work. **EXP-07 · Medium priority.** The question about “global diffusion” at line 39 restarts the paper and briefly suggests adoption of AI itself. Replace it with “Across countries, firms already using AI for the same task may respond differently to one release.” Then introduce the cross-country variation in Washington’s marginal valuation. This keeps the change in initial supplier share among all firms in view.

#### Footnotes

One substantive footnote on page 13 (409), plus the author affiliation. The note usefully reports the year and the common standardization sample. Keep it.

#### Extensions

**EXP-08 · Medium priority.** Keep the worldwide example (258–301), the reversal of US preferences at identical supplier gains (346–350), and the proposed test (413–426). They answer distinct political questions. The density bound and the ordered three-range special case (368–378) interrupt the transition from the counterexample to measurement. A.5 already carries both arguments (620–635, 647–649). Replace the main-text displays with “Appendix A.5 derives a necessary electoral density condition for the local test and gives a simplified aggregation formula when the two ranges of multiplicity are ordered and disjoint and both valuation curves increase strictly.” Neither exercise is needed to read Table 2. Keep the endpoint caveat in Proposition 3 (321–328, 602–606).

### Citations · Generally precise, with one weak connection

#### Specific issues

The 13 entries (446–470) are manageable. The argument about a rival paying while Washington retains discretion (43–45) gives second-sourcing, restraint and task specialization distinct roles. No routine-method citation padding is apparent.

**EXP-09 · Low priority.** The interwar arms-trade finding at line 41 explains shared interests more directly than the value of an *additional* concession. Start with the port example and keep the historical reference only if it advances that distinction. Consider “A shared rival may make a port strategically important. If the partner would already deny access, Washington gains little by threatening a cutoff.” My concern is relevance.

**EXP-10 · Medium priority.** Table 3 correctly distinguishes changes from levels and acknowledges uncertainty omitted from the confidence intervals (386–411). “Listed by OpenAI” lacks a date in the table itself. Use “Listed in Dec. 2026” and add “Listing is a sensitivity check on sample composition. It does not establish access during 2025.” Draw on Table 2 to open with “Two markets with opposite changes in American purchases can have identical post-release shares.” This makes the rationale for the descriptive evidence clear and keeps the imprecise restricted estimates in perspective.

## Overall verdict on exposition

The manuscript is intelligible to a political scientist before the first equation. Its best passages make the political price of a safer commercial relationship concrete. The main avoidable difficulty is that the reader must reconstruct which comparisons preserve risk, which preserve demand frequency, and which preserve the response to a given customer base. A targeted revision can resolve that difficulty while retaining the full set of equilibria, the two-date model and the limits on inference.

## Five highest-return revisions

1. Put the fixed-base necessity result and the 80/83/84 example together with Proposition 2 (EXP-01).
2. Distinguish fixed risk, frozen demands at the old base, and a common share-dependent schedule from the first illustration onward (EXP-04).
3. Correct the wording of Proposition 1 and distinguish certification requirements from success (EXP-05).
4. Bring the six-point loss and 6.99-point recovery forward and explain the role of the common repeat gain (EXP-02, EXP-03).
5. Let the counterexample lead straight into measurement, leaving the density and special aggregation calculations in A.5 (EXP-08, EXP-10).

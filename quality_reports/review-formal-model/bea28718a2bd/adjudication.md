# Review adjudication · Formal model

## Source and contract identity

ia_diffusion:bea28718a2bd:round1 · ia_diffusion.Rmd · bea28718a2bddfe015f76bac15010061ddedec596fe238df216aa2c776a296ce

PDF · 2f9005a8cddac6276fc1d8c3e1f35b96b2fc8aae65f926e665d1b191a33cc30a

quality_reports/argument_contracts/ia_diffusion/bea28718a2bd/argument_contract.json · ia_diffusion:bea28718a2bd:round1 · PASS · e80657b802c83a4c7e7d9b80a5d8d14f8414293539db4ddfd40de9760a661eaf

D · quality_reports/review-formal-model/bea28718a2bd/design.md · 1a14152c6e02b344357c53e5dab85552b002250b4394e6ab4dd0ae65c66f2ee0

T · quality_reports/review-formal-model/bea28718a2bd/technical-writing.md · 506d45363ff9227cf590daad03eb07a94b9e6f12562813334e643d4ce0cff1bd

X · quality_reports/review-formal-model/bea28718a2bd/exposition.md · 11d7086dbdb67823aa869446febec58418ca1739933807cf133815a486d0ff55

## Executive disposition

The three reports support a minor revision. The material for a correction is local to the definition of deterrence, the illustration of task composition and the interpretation of the examples. D19-01 and RX19-01 describe one omission. TW19-01 and RX19-03 describe one endpoint issue. REFUTED denotes the absence of a required correction, including two optional suggestions examined as possible defects. The contract remains faithful. No changes were made to the submitted version.

total 11 · confirmed 4 · partial 5 · refuted 2 · unresolved 0 · held_decisions 0

## Findings table

|ID|Reader|Finding|Status|Remedy|
|---|---|---|---|---|
|D19-01|D|Clarify the direction of the sales response in the financing construction.|PARTIAL|safe|
|D19-02|D|Make the fixed-base test concrete by varying access after procurement.|REFUTED|needs_design|
|TW19-01|T|Define complete deterrence by probabilities throughout.|CONFIRMED|safe|
|TW19-02|T|Specify the bundle of work in the buyer example.|CONFIRMED|safe|
|TW19-03|T|Introduce the three open forecasts before the financing test.|PARTIAL|safe|
|TW19-04|T|Give the counterexample a direct appendix locator.|REFUTED|safe|
|RX19-01|X|Explain the direction of the closed schedule in the proof example.|CONFIRMED|safe|
|RX19-02|X|Qualify the inference from payment.|PARTIAL|safe|
|RX19-03|X|Use probabilities in the definition of complete deterrence.|CONFIRMED|safe|
|RX19-04|X|Give the abstract the buyer's reason to care.|PARTIAL|safe|
|RX19-05|X|Separate the response to a forecast from an equilibrium outcome.|PARTIAL|safe|

## Evidence and reasoning by finding

### D19-01 · 35, 155–160, 307, 491, 689–723, 815–827

exposition · minor · mechanism · Open to assessment

The opening gives a reason for fewer demands as sales increase. The financing example omits the direction in its own market on p. 10. A.4 explicitly uses a nondecreasing frequency.

The word ‘may’ is correct. The two examples use different primitives and P3 imposes no general sign.

In A.4, T′ = c/[2(B_F+h−n/2)²]−1 < 0 by line 694. Thus 1−G(T−μ) weakly rises, with 31/38 at .46 and one at .50. In A.5 the same closed policy gives one at .80 and zero at .83 within that separate market.

Only the missing connection in the main text is at issue. Compare the two markets in a sentence. Restrict the sign to the witness, since the neighborhood proof preserves strict payoff comparisons.

Prioritize jointly with RX19-01. No new theorem or restriction.

### D19-02 · 96, 131, 141–145, 481–483, 560, 839

exposition · minor · identification · Open to assessment

Line 483 already separates independent variation at a predetermined share from a coverage experiment and disclaims the universal inference. No identified fixed-base experiment is promised.

I find no defect requiring this extension. A change after procurement would test a continuation, with type composition and experience held comparable. It would not reproduce the ex ante choice of supplier or the funding decision.

Decline as a required revision. A field protocol would need its own treatment timing and assumptions.

### TW19-01 · 131, 155–160, 309, 380–395, 770–774, 861–862

scope_or_consistency · minor · definitions · Open to assessment

The universal wording at 309 excludes a possible tie included by P4(c).

At exact μ=L_F, β_min=μ−e=T_F(r_F), so Washington chooses ordinary access at the minimum. Continuity gives π_F=1. Table 5 gives L_F≈.620123 < K_O≈.702580, making the open endpoint feasible as well.

A zero-probability endpoint matters to a statement about every valuation. The probability formulation leaves all expected values and P4 intact.

Use probabilities one and zero at 309. Retain strict statements about the particular example at 307.

### TW19-02 · 94, 546

exposition · minor · assumptions · Open to assessment

The size of a firm's task and the overlap of the technologies do not specify the firm's own task composition if units are distinct.

(1−x)−(1−B_j)=B_j−x when the firm needs the full common bundle.

All eight common units plus 1−x of the ninth deliver the intended savings. For example, a firm needing eight distinct units could otherwise need seven common units and the ninth.

State the common bundle in the model and A.1. Preserve the reduced payoff.

### TW19-03 · 298–305, 663–677

exposition · minor · scope · Open to assessment

The display omits the share arguments, leaving the forecast for each open policy implicit.

The proposition refers to all combinations and A.4 defines them separately with a single closed reference.

A local reminder may help. The test already admits retention at equality, while the P3 region gives strict retention.

Optional clarification of notation only.

### TW19-04 · 244, 648, 815

exposition · minor · scope · Open to assessment

The two passages both point to A.5 and the target bears the bold heading ‘Proposition 2. Expansion under an unchanged decision rule.’

The existing cross-reference reaches a section with a unique explicit heading. Adding its title would be a navigation preference.

No correction required. Retain the present heading.

### RX19-01 · 35, 307, 689–723, 815–827

exposition · minor · mechanism · Open to assessment

The text at 307 reports the alignment bound without saying which way the old frequency varies in A.4.

At .50, T_F=.25<.26. The minimum open threshold exceeds .28, so discretion removes demands at that same feasible base. Under the imposed schedule 2/3−.48<.40 bounds the benefit per unit of v from above.

This is the communication issue isolated in D19-01. In the witness suspension follows every failure. A larger base raises the loss and effort. The threshold falls. Even a fall in demands as the base shrinks cannot reduce expected alignment enough to fund release under the schedule.

Explain the sign once in the text. Count the overlap with D19-01 only once.

### RX19-02 · 216, 282–290, 659, 873

exposition · minor · scope · Open to assessment

‘Payment alone says nothing’ can be read to preclude learning the sign even in a known market.

As a general statement across environments it correctly denies a universal sign. The later conditional test is explicit.

At μ=.70 the two negative financing margins exclude the lower two shares. Observing payment leaves .21, which exceeds .200143. No probability over forecasts is required.

Distinguish the general claim from inference at known primitives when introducing payment.

### RX19-03 · 131, 309, 388–395, 698–702

exposition · minor · scope · Open to assessment

The verbal quantifier is stronger than π_F=1 at the lower endpoint.

The tie rule and continuity establish the difference in TW19-01. In the separate A.4 economy the minimum closed valuation strictly exceeds the threshold at the closed root.

Make the same local correction as TW19-01, with no second penalty.

### RX19-04 · 22, 25–29, 94–100, 546

exposition · minor · scope · Open to assessment

The abstract says switching becomes cheaper without distinguishing the price of the alternative from a fee to switch.

The net cost of using the fallback does fall. The body explicitly sets the switching fee to zero and defines the common return to repetition.

A reader of the abstract could miss why a threat matters when substitution is free. The lower price and the return to repetition are separate.

Optional precision. Say that release lowers the price of the fallback and that switching forfeits the return to repeat use.

### RX19-05 · 242–244, 815–827

exposition · minor · scope · Open to assessment

The sentence about fewer than 80% buying leaves the conditioning forecast implicit.

The immediately preceding reference to 80% and the explicit residual at 821 supply the intended interpretation. There is no incorrect equilibrium count.

At .80 the open response is below .80. The .83 forecast reproduces itself. The first calculation establishes a lower root by continuity with the lower endpoint sign.

Name the .80 forecast in the buyer-response sentence.

## Unsafe fixes and owner decisions

D19-02 · needs_design · Decline as a required revision. A field protocol would need its own treatment timing and assumptions.

## Unresolved items

None in the scope of this assessment.

## Adjudication verdict

READY_FOR_IMPLEMENTATION · 2026-12-19T07:47:02-0300

Technical assessment only. This record authorizes no further edits or external submission.

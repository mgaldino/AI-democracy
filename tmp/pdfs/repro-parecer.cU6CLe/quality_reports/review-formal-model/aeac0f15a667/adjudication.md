# Formal model review · adjudication

## Source and contract identity

ia_diffusion.Rmd · SHA-256 aeac0f15a6672a2d7342bb83b46001e4f1e5abdb67a1181526a3d8cd477f4d19

ia_diffusion:aeac0f15a667:round1 · PASS · contract SHA-256 1e829531151289108269a39aace66821a6082569a3b8e432317c9857602b6bc2

D · quality_reports/review-formal-model/aeac0f15a667/design.md · 5eb6bc0e7275c95659f0e19cea84fa5b8d0ac236fca9eced2b9eb2a9b53e9d28

T · quality_reports/review-formal-model/aeac0f15a667/technical.md · 8feecf052f38367373d84ffc8c64c4f77766f998516ee0f0a7ba686114187d00

X · quality_reports/review-formal-model/aeac0f15a667/exposition.md · a598a2ad9ab0a905c2c45c40729eeead5b47587b8677f6210cdd4797adf4323f

## Executive disposition

total 19 · held_decisions 3 · confirmed 6 · partial 11 · refuted 2 · unresolved 0

Findings are normalized individually. Repeated observations count by reader, not by distinct defect. Full wording is retained in the linked round files. Line numbers refer to the Rmd. Numerical checks use [the independent script](check.cjs) and [results](checks.md).

## Findings table

|ID|Status|Issue|Change|
|---|---|---|---|
|D1|PARTIAL|The insurer vignette invites an individual reading of a market response.|safe|
|D2|PARTIAL|Explain why reversing a failed certification is politically costly.|owner_decision|
|D3|PARTIAL|Distinguish the strict sign-preserving subset of Corollary 2.|safe|
|D4|PARTIAL|The country exercise lacks a concrete discriminator for low and intermediate stakes.|needs_design|
|T1|CONFIRMED|Sales can mean signatures or served contracts.|safe|
|T2|PARTIAL|The verbal deterrence prediction can be read as unconditional.|safe|
|T3|REFUTED|Offer an explicit buyer-weight interval for the sign-preserving case.|owner_decision|
|T4|CONFIRMED|Temporary symbols collide across proofs.|safe|
|T5|PARTIAL|The first identity suppresses risk evaluation points.|safe|
|T6|CONFIRMED|The primitives for Proposition 2 are dispersed.|safe|
|T7|PARTIAL|Uniform individual types and a uniform cross section differ.|safe|
|T8|PARTIAL|Define what stays fixed in the random offer comparison.|needs_design|
|X1|CONFIRMED|Why B changes from 1.50 to 1.38 becomes apparent only in A.9.|safe|
|X2|PARTIAL|The verbal three-case partition omits the excluded bands.|safe|
|X3|REFUTED|Move the electoral timing into the introductory vignette.|owner_decision|
|X4|CONFIRMED|Terminology switches between adoption, signing and service.|safe|
|X5|CONFIRMED|d switches meanings.|safe|
|X6|PARTIAL|The empirical column labels could suggest continuous shares.|safe|
|X7|PARTIAL|The funding consequence is separated from the middle column.|safe|

## Evidence and reasoning by finding

### D1 · PARTIAL

scope_or_consistency · moderate · mechanism · L25–29,47,80–82,111,323–334

The last sentence in L25 attributes the contract to the insurer’s backup alone. At zero common risk the private contrast is −.068. L327–334 explicitly separates the contrasts. At positive common risk above .272 the private effect can be positive in this example. The ambiguity is local. A single atomless firm cannot change political risk. checks.md, compare .456 and zero common risk.

Name the adoption of usable backups by other firms in the deterrence example.

### D2 · PARTIAL

scope_or_consistency · moderate · mechanism · L109–123,389–405

What outsiders can verify about failure and continued supply remains implicit. L109 already specifies a public condition, domestic pressure, the cheapest way to preserve service and no renegotiation. The remaining scope question is observability. The cost itself is an explicit primitive. At Z=0 almost surely, p=D=a=0 and the tie rule gives ordinary service.

A limiting case may help. Keep the existing domestic rationale.

### D3 · PARTIAL

exposition · moderate · scope · L22,272–280,549–560

The weak inequality includes stagnation and the criterion allows g≤0. The precise narrower case is implicit. L22 restricts this result to an example, and Table 2 establishes it. A.9 correctly handles equality. A one-line implication would bridge two different claims. No proof error. checks.md, .25 and .36 cases and weight bounds.

Explain why unchanged strict national signs require g>0 and a strict world decline requires a strict left inequality. Keep the corollary’s broader scope.

### D4 · PARTIAL

method · minor · measurement · L31,286–290,315,321–336

There is no operational measure for whether a partner would cooperate absent a demand. L286 and L336 already specify the required political and procurement comparisons. L315 rules out voting distance as a proxy. A measurement example could help. A before/after comparison cannot itself identify coercion.

Consider documenting prior requests, a viable backup and changes in terms for the same task. Leave causal identification open.

### T1 · CONFIRMED

scope_or_consistency · moderate · measurement · L35,80,147,155,193,413–418

L155 asks about sales while the corollary compares n. L193 and A.2 value realized service. Opposite signs within the illustrated family make this material even though the formulas are correct. checks.md, .30 gives .40819 signed but .20163 served against .40 and .21760.

Use share signing at procurement for n and expected served share for n(1−q).

### T2 · PARTIAL

overclaim · moderate · scope · L22,35,141–147,219–228,541

The sentence beginning Where the copy deters omits the competitive loss condition. The abstract opens with a possibility. Proposition 1 gives the exact test and the example satisfies it. Only the local phrasing overreaches. The conditional theory survives the counterexample. checks.md, change only bO to .35. Release still deters and is funded, but share falls.

Tie that sentence to the example or require savings greater than substitution.

### T3 · REFUTED

exposition · enhancement · scope · L22,272–280,549–558

The abstract claims an example, Table 2 supplies it and A.9 proves precisely the stated broader condition. The added interval is correct and optional. No missing theorem is needed for validity. D3 handles the narrower exposition issue. checks.md verifies both boundaries. At fixed N only feasible shares apply.

Use the interval as an illustration if space permits. The lower endpoint allows stagnation.

### T4 · CONFIRMED

exposition · minor · notation · L213–228,274,394,459,497–520,549–554

d denotes competition and a cost ratio, s an exposure and an increment, L a loss and later a threshold. Local definitions work but the symbols change roles across linked arguments.

Reserve d,g,s for aggregation and use the indexed loss and a different ratio symbol.

### T5 · PARTIAL

exposition · minor · notation · L119–145,157–163,413–418

L133 shows q without arguments just before two different evaluation conventions. L131 says subtract the two fixed points and A.2 spells out own-root evaluation. The text can clarify the first display without changing the result.

Show qF(nF) and qO(nO) once.

### T6 · CONFIRMED

exposition · minor · scope · L149,165–170,211–233,268,517–541,556

Figure 2 inherits Table 1, Figure 3 uses .36 and Table 2 reverts to .25. The cross-references are accurate. Reconstructing the band for a national comparison requires several jumps. ia_mu_limites.csv places 1.80 below LO at .25 but in the open multiplicity band at .36.

Collect fixed primitives and mark the switch in open loss.

### T7 · PARTIAL

scope_or_consistency · minor · assumptions · L80,127–131,409

L80 states an individual marginal distribution. Correlated uniform draws need not yield a uniform mass. L129 and A.2 use the conventional deterministic mass interpretation for a continuum. The intended population is clear from the solution. This is a precision issue.

State that the mass of firms with type at most x is x on the unit interval.

### T8 · PARTIAL

method · minor · identification · L321–336

L323 leaves assignment saturation and any dependence on peers’ identities unspecified. L323 treats an offer effect. L327 explicitly imposes common risk for the numerical illustration and L336 separates deterrence. The design-specific contrast can be defined without a pure private interpretation. The latter requires stronger assumptions.

Specify a fixed quota and common exposure under reassignment if a private contrast is intended. Do not assume a tested intervention.

### X1 · CONFIRMED

exposition · moderate · mechanism · L57–68,260–280,556–558

L280 reports +.004 without bridging the first example to the worldwide payoff calculation. The difference is politically consequential even though purchases stay fixed. checks.md gives −.0248 versus +.0040 in total.

Contrast 1.50 and 1.38 alongside Table 2.

### X2 · PARTIAL

scope_or_consistency · moderate · scope · L35,111,205,219–233,537–541

L35 gives an unqualified sequence of stakes. L111, Proposition 2, Figure 3 and A.8 explicitly separate multiplicity and limit the family. The opening needs a scope cue only. Selection remains outside the model.

Qualify the sequence by the family and unique shares under both policies.

### X3 · REFUTED

exposition · minor · timing · L25–37,84–106,111

The opening already contrasts present integration and future suspension. Figure 1 explicitly locates procurement before the election. A valid alternative order alone does not establish a defect.

Optional sentence if shortening other introductory material.

### X4 · CONFIRMED

scope_or_consistency · moderate · measurement · L35,47,147,155,193,413–418,474

Sales denotes the purchase comparison in L155 and lost service elsewhere. L47 calls the outcome adoption without the supplier. This repeats T1. The denominator is explicit at L29 and in the model. See T1.

Use supplier choice consistently. Count the issue once.

### X5 · CONFIRMED

exposition · minor · notation · L274,459–465,532–535,549–552

The ratio c/ℓ and loss bF−bO share d in adjacent arguments. This is the same issue as T4.

Use a different symbol for the ratio.

### X6 · PARTIAL

exposition · minor · measurement · L290–315

The short labels omit the events to which the coefficients refer. The note specifies both events and the text correctly reads the estimates. Only standalone legibility is at issue. No change in outcome or inference. modelos.csv confirms all six estimates, confidence limits and sample counts after rounding.

Name the binary events in the headers.

### X7 · PARTIAL

exposition · moderate · scope · L263–280,549–560

The stand-alone table does not say Beijing would decline under an anticipated rule. The note conditions both columns on release and L280 gives retention explicitly. Repositioning improves portable interpretation. No missing counterfactual in the text. checks.md verifies the funding comparison.

Include 51.40% under anticipated retention in the note without turning 49.82% into an equilibrium outcome.

## Unsafe fixes and owner decisions

Keep unique adoption in both regimes for the headline comparison. Do not assign probabilities to roots or infer political valuations from traffic. Do not change financing or political discretion to force a result.

D1 · Name the adoption of usable backups by other firms in the deterrence example.

D2 · A limiting case may help. Keep the existing domestic rationale.

D4 · Consider documenting prior requests, a viable backup and changes in terms for the same task. Leave causal identification open.

T3 · Use the interval as an illustration if space permits. The lower endpoint allows stagnation.

T8 · Specify a fixed quota and common exposure under reassignment if a private contrast is intended. Do not assume a tested intervention.

X2 · Qualify the sequence by the family and unique shares under both policies.

X3 · Optional sentence if shortening other introductory material.

## Unresolved items

None.

## Adjudication verdict

READY_FOR_IMPLEMENTATION. The current source and contract match. Only supported defects count. Optional extensions remain with the author. Review carries no authorization to edit.

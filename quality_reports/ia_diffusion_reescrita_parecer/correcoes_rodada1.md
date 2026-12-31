# Corrections, round 1

From: main session (reviewer). To: the implementer. Date: 2026-12-31.
Line numbers refer to the current `ia_diffusion.Rmd`. The driver, the certificate and the figures ran without failures: every new number in the text matches the outputs. All 56 findings were addressed. What follows is what remains.

## A. Build
1. The PDF does not compile. Pandoc expands `\bproof`/`\eproof` and drops the closing when it is glued to a paragraph. Tested fix: in the YAML, under `pdf_document`, add `md_extensions: "-latex_macros"`. With it all nine proofs open and close.
2. L603/L639: the braces around the notation table print as literal "{" and "}". Use `\begingroup\small` and `\endgroup` as raw LaTeX.
3. The notation longtable consumes a table number (numbers jump from 4 to 6). Add `\addtocounter{table}{-1}` after it.

## B. Mathematics and claims
4. L1189, last sentence. "the threshold is smaller still there and every administration demands alignment" is not shown for all shares below the bound. Say what is shown: the bounds of the first step hold from n = 0.1 on, so T_C is smaller still between n_O^all and B_C-h/(1+r), and no open share lies below n_O^all. State the first step for [0.1, 0.21] accordingly. Same comment in `closed_schedule()` of the certificate.
5. L838: the labels (i)-(iv) are conditions of the lemma and (i)-(vi) comparisons of Proposition 3. Write "comparisons (i), (ii) and (iii)", "comparison (iv)", and so on. Also L443-L452 where ambiguous.
6. L162: "If R<=0, the developer publishes without payment". At R=0 the developer is indifferent. Write "If R were zero or negative, release would need no payment, and the question of who pays would not arise."
7. `closed_schedule()`: in `forced(BO, F(".1134")) < 0 < F(".1134") - F(".1132")` the second inequality is trivial. Remove it.

## C. Items the report asked for that are only partly done
8. T-13. Figure 4 keeps different scales, and the band is a sliver at the top of A and at the bottom of B, so the condition is not visible. Use one common vertical range in both panels, about 0.605 to 0.720, common ticks, and the band from max M_C to min M_O shaded across both. In the band of A the only thing crossing is the vertical at 20.03%; in the band of B, the vertical at 21%. That is the condition. One label "Complete deterrence, unique shares" inside the band, placed clear of the verticals. Put "One equilibrium" next to the 0.631 line and "Three equilibria" next to the 0.708 line. Keep the inset in A in empty space, give it a small vertical scale or a title such as "Detail near mu = 0.631", and explain it in the caption. No label may touch a curve, a vertical, another label or the frame. Delete "The panels use different scales" from the caption.
9. Figure 3A. The labels 20.03% and 21.00% overlap, and the open curve crosses "Electoral band". Put the two share labels on different sides of their lines (or at different heights) and move the band label to an empty place. In both panels keep the dotted lines from crossing the labels. Caption: say that the second dotted line marks the open share under discretion.
10. X-14. Pointers to the appendix in the body rose from 25 to 30, and the report asked for fewer. Bring them to 20 or fewer. One pointer per result is enough.
11. T-17. Seven numbered equations are never cited: eq:excep, eq:threshold, eq:residual, eq:RA, eq:wash-pref, eq:required, eq:local. Cite them where the text refers to them in words (for instance the adoption equation in Lemma 2 and in A.1, A.5) or remove the number.
12. T-21. A.1 still repeats definitions now displayed in the body (L659-L668). Refer to the numbered equations and keep in A.1 only the derivations.
13. T-04. "regime" survives at L681, L1074 (twice) and L1095. Use "policy".
14. X-09, L46. "The two questions are linked" refers to questions not yet presented as two. Write something like: "The paper therefore asks two questions. Why would Beijing pay? What do American sales reveal about Washington's demands? The answer to the second isolates the change in Washington's behavior on which the first rests."
15. X-17. "Proof of the test." (L1045) has no end mark. Use the proof environment.

## D. Length
The body went from 14 to 17 pages and Proposition 3 from p. 9 to p. 14. Most of the growth is what the report asked for. Aim at 16 pages or fewer by cutting what does no work:
16. The search disclosure appears three times (note to Table 1, note to the markets table, A.7). Keep it in the note to Table 1 and in A.7. In the markets table keep only the sentence on v, R, phi.
17. L347: reduce to one sentence with the result (a gain with no switch at either share requires multiple equilibria under both policies). A.3 has the argument.
18. L428: shorten. Keep that the schedule gives the prior rule's outcomes in the main market, that this market shows no rule reacting to sales, the convention in one clause, and the region.
19. L472: "is a special case and does not replace Proposition 3" answers an objection nobody has raised in the paper. Say directly what the proposition adds: its open set includes markets where the closed schedule reacts to sales and markets with small perturbations of the exception cost.
20. L376: cut the second half (0.70 against 0.708) to one sentence.
21. Table 2: widen the first column or shorten its entries, so that rows do not wrap awkwardly, and add a little space between rows.

## E. Small points
22. L93: "The partner is better off upon release in these rows" holds for every row of the table. Say so.
23. Note to Figure 1: say that alignment is not defined in the benchmark row (dash).
24. The exceptions market: the note may say that it is constructed in Appendix A.2.
25. Remove double blank lines in A.4 and A.5.

Rules as in the first stage: edit only the files on the list, run nothing, render nothing, commit nothing, no reference to earlier versions in the paper, direct affirmations, no "not X but Y". The statements of the propositions and lemmas stay as they are except where an item above says otherwise. Append to `relatorio_implementacao.md` a section "Rodada 2" with one row per item (1 to 25).

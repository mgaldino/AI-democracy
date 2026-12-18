# Abstract revalidation · substantive_scoped

## Identity and integrity

| Record | Contract | SHA-256 of ia_diffusion.Rmd | SHA-256 of output/pdf/ia_diffusion.pdf |
|---|---|---|---|
| [Prior](../c002559a6de1/sha256.txt) | ia_diffusion:c002559a6de1:round1 | `c002559a6de1bc72180dfdad44c6b0829cf7ed2b0908b670ad1f972a562237ed` | `8f7f31e3e09b12eb86e70c66b65952a0063f538e997434266f6df2f98b07c00c` |
| [Current](sha256.txt) | ia_diffusion:3f14e1996f49:round2 | `3f14e1996f499394596e478b79fbca31b738a8ffd49d08fcb1d0849fbb65ac03` | `d36d0ee174eac18e9a362463dbecfb7e3b28e680c62912dd72904a3feb26f876` |

The prior Rmd and PDF in `/private/tmp/ia-timing.ODH8FY/before_abstract/` match their recorded hashes. The prior JSON validated against that Rmd. All eight current manifest entries matched. The six supporting files have identical hashes across manifests.

The [source diff](abstract.diff) changes only L22. The [PDF text diff](pdf.diff) shows the edited abstract and reflow on p. 1. Directory comparison of the supplied renderings in `/private/tmp/ia-timing.ODH8FY/{case1,f1}/` found changes only in article.txt and page-01.png. Pages 2–12 are byte-identical as PNGs. Tables, captions, figures, formulas, notes and proofs retain their locations. There are 5,294 words including markup, 393 lines and 12 pages.

## Interpretation and dependencies

The abstract now quantifies the constrained continuation, distinguishes the prior funding choice and specifies discretion for Washington's preference. This changes the explicit scope of the opening illustration. The body already established all three points. C01–C09 retain their IDs. C06 gains the L22 anchor and explicit rounding and funding boundaries. C04 also appears directly in S01. No claim was added or removed.

| Reviewer | Reexamined material and resolution |
|---|---|
| [reframe](section_reads/section_01_frame.md) | S01 L22,43,54,66. The 37.2% figure uniquely locates the illustration at loss 0.36. Table 1 and Figure 2 share 40% to 56%. |
| [repolitics](section_reads/section_04_politics.md) | S04 L151–165,169–189. Mandatory certification keeps discretionary exceptions. Conditional on release, US share falls to 37.19%. Anticipating ΔC≈−0.0769, Beijing retains and the closed share remains 40%. With discretion ΔC=0.024 and ΔU=0.0432. |
| [recases](section_reads/section_07_cases.md) | S07 A.5–A.7, especially L376–393. The constrained root lies between 0.37192 and 0.37193, consistent with the final figure data row and 37.2%. Fixed risk gives 39.584% only as accounting. |
| macro | Checked L22 against S04, S07 and figure data. A.7 establishes uniqueness despite possible demands at low forecasts. S03 and A.3 impose stricter sufficient conditions. The stronger backup at 0.25 still permits expansion under mandatory certification. |

## Reused readings

The following round 1 reports were preserved verbatim. Each link identifies the original and its corresponding round 2 copy. File hashes were compared in both directories. No new reading is attributed to the original reviewer.

| Original | Copy | SHA-256 in both locations | Integrity and scope |
|---|---|---|---|
| [game](../c002559a6de1/section_reads/section_02_game.md) | [S02](section_reads/section_02_game.md) | `63e9e37b127cc4fb92f26f74ab3e45890178f19216e0e1095eeaccb012bddc00` | L70–106. Timing and discretion unchanged. |
| [demand](../c002559a6de1/section_reads/section_03_demand.md) | [S03](section_reads/section_03_demand.md) | `0952a06608cc0fdc60cf8a8b70837f04c24b40aedba4613a0e4e842f62b1ada0` | L107–148. Proposition unchanged. L22 resolves the reader's question about the backup. |
| [evidence](../c002559a6de1/section_reads/section_05_evidence.md) | [S05](section_reads/section_05_evidence.md) | `809ce1bb39c5bf87be73e95451816e9764d69d0aec218175eef20a0e9183015f` | L193–237. Country evidence stays descriptive. No new empirical claim. |
| [proofs](../c002559a6de1/section_reads/section_06_proofs.md) | [S06](section_reads/section_06_proofs.md) | `5d6790cecf80338bc28bcf2a22e3679bc87ef82938d3d9c64f2cc91f990b7aa0` | L271–342. General identities, proposition and funding threshold unchanged. |

## Gate checks

**PASS** for coverage (7/7), anchors (L22 linked to A.7), scope (conditional release separated from funding), nonclaims (37.2% cannot be treated as realized after retention), preferred specification (causal estimation inapplicable), ambiguities (none unresolved) and source hash (8/8 manifest entries). Main comparisons retain unique adoption under both policies. Multiple equilibria remain separate with no selection by country. This checks interpretive fidelity only.

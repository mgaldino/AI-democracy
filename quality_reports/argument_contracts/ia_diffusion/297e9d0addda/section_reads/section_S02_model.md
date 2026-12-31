# Section read S02: "The model" (Rmd 88-162, Figure 2) and Appendix A.1 (Rmd 501-545)

- Source: `ia_diffusion.Rmd`, SHA-256 `297e9d0adddaa3754c7c8868661ab595195317b9ec57aedc2fbf08e82a65c242`, confirmed with `shasum -a 256` before reading.
- PDF locators: main section on pp. 3-5 (starts at the foot of p. 3, ends at the foot of p. 5; p. 6 opens the next section), Figure 2 on p. 4, A.1 on pp. 16-17.
- The whole Rmd was read to resolve cross-references. Nothing else under `quality_reports/`, `model/`, `notes/` or `output/` was opened, apart from `section_map.md` and `sha256.txt` in this same folder.
- "L" below means Rmd line. "Derived here" marks something I worked out from the text that the paper does not display.
- Rederivations are by hand algebra. No code was run for them.

## 1. Thesis of the section

A US service that may be cut off at renewal still attracts buyers, because the first delivery cannot be undone; what a buyer risks is the experience a Chinese start would have earned (L98, L131, L511). The cutoff risk buyers anticipate is itself produced by three later decisions, each of which depends on the American share: Washington's demand, the partner's concession and Washington's exception after a failed certification (L143-156). An equilibrium share is therefore a forecast that reproduces the choices it induces, a zero of the residual $S_j$ (L158-162). Release enters this system through one primitive, $B_j$, the current American advantage net of price: it lowers $B_{\mathrm C}$ to $B_{\mathrm O}$ (L92-96, L503).

## 2. The game

### Players

| Player | Role | Locator |
|---|---|---|
| Beijing | Can offer a payment $\tau$ for verifiable release of weights | L90, L108 |
| Chinese developer | Accepts or refuses | L90, L108, L129 |
| Unit mass of firms (buyers) in the partner country | Choose a supplier on each of two dates | L92, L109, L114 |
| Washington | After the election, chooses ordinary service or certification; after a failed certification, grants an exception or suspends | L111, L113, L123-125 |
| The partner (government of the buyers' country) | Chooses additional alignment $a$ | L112, L123 |
| Nature | Types $x$, electoral shock $\varepsilon$, certification outcome, exception cost $Z$ | L92, L123, L125 |

US suppliers make no choice: US rates and unit costs are set before Beijing moves (L127), and their margins enter Washington's payoff. "The partner" has no formal introduction in the "Players and technology" paragraph; it first acts in the model at L112 (Figure 2) and L123.

### Information

- Public: the access regime (L505), the initial share $n$ (L109, L521), $\beta$ after the election (L123 "reveals", L505 "publicly reveals"), the certification requirement (L123 "publicly require"), access status before the second purchase (L114, L505).
- Private to each firm: its permanent type $x$ (L92, L503).
- Learned by Washington only after failure: $Z$ (L113, L125, L523). At its demand decision Washington knows $\beta$ and the distribution of $Z$ (it uses $D(n)$, L145, L151). The partner chooses $a$ before $Z$ is known (it uses $p(n)$, L147-150).
- The payment "reveals no private information" (L129).
- Not stated: whether Washington or firms observe $a$ itself, and whether $Z$ becomes public. Neither enters a later decision rule: the exception compares $Z$ with $m_2n$, and the second purchase depends on access.

### Exact timing (Figure 2, L107-114, PDF p. 4; A.1, L505, p. 16)

| Step | Who moves | What happens | Known to the mover |
|---|---|---|---|
| 1 Release | Beijing, then developer | Beijing can offer $\tau$; developer accepts or refuses. Accepted: regime O. No offer or rejected offer: regime C (L545) | Primitives and distributions |
| 2 First purchase | Firms, simultaneously | Each picks a US or Chinese supplier. Service is delivered, first margins are earned, $n$ is public | Regime, own $x$ |
| 3 Election | Nature | $\beta=\mu+\varepsilon$ revealed | |
| 4 Access terms | Washington | Ordinary service or certification | Regime, $n$, $\beta$ |
| 5 Alignment | Partner | Chooses $a\in[0,1]$. If required, certification follows and fails with probability $1-a$ | Regime, $n$, $\beta$, access terms |
| 6 Only after failure | Washington | Learns $Z$; grants an exception or cuts service | Above plus $Z$ |
| 7 Second purchase | Firms, simultaneously | Observe access and choose again; switching is free and immediate | Access, own $x$, own first supplier |

Only second-period service can be put at risk (caption, L120).

### Payoffs

**Buyers** (L92-98, L503-507). Chinese payoff without experience normalized to zero.

- Date 1: $g=B_j-x$ from a US start, $0$ from a Chinese start.
- Date 2 with access: $\max(g+h,0)$ for a US starter, $\max(g,h)$ for a Chinese starter.
- Date 2 after a cutoff: $0$ and $h$ respectively.
- The date 2 net payoff is discounted by $1/(1+r)$.

**Partner** (L123, L528). Pays $ca^2/2$ and values domestic firms' net earnings at renewal in the same units. Objective displayed in A.1: minimize $ca^2/2+(1-a)p\mathcal L_j$ under certification, $ca^2/2$ under ordinary service. No level payoff is displayed.

**Washington** (L127, L523, L528). First margin $m_1n$, second margin $m_2n$ if service continues, plus $\beta a$ whether or not certification passes, minus $Z$ if it grants an exception. Compared with ordinary service, certification yields the increment $\beta a_j-(1-a_j)D$. Ex ante (L203-204, outside S02): $U_j=(m_1+m_2)n_j+V_j$ with $V_j=\mathbb E[(\beta a_j-(1-a_j)D)_+]$.

**Developer** (L127, L200, L629). Release forgoes $R>0$; accepts iff $\tau\ge R$.

**Beijing** (L127; net condition at L200 and L629). Loses $v$ per unit of alignment. The transfer stays in China, raising it costs $\phi\tau$. No displayed payoff in S02. Derived here from L127, L629 and L635-639, up to a constant: retention $-vA_{\mathrm C}$; release $-vA_{\mathrm O}-R-\phi\tau$. At $\tau=R$ the gain from release is $vR_A-(1+\phi)R$, which is the condition printed at L200.

### Strategies

Described in words, not written as a formal profile. Derived from the text: an offer $\tau$ or none; an acceptance rule; for each firm a first supplier given the regime and a second supplier given access; for Washington a demand rule in $(\beta,n,j)$ and an exception rule in $(Z,n)$; for the partner an effort rule given access terms, $n$ and $j$.

### Equilibrium concept, refinements and tie rules (L129, L521, L545)

1. "Actions are sequentially optimal after every public history." No standard label (subgame perfect, perfect Bayesian) appears anywhere in the paper.
2. Firms move simultaneously on each date, take aggregates as given and forecast them correctly.
3. Refinement on payments: the same forecast of initial American adoption within each regime. This rules out coordination through a rejected offer or the payment alone. A.1 implements it: the specified closed continuation follows no offer and any rejected offer, the specified open continuation follows every accepted offer (L545).
4. Off-path composition: after an unexpected share, the lowest $n$ types are assigned to US starts (L521).
5. No individual deviation changes the share (L521).
6. Ties. Developer accepts. Washington chooses ordinary service over a demand and an exception over suspension. Beijing retains when indifferent between release and retention, and pays the smallest amount among equally attractive accepted offers. Buyer ties are described as null (L515) with no assignment rule.
7. No selection among admissible forecasts and no probabilities over them (L129, L545).

### What is fixed and what varies across regimes

- Varies with $j$ as a primitive: only $B_j$ (with $d=B_{\mathrm C}-B_{\mathrm O}$).
- Fixed across C and O: $h$, $r$, $c$, $m_1$, $m_2$, $G$, $\mu$, the law of $Z$, the law of $x$, $v$, $R$, $\phi$. A.1 states "independent of policy" for the margins (L503) and "in either regime" for $h$ (L503). American technology is unchanged (L90).
- Functions of $n$ that do not depend on $j$: $p(n)$, $D(n)$.
- Functions that depend on $j$ through $B_j$: $\mathcal L_j,a_j,T_j,\pi_j,Q_j,A_j,q_j,S_j,I_j,E_j,V_j,U_j$.
- Relaxed elsewhere: policy-specific margins (L597), margin compression and a revised $B_{\mathrm O}$ (L749-770), $R(n_{\mathrm C})$ and $\Delta H$ (L270, L635-639). Across countries only $\mu_i$ varies (L297).

## 3. Assumptions

### Explicit

| # | Assumption | Locator | Where used |
|---|---|---|---|
| 1 | Training is complete; American technology unchanged by release | L90 | Release acts only through $B_j$ |
| 2 | Release is verifiable | L90 | Payment for release, step 1 |
| 3 | Closed weights still leave a hosted Chinese fallback; the Chinese option is available on both dates | L90, L503 | Date 2 values after a cutoff, L507 |
| 4 | The local copy runs independently of US infrastructure; an equally cheap independent hosted offer would do the same | L90 | Interpretation of $B_{\mathrm O}$; L432 asks to verify it in the field |
| 5 | Unit mass of firms, the same task twice, permanent private $x\sim U[0,1]$ | L92, L503 | Linear demand $n=B_j-hf_r$, $\mathcal L_j$, all later bounds, A.6 |
| 6 | Eight common units, a ninth only by US AI, need $1-x$ of it, each unit saves one | L92, L503 | $g=B_j-x$ |
| 7 | US net premium is $1-B_j$ | L92, L503 | $g=B_j-x$ |
| 8 | Models are tested before procurement; evaluation costs sunk | L94 | First choice depends on known $g$ |
| 9 | Repeating either supplier adds the same $h$ at date 2, in either regime | L94, L503 | L507-511; release leaves $h$ unchanged |
| 10 | Switching is free and immediate | L94, L503 | Date 2 maxima, L507 |
| 11 | Release does not make experience with a US supplier transferable | L94 | The benchmark at L135 and L513 would otherwise apply |
| 12 | $0<h<B_{\mathrm O}<B_{\mathrm C}<1$ | L96, L503 | Interior thresholds, $I_j\subset(0,1)$, $n>0$, A.6 at L859 |
| 13 | Only buyers discount, common finite $r\ge0$ across suppliers and policies | L98, L503 | $f_r$, $I_j$, L190, A.4 "Any finite discount rate" |
| 14 | No credit limits, no supplier-specific financing costs | L98 | Common $r$ |
| 15 | First service is delivered before any cutoff | L98, L503, L505 | L511; first margin sunk at L143, L528 |
| 16 | $\beta=\mu+\varepsilon\ge0$, $\varepsilon$ mean zero, $G$ continuous | L123, L523 | $\pi_j$ formula, continuity of $\pi_j$, $V_j\le\mu a_j$ at L543, L716 |
| 17 | Requiring certification has no initial cost | L123 | Demand condition $\beta a_j>(1-a_j)D$ |
| 18 | Effort cost $ca^2/2$, $c>0$, $a\in[0,1]$ | L123 | $a_j$ |
| 19 | Certification fails with probability $1-a$ | L123 | $a_j$, $Q_j$, $T_j$ |
| 20 | Washington values effort even after failure | L123, L528 | $\beta a$ is not multiplied by the pass probability again |
| 21 | Partner values domestic firms' net earnings at renewal in effort-cost units | L123 | $\mathcal L_j$ in the effort problem |
| 22 | After failure, only two options: suspend or bear $Z\ge0$ | L125 | $p$, $D$ |
| 23 | $Z$ learned only after failure | L125, L523 | $D(n)$ is an expectation at the demand stage |
| 24 | Shocks independent of types and of each other; certification drawn conditional on $a$ | L125, L523 | $q_j=\pi_jQ_j$, $Q_j=p(1-a_j)$ |
| 25 | $m_1,m_2>0$, set before Beijing moves, independent of policy | L127, L503 | $p$, $D$, $U_j$, $\Pi_j$; relaxed at L597, L749 |
| 26 | $R>0$, $\phi\ge0$, $v\ge0$; transfer stays in China | L127 | $K=(1+\phi)R$ at L200, L629 |
| 27 | Other changes in Chinese hosting profits omitted | L127 | Relaxed at L270, L635-639 |
| 28 | All players maximize expected payoffs | L127 | Throughout |
| 29 | Same adoption forecast within each regime | L129, L545 | Pairs in $E_{\mathrm C}\times E_{\mathrm O}$, Table 2 |
| 30 | Tie rules | L129, L523, L528, L533 | Weak and strict signs in $p$, $\pi_j$, $vR_A>K$ |
| 31 | $p$ continuous on the feasible adoption intervals | L147, L533 | Continuity of $S_j$, existence, compactness |
| 32 | Lowest $n$ types assigned to US starts at unexpected shares | L521 (not in the main text) | $n_2=n$ on $I_j$ |

### Implicit in the notation or derivations

| # | Assumption | Basis | Where used |
|---|---|---|---|
| I1 | Every firm buys from one of the two suppliers on each date; no outside option is mentioned | L507 normalizes the Chinese payoff without experience to zero | Date 2 maxima |
| I2 | The same $B_j$ applies on both dates | L92 "each time", L503 "Each period" | $g$ appears at both dates |
| I3 | A cutoff removes US service for all firms in the country at date 2 | L137 "across all American customers", L507 | $\mathcal L_j$ |
| I4 | Service continues when certification passes, and under ordinary service | Figure 2 step 6 "Only after failure"; L125 | $Q_j=p(1-a_j)$, $q_j=\pi_jQ_j$ |
| I5 | Technology, distributions and payoffs are commonly known | Correct forecasts (L129), use of $p$ and $D$ | All stages |
| I6 | $\varepsilon$ has a finite mean and $\mu\ge0$ | Mean-zero shock with $\beta\ge0$ | Integrable bound $\beta$ at L543 |
| I7 | $Z$ has no atom at $m_2n$ for feasible $n$; atoms elsewhere are allowed | Content of continuous $p$ (L147). Used that way at L661 ($Z=2$ a.s.) and L716 | $p$, $S_j$ |
| I8 | The laws of $Z$ and $\varepsilon$ do not depend on the regime | $p$, $D$, $G$ carry no $j$ | $\mathcal L_{\mathrm C}-\mathcal L_{\mathrm O}=nd$ is the only difference at a fixed share |
| I9 | Beijing internalizes the developer's lost income | "The transfer stays in China" (L127), confirmed by L629 and L637 | $K$ includes $R$ and $\phi R$ |

## 4. Claims and rederivations

| # | Claim | Locator (Rmd; PDF) | Evidence offered | Scope or hedge | Rederivation |
|---|---|---|---|---|---|
| 1 | $g=(1-x)-(1-B_j)=B_j-x$; with secure service a share $B_j$ starts with US AI | L92; p. 4 | Accounting | Secure service | Same. Mass of $x<B_j$ is $B_j$ |
| 2 | $h<B_{\mathrm O}$ leaves some firms with the US even if a cutoff is certain | L98; p. 4 | Follows from $n$ formula | Stated as an implication, not as necessary | Same. At $q=1$, $n=B_j-h/(1+r)\ge B_{\mathrm O}-h>0$. For $r>0$ the condition is sufficient, since $h<(1+r)B_{\mathrm O}$ already gives $n>0$ |
| 3 | Payoff difference $g+\{(1-q)[\max(g+h,0)-\max(g,h)]-qh\}/(1+r)$ | L509; p. 16 | Date 2 values by access state | $q$ taken as given | Same |
| 4 | Sign outside $[-h,h]$: at least $g-h/(1+r)>0$ for $g>h$; equal to $g-h/(1+r)<0$ for $g<-h$ | L511; p. 16 | Direct | | Same. For $g>h$ it equals $g+(1-2q)h/(1+r)$; for $g<-h$ the bracket is $-h$, giving $g-h/(1+r)$ |
| 5 | $g=hf_r(q)$, $f_r(q)=q/(2+r-q)$, $n=B_j-hf_r(q)$ | L131-134, L511; pp. 5, 16 | Middle region | $q\in[0,1]$ | Same (R1) |
| 6 | $n\in I_j=[B_j-h/(1+r),B_j]$ | L160, L511; pp. 5, 16 | Range of $f_r$ | | Same. $f_r(0)=0$, $f_r(1)=1/(1+r)$, $f_r$ increasing |
| 7 | With $h=0$ or fully transferable experience the share is $B_j$ whatever the risk | L135, L513; pp. 5, 16 | Continuation values coincide | Benchmarks outside $h>0$ | Same. $h=0$: both starts give $\max(g,0)$ or $0$. Transferable: both give $\max(g,0)+h$ or $h$ |
| 8 | With access, customers repeat their supplier | L137, L515; pp. 5, 16 | US starters have $g\ge0$, Chinese starters $g\le h$ | "Up to null ties" | Same. The threshold lies in $[0,h/(1+r)]\subseteq[0,h]$ |
| 9 | $\mathcal L_j(n)=n(B_j+h)-n^2/2$ | L139, L517; pp. 5, 16 | Integral | Equilibrium composition | Same (R2) |
| 10 | At the same share release reduces the loss by $nd$; at different equilibrium shares there is no general ordering | L141, L519; pp. 5, 16 | Subtraction | "same share", "in the overlap" | Same |
| 11 | $\mathcal L_j'(n)=B_j+h-n\ge h$ on $I_j$ | L519; p. 16 | Derivative | On $I_j$ | Same, using $n\le B_j$ |
| 12 | Exception iff $Z\le m_2n$; $p=\Pr(Z>m_2n)$; $D=\mathbb E[\min\{Z,m_2n\}]$ | L143-146, L523-525; pp. 5, 17 | Comparison of $Z$ and $m_2n$ with the tie rule | After failure; first margin already earned | Same |
| 13 | $a_j=\min\{1,p\mathcal L_j/c\}$, unique | L148-150, L526-528; pp. 5, 17 | First- and second-order conditions, projection | Under certification; $a=0$ under ordinary service | Same (R3) |
| 14 | More customers raise the partner's stake and make Washington less willing to suspend | L151; p. 5 | $\mathcal L_j'>0$, $p$ nonincreasing | No net sign for $a_j$ or $q_j$ is claimed here | Same |
| 15 | Demand iff $\beta a_j>(1-a_j)D$ | L151, L528; pp. 5, 17 | Increment over ordinary service | Tie to ordinary service | Same (R4) |
| 16 | $T_j=(1-a_j)D/a_j$, $\pi_j=1-G(T_j-\mu)$, $Q_j=p(1-a_j)$ | L153, L530-531; pp. 5, 17 | Rearrangement | $T_j=\infty$ if $a_j=0$ | Same (R4, R5) |
| 17 | $A_j=\pi_ja_j$, $q_j=\pi_jQ_j$ | L156, L531; pp. 5, 17 | Independence | $Q_j$ defined even when $\pi_j=0$ | Same (R5) |
| 18 | At $a_j=1$ a demand involves no suspension | L533; p. 17 | $Q_j=0$ | | Same. There $T_j=0$ and $\pi_j=1-G(-\mu)=1$, since $\beta\ge0$ and $G$ is continuous |
| 19 | If exceptions were always free, $p=D=a_j=0$, ordinary service in both regimes, no reason for Beijing to pay | L156; p. 5 | Substitution of $Z=0$ and the tie rule | $Z=0$ almost surely (L539) | Same. The increment is $0$, so the tie rule selects ordinary service; $A_{\mathrm C}=A_{\mathrm O}=0$ |
| 20 | Equilibrium shares are the zeros of $S_j(n)=B_j-hf_r(q_j(n))-n$ on $I_j$ | L158-161, L533-537; pp. 5, 17 | Necessity by buyer optimality, sufficiency by constructed continuations | Same forecast within regime | Same (R6) |
| 21 | $E_j$ is nonempty and compact | L162, L537-539; pp. 5, 17 | Continuity, endpoint signs, closed subset of a compact interval | Continuous $p$ | Same (R6) |
| 22 | With one zero, $S_j$ is positive below and negative above it; also for an imposed continuous demand probability | L537; p. 17 | Endpoint signs and continuity | Single zero | Same |
| 23 | $\pi_j$ and $A_j$ are continuous even where $p=0$ | L539; p. 17 | $A_j\le a_j\to0$; $T_j\to\infty$ because $D(n)>0$ for $n>0$ if $\Pr(Z>0)>0$; $\pi_j\equiv0$ if $Z=0$ a.s. | $n>0$, which holds on $I_j$ | Same |
| 24 | $V_j$ is continuous and at most $\mu a_j$ | L540-543; p. 17 | Dominated convergence with bound $\beta$ | | Same. $(\beta a-(1-a)D)_+\le\beta a$ and $\mathbb E\beta=\mu$ |
| 25 | Continuous outcomes attain their extrema on $E_j$, not necessarily at the smallest or largest share | L543; p. 17 | Compactness | | Same |
| 26 | Every pair in $E_{\mathrm C}\times E_{\mathrm O}$ supports an equilibrium with Beijing's best response to it | L162, L545; pp. 5, 17 | Construction of continuations | One continuation is unreached and need not be observed | Same given refinement 3; the financing step is in A.3, L629 |

### Rederivations in detail

**R1. Adoption cutoff.** For $-h\le g\le h$, $\max(g+h,0)-\max(g,h)=(g+h)-h=g$. The difference is $g+[(1-q)g-qh]/(1+r)$. Multiplying by $1+r$ gives $(2+r-q)g-qh$, zero at $g=hq/(2+r-q)$. The difference is continuous and strictly increasing in $g$ on all three pieces (slopes $1$, $(2+r-q)/(1+r)\ge1$, $1$), so there is one crossing. It lies in $[0,h/(1+r)]$, inside the middle region. **Same expression.** The indifference equation at L513, $(1+r)g+(1-q)g-qh=0$, is the same condition.

**R2. Loss.** A US starter earns $g+h$ with access and $0$ after a cutoff. A Chinese starter with $g\le h$ earns $h$ either way. Hence $\int_0^n(B_j-x+h)\,dx=n(B_j+h)-n^2/2$. **Same expression.**

**R3. Effort.** The derivative of $ca^2/2+(1-a)p\mathcal L_j$ is $ca-p\mathcal L_j$ and the second derivative is $c>0$. The unconstrained optimum $p\mathcal L_j/c\ge0$ is capped at one. **Same expression.**

**R4. Threshold.** Ordinary service gives $(m_1+m_2)n$. Certification gives $m_1n+\beta a+am_2n+(1-a)(m_2n-D)=(m_1+m_2)n+\beta a-(1-a)D$. The increment is $\beta a-(1-a)D$, positive iff $\beta>T_j=(1-a_j)D/a_j$ for $a_j>0$. Then $\pi_j=\Pr(\varepsilon>T_j-\mu)=1-G(T_j-\mu)$. **Same expressions.**

**R5. Risk.** Given a demand, a cutoff needs failure (probability $1-a_j$) and $Z>m_2n$ (probability $p$), so $Q_j=p(1-a_j)$. Effort does not depend on $\beta$, and $Z$ is independent of $\varepsilon$, so averaging over elections gives $q_j=\pi_jQ_j$ and $A_j=\pi_ja_j$. **Same expressions.**

**R6. Residual.** Correct forecasts require $n=B_j-hf_r(q_j(n))$, so $S_j(n)=B_j-hf_r(q_j(n))-n$. At the left endpoint $S_j=h/(1+r)-hf_r(q_j)\ge0$; at the right endpoint $S_j=-hf_r(q_j)\le0$. Continuity gives a zero, and the zero set is closed in $I_j$. **Same expression and signs.**

**Consistency check with numbers printed elsewhere in the paper** (hand arithmetic, Table 1 economy, L876, L900, L904-911): $B_{\mathrm C}=0.27$, $h=0.17$, $c=0.23$, $r=0.10$, $\mu=0.64$, $e=0.05$, $n=0.20034259$.

| Object | From the S02 formulas | Printed |
|---|---|---|
| $\mathcal L_{\mathrm C}$ | 0.068082 | not printed |
| $a_{\mathrm C}$ | 0.236706 | 0.23670611 (L911) |
| $Q_{\mathrm C}=q_{\mathrm C}$ | 0.610374 | 0.61037361 (L911) |
| $T_{\mathrm C}$ | 0.581320, so $T_{\mathrm C}+e=0.631320$ | $\mu_{\mathrm C}^{\mathrm{all}}=0.631320$ (L892) |
| $\pi_{\mathrm C}$ | 1, since $\min\beta=0.59>T_{\mathrm C}$ | 1 (L59, L373) |
| $hf_r(q_{\mathrm C})$ | 0.069657, so $n=0.200343$ | 0.20034259 (L911); "about 0.07" (L51) |

In O under discretion at $n=0.21$: $a_{\mathrm O}=0.19836$ and $T_{\mathrm O}\approx0.7596>0.69=\max\beta$, so $\pi_{\mathrm O}=0$ and $n=B_{\mathrm O}$. This matches 21.00% and zero risk (L55-61).

**No formula in S02 or A.1 failed to reproduce.**

## 5. What the section explicitly does not claim

- That release improves or makes transferable experience with an American supplier (L94).
- That American technology changes with release (L90).
- That credit limits or supplier-specific financing costs matter; both are abstracted from (L98).
- That other Chinese hosting profits are unaffected in fact; other changes in them are omitted (L127).
- That US prices respond to release within the model; they are set before Beijing moves (L127).
- That release lowers the partner's exposure at different equilibrium shares; the reduction $nd$ holds at the same share (L141, L519).
- That any forecast is selected or more probable (L129, L545).
- That the equilibrium share is unique; $E_j$ is a set (L162).
- That extreme outcomes occur at extreme shares (L543).
- That a counterfactual share in an unreached continuation is observed (L545).
- That a demand actually occurs when $Q_j$ is computed; $Q_j$ is conditional on certification (L156).

## 6. Genuine textual ambiguities

**None found** that survive a check against the rest of the paper. Candidates examined and how they resolve:

| Candidate | Resolution |
|---|---|
| "chooses" in the partner's stage under ordinary service (Figure 2, step 5) | $a=0$ is optimal there (L147, L523) |
| Does the partner discount the renewal loss? | No. "Only buyers discount" (L98); government payoffs do not depend directly on $r$ (L503) |
| Tie rule for Beijing, "retains exclusivity or chooses the smallest payment" (L129) | Two different ties: release against retention, and among accepted offers (L200, L629) |
| Does Beijing bear the developer's loss $R$? | Yes. "Domestic transfers cancel" (L629) and L637 |
| Do firms react to the payment itself? | No, by the refinement (L129, L545) |
| Composition of buyers after an unexpected share (main text silent) | L521 |
| Can service be suspended under ordinary service? | No such branch exists: suspension is available "Only after failure" (L113, L125) |
| "margin at risk" $m_2n_2$ (L521) against $m_2n$ in the displays | $n_2=n$ on $I_j$ (L521) |

Two wording differences with no effect on a formula: the premium is "net of operating costs" at L92 and "net of all costs" at L503; C and O are called "policy" (L92), "regime" (L129, L156) and "access regime" (L503).

Two silences rather than ambiguities: the equilibrium concept has no standard name in the paper, and the observability of $a$ is not stated.

## 7. Notation inventory

### Symbols of S02 and A.1

| Symbol | Meaning | Defined at |
|---|---|---|
| $\tau$ | Beijing's offered payment | L90 |
| C, O; $j$ | Closed and open weights; policy index | L90, L92 |
| $x$ | Firm type, need $1-x$ of the ninth unit | L92 |
| $B_j$ | US advantage net of premium; share with secure service | L92 |
| $g$ | Current American advantage $B_j-x$ | L92 |
| $h$ | Return to repeating a supplier | L94 |
| $d$ | $B_{\mathrm C}-B_{\mathrm O}$ | L96 |
| $r$ | Buyers' discount rate between purchases | L98 |
| $n$, $n_j$ | Initial American share | Figure 2 (L109), L131-134 |
| $\beta,\mu,\varepsilon,G$ | Washington's value of alignment, its mean, the electoral shock, its distribution function | L123 ($\beta$ also glossed in Figure 2, L110) |
| $a$, $a_j$ | Additional alignment; partner's best reply | L123, L149 |
| $c$ | Effort cost parameter | L123 |
| $Z$ | Political cost of an exception | L125 |
| $v$ | Beijing's cost per unit of alignment | L127 |
| $m_1,m_2$ | US margins per customer at dates 1 and 2 | L127 |
| $R$, $\phi$ | Developer's forgone income; cost of raising the transfer | L127 |
| $q$, $q_j$ | Cutoff risk taken as given; induced unconditional risk | L131, L156 |
| $f_r$ | Risk adjustment in the cutoff | L133 |
| $\mathcal L_j$ | Partner's loss from a cutoff | L139 |
| $p$, $D$ | Suspension probability after failure; expected cost of failure to Washington | L145 |
| $T_j,\pi_j,Q_j$ | Demand threshold; demand probability; cutoff probability given certification | L153-156 |
| $A_j$ | Expected concession | L156 |
| $S_j,I_j,E_j(\mu)$ | Residual (named so in A.1, L533); feasible interval; equilibrium set | L160-162, L535-539 |
| $n_2$ | Mass that would use US service at date 2 with access | L521 |
| $V_j$ | Option value of demanding alignment | L204, L541 |
| $X_j^{\pm}$ | Extrema of a continuous outcome over $E_j$ | L240, L543 |

### Used before definition

- $Z$ appears in Figure 2 (L113) without a gloss; defined at L125, just below on the same PDF page.
- "certification" appears in Figure 2 (L111-112) before L123.
- $\beta$, $n$ and $a$ appear in Figure 2 with short glosses before L123 and L131.
- $\mu$ appears in Figure 1 and Table 1 (L56, L71) before L123, described there as the mean valuation of alignment.
- The Table 1 parameters $d$, $h$ and $r$ enter the introduction as numbers only (L49-51).

### Symbols or letters with more than one meaning in the paper

| Letter | Meanings |
|---|---|
| $D$ | Expected cost of failure $D(n)$ (L145); superscript D for discretion, $A^{\mathrm D},b^{\mathrm D},n_{\mathrm O}^{\mathrm D}$ (L276, L643) |
| $S$ | Residual $S_j$ (L160); superscript S for the closed schedule (L276, L643); $S_n,S_\mu$ partial derivatives (L776) |
| $P$ | Superscript P for the prior rule (L276); $P_B^{\mathrm{req}},P_{B,\lambda}^{\mathrm{act}}$ (L560); polynomials $P$ and $P_b$ (L882, L931) |
| $R$ | Developer's income (L127); $R_A$, reduction in influence (L196); $R(n_{\mathrm C})$ (L270) |
| $B$ | $B_j$; generic $B$ (L176, L556); $B_1,B_2$ two generic values (L571); revised $B_{\mathrm O}$ (L749); market B (L323) |
| $A$ | $A_j$ expected alignment (L156); market A (L322); figure panel (L380) |
| $d$ | $B_{\mathrm C}-B_{\mathrm O}$ (L96); differential sign |
| $c$ | Effort cost (L123); roman C for closed |
| $n$ with a number | $n_2$, date 2 mass (L521); $n_0$, bracket endpoint (L933); while $n_j$ is indexed by policy |
| $m$, $\mu$ with a number | $m_1,m_2$ by date; $\mu_1<\mu_2$ two means (L784); $\mu_2$ mean of country 2 (L745) |
| $H$ | Upper support of $\beta$ (L620); $H(s)$ (L753); denominator polynomial (L882); $\Delta H$ hosting profits (L270) |
| $L$ | $\mathcal L_j$ loss; $L(s)$ (L753); $\omega_L$ (L851) |
| $J$ | Number of countries (L297); $J_{\mathrm C}(n)$ (L385) |
| $K$, $k$ | Publication cost (L200); $k=2+r$ (L804) |
| $N$ | $N(B,\lambda)$ (L176); observations in Table 4 (L413) |
| $U$, $V$, $v$ | $U_j$ Washington's payoff (L204); $U[\cdot]$ uniform law (L665); $V_j$ option value; $v$ Beijing's cost |
| $t$ | $B_{\mathrm C}-n_{\mathrm C}$ (L593, L724, L804); date index (L749); transform variable (L935) |
| $s$ | $(\kappa_1,\kappa_2,B)$ (L751); sign $\pm1$ (L933) |
| $z$ | $m_2n$ (L549); target gain (L593, L603, L802) |
| $b$ | Beijing's gross benefits $b^\sigma$ (L646-653); constant in $P_b$ (L929-933) |
| $e$ | Support half-width of $\varepsilon$ (L346, L876); $E_j$ equilibrium set and $\mathbb E$ expectation |

Each reuse is redefined locally where it occurs.

### Synonym groups the synthesizer should merge

- cutoff = suspension = cutting service
- demand alignment = require certification = "press"
- alignment = additional alignment = concession = effort $a$; "influence" is expected additional alignment $A_j$ (L194)
- release = publication = open weights; retain = retain exclusivity = closed weights
- share = adoption = forecast (when anticipated) = base = root (appendix)

## 8. Questions for the synthesizer

1. The paper gives no standard name for its equilibrium concept. Should the contract describe it in the paper's own terms (L129, L521, L545) and add no label?
2. Release changes one primitive, $B_j$, and at a fixed share $p$ and $D$ are the same in both regimes. Do the other section reads treat every other difference between C and O (demands, effort, risk) as induced?
3. $q$ (taken as given by an atomistic firm), $Q_j$ (conditional on certification) and $q_j$ (unconditional) are distinct. Do the S03-S05 reads keep them apart, in particular where "risk" is used without a symbol?
4. Beijing's payoff is described in words in S02 and appears as a payment condition only at L200 and L629. Should the contract place the payment rule under S03/S04 and cross-reference L127?
5. Buyers discount; suppliers' profit $\Pi_j$ (L186) and government payoffs are undiscounted. Does any read describe $r$ as a general discount rate?
6. The off-path assignment of types (L521) appears only in A.1. Should it be recorded as part of the equilibrium definition?
7. The section map gives S02 as PDF pp. 3-6 for the main text. The rendered section ends on p. 5. Should the map be corrected?

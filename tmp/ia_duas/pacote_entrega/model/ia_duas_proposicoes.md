# Two dates, common experience and political leverage

Analytical contract for ia_diffusion. Only Beijing finances release. The main results compare unique adoption under each relevant policy, including any imposed rule being compared. Multiplicity is described separately. Shares refer to initial customers. A policy comparison takes release as given until the financing stage.

## A.1. Buyer choice, continuation and equilibrium

A unit mass of firms has permanent types $x$ uniform on $[0,1]$. The US and Chinese technologies cover nested sets of nine and eight units of work. A firm needs $9-x$ in each period and saves one per unit covered. The US price premium net of all costs is $1-B_j$ for access regime $j=F,O$. Thus the current advantage is $g=B_j-x$. Release only improves the Chinese offer, with $0<h<B_O<B_F<1$, $d=B_F-B_O$. In either regime repeating either supplier adds $h$ in period two. Switching is free and immediate. Evaluate both dates with equal weight. US margins per customer are $m_1,m_2>0$ independent of policy. The first service is delivered before any cutoff. Chinese service remains available.

Beijing first decides whether to offer payment for release and the developer accepts or refuses. Firms observe the access regime and simultaneously choose their first supplier before the election. Service is delivered and the first margins earned. The election publicly reveals $\beta$. Washington chooses whether to demand alignment, the partner responds and certification, if required, follows. Only failure brings the exception decision. Firms observe access before freely choosing their second supplier.

Normalize the Chinese payoff without experience to zero. If access continues, the second-period values for US and Chinese starters are respectively $\max(g+h,0)$ and $\max(g,h)$. Under a US cutoff they are $0$ and $h$. A firm takes the probability $q$ of a cutoff as given. The difference between starting with the US and China is
$$
g+(1-q)[\max(g+h,0)-\max(g,h)]-qh.
$$
For $g>h$ it equals $g+(1-2q)h>0$, for $g<-h$ it equals $g-h<0$, and in between it equals $(2-q)g-qh$. The marginal type satisfies $g=h f(q)$ where $f(q)=q/(2-q)$. Hence $n=B_j-h f(q)$ in $I_j=[B_j-h,B_j]$. Even a certain cutoff leaves the first service and sacrifices the experience a Chinese start would have earned.

On any such threshold allocation, US starters have $g\ge0$ and Chinese starters have $g\le h$. Up to null ties all repeat with access. Losing access therefore costs the partner
$$
\mathcal L_j(n)=\int_0^n (B_j-x+h)\,dx=n(B_j+h)-n^2/2 .
$$
The public history records the share. For unexpected shares, assign the lowest $n$ types to US starts. For any composition use the same continuation maxima to calculate the mass $N$ that would use US service with access and total continuation loss relative to cutoff. In the decisions below replace the at-risk margin by $m_2N$ and use the actual loss. No individual deviation changes the share. On $I_j$ under these beliefs $N=n$.

A mean-zero shock $\varepsilon$ with continuous CDF $G$ reveals $\beta=\mu+\varepsilon\ge0$. The independent domestic cost of an exception $Z\ge0$ is learned only after failure. Under ordinary service the partner minimizes $ca^2/2$ at zero, $c>0$. Under certification the partner chooses $a\in[0,1]$, additional alignment, and fails with probability $1-a$. Washington values alignment at $\beta a$ and receives both US margins on service actually delivered. After failure an exception costs $Z$, suspension sacrifices $m_2 n$. Washington grants the exception at equality. Define
$$
p(n)=\Pr(Z>m_2n),\quad D(n)=\mathbb E\min(Z,m_2n),\quad
a_j(n)=\min\{1,p(n)\mathcal L_j(n)/c\}.
$$
The last expression uniquely minimizes $ca^2/2+(1-a)p\mathcal L_j$. Comparing certification with ordinary service gives the increment $\beta a_j-(1-a_j)D$. Demand alignment only for a positive increment. Hence
$$
T_j=D(1-a_j)/a_j,\quad \pi_j=1-G(T_j-\mu),\quad
Q_j=p(1-a_j),\quad q_j=\pi_jQ_j,\quad A_j=\pi_j a_j.
$$
Use $T_j=\infty$ at $a_j=0$. At $a_j=1$ a demand involves no suspension. $A_j$ is expected additional alignment. Assume $p$ continuous on the feasible intervals. Since $D$ is Lipschitz and $q_j\le p$, the residual
$$
S_j(n)=B_j-h f(q_j(n))-n
$$
is continuous even where $p=0$. It is nonnegative on the left endpoint and nonpositive on the right. Its zeros are necessary by buyer optimality and sufficient by the continuation strategies just constructed. With one zero its sign is strictly positive below and strictly negative above that zero. This argument also applies to an imposed continuous demand probability. Unless an argument is shown, evaluate each variable at its own policy's root.

## A.2. Proposition 1. Why political discretion is necessary

For any common continuous rule $\pi(n)$, in particular the constant probability induced by retaining the closed equilibrium's decision for each election draw, $n_O<n_F$ under uniqueness. At a common feasible share $\mathcal L_F(n)-\mathcal L_O(n)=nd>0$, so $a_O(n)\le a_F(n)$ and $Q_O(n)\ge Q_F(n)$. Under the common rule $S_O(n)\le S_F(n)-d$. If $n_F>B_O$ the conclusion follows directly. Otherwise $n_F\in I_O$ since $B_F-h>B_O-h$, and $S_O(n_F)<0$. The sign property proves the claim. This comparison allows the partner and the exception decision to adjust. Holding risk itself fixed gives a change of exactly $-d$.

Under discretion, $n_O>n_F$ if and only if
$$
n_F<B_O,\qquad q_O(n_F)<\frac{2(B_O-n_F)}{h+B_O-n_F}.
$$
Indeed these are precisely the conditions for $S_O(n_F)>0$ on the common interval. The right side is strictly below $q_F$ by inversion at $B_F$. Since $Q_O(n_F)\ge Q_F(n_F)$, expansion requires $\pi_O(n_F)<\pi_F(n_F)$. This comparison holds the installed base fixed. At the two actual roots,
$$
\Delta n=h[f(q_F)-f(q_O)]-d,\qquad
\Pi_j=n_j[m_1+m_2(1-q_j)].
$$
Expansion therefore implies lower risk and higher supplier profit. Less adoption can coexist with higher profit.

**Extent of expansion.** To gain at least $z>0$, replace $n_F$ in the displayed test by $y=n_F+z$ and both strict inequalities by weak ones, because $S_O(y)\ge0$ is equivalent to $y\le n_O$ on $I_O$. Strict expansion requires $q_F>2d/(h+d)$. For $q_F\le\bar q\in(0,1]$ set $k=(2-\bar q)/\bar q$. A gain of at least $z$ requires $t=B_F-n_F=h f(q_F)\ge d+z$, whence $h\ge k(d+z)$, $d+z<1/k$ and, since $h<B_O=n_F+t-d$,
$$
n_F>h-t+d\ge(k-1)z+kd .
$$

**Electoral mass.** If the electoral density is bounded by $\rho>0$, expansion requires
$$
D(n_F)q_F>\frac{A_F(2-q_F)(3-q_F)}{2\rho}.
$$
Write $n=n_F$, $q=q_F$, $K=h+t+n/2$. Expansion gives $t>d$, $q>0$, $0<a_F<1$, $a_O(n)=a_F(K-d)/K$. Then $T_O(n)-T_F(n)=Dd/[a_F(K-d)]$. The common-share test yields
$$
\frac{2hd}{(h+t)(h+t-d)}<q-q_O(n)
\le p(1-a_F)\rho[T_O(n)-T_F(n)].
$$
Cancel $d$ and substitute $h+t=2h/(2-q)$. This gives
$$
pT_F>\frac{2h(K-d)}{\rho(h+t)(h+t-d)}
\ge\frac{2-q}{\rho}\left(1+\frac{n(2-q)}{4h}\right)
>\frac{(2-q)(3-q)}{2\rho}.
$$
The last inequality uses $B_F>h$, hence $n/h>2(1-q)/(2-q)$. Multiply by $A_F$ and use $A_F pT_F=Dq$. The distribution enters through the electoral mass available to change the decision. This is a necessary bound.

## A.3. Proposition 2. All shares and the deterrence interval

For any two means yielding unique adoption in a given regime, the share is weakly lower at the higher mean. At each forecast $\pi$ weakly increases with $\mu$, so $S$ weakly falls. Apply the sign property at the old root. The change is strict if the old root has $Q>0$ and the probability there strictly increases. At a unique interior root where $S$ is continuously differentiable nearby and $S_n\ne0$, the crossing implies $S_n<0$ and the local branch satisfies $dn/d\mu=-S_\mu/S_n$. There is no corresponding ordering argument for a difference of two shares.

For the following inversion assume $0<a_j<1$ and $p>0$ on $I_j$, $G$ continuous and strictly increasing on its support $[-e,e]$, $\mu\ge e>0$, and a unique share $r_j$ under certain certification in each regime. Suppress $j$. Then $B-h<r<B$. Below $r$ the forced residual is positive, hence so is the discretionary residual. On $[r,B]$ define
$$
w(n)=\frac{2(B-n)}{(h+B-n)Q(n)},\quad M(n)=T(n)-G^{-1}(1-w(n)).
$$
The forced residual is negative above $r$, so $0<w<1$ in the interior. With the support endpoints for the extreme quantiles, $M$ is continuous. Write $L=M(r)=T(r)+e$ and $K=M(B)=T(B)-e$. The entire solution set consists of $r$ if $\mu\ge L$, $B$ if $\mu\le K$, and every interior $n$ with $M(n)=\mu$. This follows by solving $\pi=w$, including the two probability plateaus. Indifference at a support endpoint has zero probability.

Consequently the number of shares is the sum of the two endpoint indicators and the number of distinct interior intersections. If $M$ strictly increases there are two roots at $L,K$, three between and one elsewhere. If it strictly decreases there is one root everywhere, interior for $K<\mu<L$. Without either restriction, maximum and minimum must include interior extrema. Unique complete deterrence (certain in F, absent in O) holds throughout
$$
\max M_F<\mu<\min M_O.
$$
Outside its weak closure inequalities it is impossible. Indeed $r_F$ alone requires $\mu\ge L_F$, $\mu>K_F$ and no interior intersection, so by continuity $M_F(n)<\mu$ for all $n>r_F$ in its domain. Symmetrically $B_O$ alone requires $\mu\le K_O$ and $M_O(n)>\mu$ for all $n<B_O$. At equality with the maximum only $r_F$ may attain it, and at equality with the minimum only $B_O$ may attain it. These rules allow a singleton. Always intersect with $\mu\ge e$.

## A.4. Proposition 3. Influence and the choice to release

At the two unique shares let $R_A=A_F-A_O$ measure influence lost. Then
$$
R_A=a_F(\pi_F-\pi_O)+\pi_O(a_F-a_O),\qquad
\pi_F-\pi_O=G(T_O-\mu)-G(T_F-\mu).
$$
For any $\delta\in[0,1]$, $R_A\ge\delta$ iff $A_F\ge\delta$ and, when $a_O>0$, $\pi_O\le(A_F-\delta)/a_O$. This includes a sign test at zero. It follows by subtraction. For a test in primitives even with partial demands, take brackets $[x,y]\subset I_j$ with $S_j(x)\ge0\ge S_j(y)$, allowing the full interval. The root lies inside. Because $\mathcal L_j$ increases and $p$ decreases weakly, lower and upper bounds on $a_j$ are $\min(1,p(y)\mathcal L_j(x)/c)$ and $\min(1,p(x)\mathcal L_j(y)/c)$. For $p>0$ throughout the brackets multiply these by $1-G(\max T_j-\mu)$ and $1-G(\min T_j-\mu)$ respectively, extrema on the bracket. Subtract the opposite bounds across regimes. Bisection retaining the signs converges to the roots and these bounds resolve every strict comparison by continuity.

The developer forgoes foreign exclusivity receipts $R>0$ and accepts offers $\tau\ge R$. All accepted offers have the same adoption continuation, as do refusal and no offer. The domestic transfer cancels, and raising it costs $\phi\tau$, $\phi\ge0$. No other Chinese hosting rents enter. Choosing the smallest accepted transfer in a tie gives $\tau=R$ if Beijing releases. Valuing each unit of avoided alignment at $v\ge0$, Beijing releases iff $vR_A>C=(1+\phi)R$. It retains on a tie. For a target $\delta>0$ the realized loss relative to retention reaches the target iff $R_A\ge\delta$ and $vR_A>C$. At multiple shares these decisions apply separately to each pair of continuations.

Under complete deterrence $R_A=\alpha_F=a_F(r_F)$. The exposure test is $p(r_F)\mathcal L_F(r_F)\ge c\delta$ for $\delta\in(0,1]$. Under the inversion hypotheses define
$$
J_F(n)=a_F(n)w_F(n),\qquad r_F\le n\le B_F .
$$
Every admissible closed equilibrium satisfies $A_F=J_F(n_F)$, hence $R_A\le\max J_F$. If $J_F(n)\le J_F(r_F)$ throughout and a unique complete deterrence case exists, the largest reduction among unique pairs as $\mu$ varies is $\alpha_F$. Thus somewhere in those pairs the realized reduction reaches $\delta>0$ iff $\alpha_F\ge\delta$ and $v\alpha_F>C$. One sufficient condition is nonincreasing $p\mathcal L_F$ on this interval, since $w_F\le1$. This maximum claim does not require increasing $M$.

As a special case, if both $M$ increase strictly and $e<L_F<K_F<L_O<K_O$, the unique pairs outside the two closed bands are $(B_F,B_O),(r_F,B_O),(r_F,r_O)$ in order. The respective reductions are $0,\alpha_F,\alpha_F-\alpha_O$ with $\alpha_j=a_j(r_j)>0$, so the middle reduction is strictly largest even without the bound on $J_F$. The corresponding share changes are $-d,B_O-r_F,r_O-r_F$. The last is strictly negative by Proposition 1. These are conditional statements, not assumptions about the illustrations.

**Washington.** The optimized increment over ordinary service is $V_j=\mathbb E[(\beta a_j-(1-a_j)D(n_j))_+]$. Ordinary service gives both margins, so $U_j=(m_1+m_2)n_j+V_j$. Using realized supplier profits instead of the full-service benchmark here would count the lost second margins twice. Washington prefers release iff $(m_1+m_2)\Delta n>V_F-V_O$. Under complete deterrence $V_O=0$, $V_F=\alpha_F[\mu-T_F(r_F)]$. For $\alpha_F>0$ Washington therefore prefers release below $\mu^*=T_F(r_F)+(m_1+m_2)(B_O-r_F)/\alpha_F$ and opposes it above within that region. Only $m_2$ enters enforcement. Holding other primitives fixed, $m_1$ raises this threshold when release expands adoption.

## A.5. Corollary. A single release across markets

Identical unit masses, only $\mu_i$ varying, share a common election shock. Partner decisions are local. With additive payoffs, independent certification and exception shocks and no common constraint, maximizing after each election draw separates across countries. Write $P$ for preserving each closed equilibrium demand decision draw by draw after release and $D$ for discretion. The rule is announced before Beijing acts and leaves retention unchanged. In each country the prior demand probability is constant in open adoption. Assume unique continuation shares in all comparisons. Write $A_i^P,A_i^D$ for the open outcomes. By summing A.4, discretion induces a release otherwise withheld iff
$$
v\sum_i(A_{Fi}-A_i^P)\le C<v\sum_i(A_{Fi}-A_i^D).
$$
Washington welcomes release under discretion iff $(m_1+m_2)\sum_i\Delta n_i^D>\sum_i(V_{Fi}-V_{Oi})$. The cost is paid once. Conditional on release, every $\Delta n_i^P<0$ by Proposition 1. For buyer weights $\omega_i=1/N$, write $P_+$ for the markets with $\Delta n_i^D>0$. A strict worldwide reversal occurs iff
$$
\sum_{i\in P_+}\omega_i\Delta n_i^D>
\sum_{i\notin P_+}\omega_i|\Delta n_i^D|.
$$
Thus at least one country must reverse sign. Under the three-range specialization with buyer fractions $w_L,w_M,w_H$, this is $w_M(B_O-r_F)>w_Ld+w_H(r_F-r_O)$. With only low and intermediate markets and $B_O>r_F$, it reduces to $w_L<(B_O-r_F)/(B_F-r_F)$. These identities follow by averaging the three share changes. When Beijing declines to pay under a rule the actual change under that rule is zero.

## A.6. Individual offers

At a common risk $q$, give the treatment group the improved Chinese option for both dates and the control group access to the improvement only after the second decision. The first US purchase threshold shifts by exactly $-d$. This uses random assignment, perfect delivery, unchanged $h$, the same uniform type law, interior cutoffs and no individual effect on aggregate risk. The aggregate effect of universal release compared with retention is positive iff $h[f(q_F)-f(q_O)]>d$. An intervention changing experience, prices of US service, or individual beliefs differently would not isolate that private channel. An individual offer experiment at one coverage cannot by itself identify the political effect of coverage.

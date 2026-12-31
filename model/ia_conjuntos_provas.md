### A.1. Buyer choice, continuation and equilibrium

A unit mass of firms has permanent types $x$ uniform on $[0,1]$. Each period firm $x$ needs all eight units of work that both technologies cover and a fraction $1-x$ of a ninth that only US technology covers. Each unit covered saves one. The US price premium net of all costs is $1-B_j$ for access regime $j=F,O$. Thus the current advantage is $g=B_j-x$. Release only improves the Chinese offer, with $0<h<B_O<B_F<1$, $d=B_F-B_O$. In either regime repeating either supplier adds $h$ in period two. Switching is free and immediate. Buyers discount the second net payoff by $1/(1+\iota)$, $0\le\iota<\infty$. Government payoffs do not depend directly on this rate. US margins per customer are $m_1,m_2>0$ independent of policy. The first service is delivered before any cutoff. Chinese service remains available.

Beijing first decides whether to offer payment for release and the developer accepts or refuses. Firms observe the access regime and simultaneously choose their first supplier before the election. Service is delivered and the first margins earned. The election publicly reveals $\beta$. Washington chooses whether to demand alignment, the partner responds and certification, if required, follows. Only failure brings the exception decision. Firms observe access before freely choosing their second supplier.

Normalize the Chinese payoff without experience to zero. If access continues, the second-period values for US and Chinese starters are respectively $\max(g+h,0)$ and $\max(g,h)$. Under a US cutoff they are $0$ and $h$. A firm takes the probability $q$ of a cutoff as given. The difference between starting with the US and China is
$$
g+\frac{(1-q)[\max(g+h,0)-\max(g,h)]-qh}{1+\iota}.
$$
For $g>h$ this is at least $g-h/(1+\iota)>0$. For $g<-h$ it equals $g-h/(1+\iota)<0$. In between, multiplying by $1+\iota$ gives $(2+\iota-q)g-qh$. The marginal type satisfies $g=h f(q)$ where $f(q)=q/(2+\iota-q)$. Hence $n=B_j-h f(q)$ in $I_j=[B_j-h/(1+\iota),B_j]$. Even a certain cutoff leaves the first service and sacrifices the experience a Chinese start would have earned.

In particular, the marginal buyer compares the current gain $g$, the additional gain $g$ if service continues and the loss of experience $h$ otherwise. Its indifference equation is $(1+\iota)g+(1-q)g-qh=0$. If instead $h=0$, both continuation maxima are $\max(g,0)$ with access and zero without it. With fully transferable experience either start adds $h$ to both of these continuation values. In either benchmark the continuation difference vanishes, so the initial choice depends only on the sign of $g$ and the American share is $B_j$.

On any such threshold allocation, US starters have $g\ge0$ and Chinese starters have $g\le h$. Up to null ties all repeat with access. Losing access therefore costs the partner
$$
\mathcal L_j(n)=\int_0^n (B_j-x+h)\,dx=n(B_j+h)-n^2/2 .
$$
Since $\mathcal L_j'(n)=B_j+h-n\ge h$ on $I_j$, exposure rises with the number of American customers. For a given share in the overlap, $\mathcal L_F(n)-\mathcal L_O(n)=nd$. The two signs put no general ordering on losses evaluated at different equilibrium shares.

The public history records the share. For unexpected shares, assign the lowest $n$ types to US starts. For any composition use the same continuation maxima to calculate the mass $n_2$ that would use US service with access and the total loss from a cutoff. In the decisions below use $m_2n_2$ as the margin at risk and the corresponding loss. No individual deviation changes the share. On $I_j$ under these beliefs $n_2=n$.

A mean-zero shock $\varepsilon$ with continuous CDF $G$ reveals $\beta=\mu+\varepsilon\ge0$. The independent domestic cost of an exception $Z\ge0$ is learned only after failure. Under ordinary service the partner minimizes $ca^2/2$ at zero, $c>0$. Under certification the partner chooses $a\in[0,1]$, additional alignment, and fails with probability $1-a$. Washington values alignment at $\beta a$ and receives both US margins on service actually delivered. After failure an exception costs $Z$, suspension sacrifices $m_2 n$. Washington grants the exception at equality. Define
$$
p(n)=\Pr(Z>m_2n),\quad D(n)=\mathbb E\min(Z,m_2n),\quad
a_j(n)=\min\{1,p(n)\mathcal L_j(n)/c\}.
$$
The partner loses $\mathcal L_j$ with probability $(1-a)p$ under certification. Its objective $ca^2/2+(1-a)p\mathcal L_j$ has derivative $ca-p\mathcal L_j$ and second derivative $c>0$. Projecting the unconstrained optimum onto $[0,1]$ gives the unique minimizer $a_j$ above. Washington keeps the first margin either way. Relative to uninterrupted service, failure costs the smaller of the second margin and the political cost of an exception, while the effort is valuable even if certification fails. Comparing certification with ordinary service gives the increment $\beta a_j-(1-a_j)D$. Demand alignment only for a positive increment. Hence
$$
T_j=D(1-a_j)/a_j,\quad \pi_j=1-G(T_j-\mu),\quad
Q_j=p(1-a_j),\quad q_j=\pi_jQ_j,\quad A_j=\pi_j a_j.
$$
Use $T_j=\infty$ at $a_j=0$. At $a_j=1$ a demand involves no suspension. $A_j$ is expected additional alignment. Assume $p$ continuous on the feasible intervals. Since $D$ is Lipschitz and $q_j\le p$, the residual
$$
S_j(n)=B_j-h f(q_j(n))-n
$$
is continuous even where $p=0$. It is nonnegative on the left endpoint and nonpositive on the right. Its zeros are necessary by buyer optimality and sufficient by the continuation strategies just constructed. With one zero its sign is strictly positive below and strictly negative above that zero. This argument also applies to an imposed continuous demand probability. Unless an argument is shown, evaluate each variable at its own policy's root.

**Attainability.** At fixed $\mu$ write $E_j=\{n\in I_j:S_j(n)=0\}$. This nonempty closed subset of a compact interval is compact. The functions $\mathcal L_j,a_j,q_j$ are continuous. So are $A_j$ and $\pi_j$. In fact, where $p=0$, $A_j\le a_j$ tends to zero, and if $\Pr(Z>0)>0$ then $D(n)>0$ for $n>0$, so $T_j$ tends to infinity as $a_j$ tends to zero. If $Z=0$ almost surely then $\pi_j=0$ everywhere. Moreover,
$$
V_j(n)=\mathbb E[(\beta a_j(n)-(1-a_j(n))D(n))_+]
$$
is continuous by dominated convergence with integrable bound $\beta$ and is at most $\mu a_j(n)$. Profits and government values are continuous as well. For each continuous outcome $X_j$ denote its attained extrema on $E_j$ by $X_j^-,X_j^+$. These need not occur at the smallest or largest share.

Choose any pair in $E_F\times E_O$. Use the specified closed continuation after no offer and after any rejected offer, and the specified open continuation after every accepted offer. Complete play by A.1 and the optimal financing decision below. No forecast depends on the payment within an access regime. Every such pair therefore supports the associated optimal choice. A counterfactual share in an unreached continuation need not be observed. We attach no probabilities to pairs.

### A.2. Proposition 1 and its limits

**The restriction on exceptions.** If $Z$ has continuous density $f_Z$ and distribution function $F_Z$, set $z=m_2n>0$. Differentiating gives
$$
\frac{d}{dn}\frac{1-p(n)}{n}
=\frac{z f_Z(z)-F_Z(z)}{n^2}.
$$
On each feasible interval the derivative is nonpositive exactly when $f_Z(z)\le F_Z(z)/z$. The right side averages the density over $[0,z]$. Strict increase over that whole range implies a strict violation, whereas a positive slope near $z$ alone does not establish one. The proof below uses the ratio directly and does not require a density.

**Constant frequency.** Let $p$ be continuous and nonincreasing. Assume in addition that $(1-p(n))/n$ is nonincreasing on each feasible interval under comparison. A unit second margin and $Z$ uniform on $[0,1]$ give $p(n)=1-n$ and a constant ratio. For a fixed demand probability $\lambda\in[0,1]$ independent of the forecast, buyer types and $Z$, put
$$
a_B(n)=\min\{1,p(n)n(B+h-n/2)/c\},\qquad q=\lambda p(n)[1-a_B(n)].
$$
A.1 gives existence. Inverting demand gives $q=(2+\iota)(B-n)/(B+h-n)$. Divide the required and actual probabilities of uninterrupted service by $n$. The fixed point is equivalent to $P_B^{\rm req}(n)=P_{B,\lambda}^{\rm act}(n)$, where
$$
\begin{aligned}
P_B^{\rm req}(n)&=\frac{(1+\iota)[1-(B-h/(1+\iota))/n]}{B+h-n},\\
P_{B,\lambda}^{\rm act}(n)&=\frac{1-\lambda p(n)[1-a_B(n)]}{n}\\
&=\min\left\{\frac1n,\frac{1-\lambda}{n}
+\lambda\frac{1-p(n)}{n}+\frac{\lambda p(n)^2(B+h-n/2)}{c}\right\}.
\end{aligned}
$$
All denominators are positive on $I_B=[B-h/(1+\iota),B]$. The minimum implements the alignment cap, including $a_B=1$ on any number of subintervals. The numerator of $P_B^{\rm req}$ is nonnegative and strictly increasing and its denominator strictly decreases. Both entries of the minimum are nonincreasing by the ratio assumption and the monotonicity of $p$ and $B+h-n/2$. Thus $P_B^{\rm req}-P_{B,\lambda}^{\rm act}$ strictly increases. There is exactly one zero $N(B,\lambda)$, even for $\lambda=0,1$ or an endpoint solution.

At fixed $\lambda$ let $B_2>B_1$. If $N(B_1,\lambda)<B_2-h/(1+\iota)$, the second share is strictly larger. Otherwise the first root is in both intervals since it is at most $B_1<B_2$. There $P_B^{\rm req}$ falls strictly with $B$ and $P_{B,\lambda}^{\rm act}$ rises weakly. Hence the new difference is strictly negative and its zero strictly higher. At fixed $B,n$, $P_{B,\lambda}^{\rm act}$ is weakly decreasing in $\lambda$, even at saturation. The zero therefore moves weakly left.

Take any two discretionary equilibria. Atomistic buyers treat the base as given. Replacing the decision by its frequency at the root preserves the adoption equation at that point. Hence if $\pi_O(n_O)\ge\pi_F(n_F)$,
$$
n_O=N(B_O,\pi_O)\le N(B_O,\pi_F)<N(B_F,\pi_F)=n_F .
$$
This proves necessity without ordering the discretionary roots within either regime. Insufficiency follows at $\mu=0.631$ in Table 1.

**A common rule depending on the share.** Drop the ratio assumption. For a common continuous rule $\pi(n)$ let $S_j^\pi=B_j-hf(\pi Q_j)-n$ and $E_j^\pi$ be its zero set on $I_j$. On the overlap $\mathcal L_F-\mathcal L_O=nd>0$ implies $Q_O\ge Q_F$ and $S_O^\pi\le S_F^\pi-d$.

Any closed extremum above $B_O$ exceeds every open root. Otherwise it lies in the overlap. At $\min E_F^\pi$ the open residual is then strictly negative, so the left endpoint sign gives a smaller open root. At and above $\max E_F^\pi$ in the overlap the closed residual is nonpositive, so the open residual is strictly negative throughout. Thus $\min E_O^\pi<\min E_F^\pi$ and $\max E_O^\pi<\max E_F^\pi$. This orders corresponding extrema without ordering every pair.

**A funded gain through exceptions.** At $\iota=0.10$, outside the ratio restriction, set $m_1=m_2=c=v=1$, $R=0.02$, $\phi=0$, $(B_F,B_O,h)=(0.32,0.30,0.20)$ and $\beta$ uniform on $[25,26]$. With probability $0.7$ draw $Z$ uniformly on $[0.20,0.22]$ and otherwise set $Z=1$. Across that band $p$ falls continuously from one to $0.3$ and $(1-p)/n$ rises. On both feasible intervals $\mathcal L_j\ge0.045$, $a_j\ge0.0135$ and $D\le0.32$. Thus $T_j<25$ and every administration demands alignment.

In F, $q_F(0.20)=0.916$ makes the residual negative there. In O, $q_O(0.22)\le0.30$ makes it positive there. The endpoint signs give a closed root below $0.20$ and an open root above $0.22$. Then $A_F\ge\mathcal L_F(0.32-0.20/1.10)>0.0623$ since $p(n_F)=1$, and $A_O\le0.3\mathcal L_O(0.30)=0.0315$. Beijing pays since $R_A>C/v=0.02$. More frequent exceptions sustain expansion in this pair. The common rule $\pi\equiv1$ precludes a guarantee.

**Size of the gain.** For every pair, with $f(q)=q/(2+\iota-q)$,
$$
\Delta n=h[f(q_F)-f(q_O)]-d,\qquad \Pi_j=n_j[m_1+m_2(1-q_j)].
$$
Subtract the shares in A.1 and count $n_j$ sales today and $(1-q_j)n_j$ in expectation tomorrow. Since $f'(q)=(2+\iota)/(2+\iota-q)^2>0$, $n_O>n_F$ requires $q_O<q_F$. Hence $(1-q_O)n_O>(1-q_F)n_F$. Even with fewer initial sales the second margin can cover the loss (Table 1, $\mu=0.631$). A gain in share requires $h f(q_F)>d$ even at $q_O=0$. Multiplying by $2+\iota-q_F>0$ gives $(h+d)q_F>(2+\iota)d$, impossible if $h\le(1+\iota)d$. At fixed $q_F>q_O$ the difference $f(q_F)-f(q_O)$ falls with $\iota$ since $q/(2+\iota-q)^2$ increases in $q$. Equilibrium risks can change as well.

Expansion implies lower risk and higher profit, and requires $q_F>(2+\iota)d/(h+d)$. If $q_F\le\bar q\in(0,1]$ and $\Delta n\ge z>0$, put $k=(2+\iota-\bar q)/\bar q$. Then $t=B_F-n_F=h f(q_F)\ge d+z$, so $h\ge kt\ge k(d+z)$ and $d+z<1/k$. Since $h<B_O=n_F+t-d$, we obtain $n_F>h-t+d\ge(k-1)z+kd$.

**Sensitivity to American margins.** At fixed $n,B_j$, a fall in $m_2$ expands the event $Z>m_2n$ weakly and lowers $\min\{Z,m_2n\}$ weakly for each $Z$. Hence $p$ weakly increases, $D$ weakly decreases and $a_j$ weakly increases. Where $a_j>0$, both nonnegative factors in $T_j=D(1/a_j-1)$ weakly decrease. Starting from $a_j=0$, the old threshold is infinite. A price cut that also changes $B_j$ or equilibrium adoption need not have just this effect.

With policy-specific margins, uninterrupted business is worth $(m_{1j}+m_{2j})n_j$ to Washington, while suppliers earn $[m_{1j}+m_{2j}(1-q_j)]n_j$. To see why a gain in customers need not raise either amount, fix an expanding pair from A.4. Hold buyers' terms and $m_2$ fixed and vary the first margin through unit costs. Neither the adoption equation nor the demand decision depends on $m_1$. Since $n_F>0$, taking $m_{1F}$ sufficiently large relative to fixed $m_{1O}$ makes both amounts larger under retention. This is a comparison of given margins, without an optimal pricing assumption.

### A.3. Proposition 2 and the tests in Table 2

**Commercial effects.** By A.1, for continuous outcomes the extrema of $X_O-X_F$ are $X_O^--X_F^+$ and $X_O^+-X_F^-$. They are attainable but intermediate differences may be absent. Imposing publication in every pair, strict expansion is guaranteed iff $n_O^->n_F^+$ and possible iff $n_O^+>n_F^-$. A positive effect depends on expectations exactly when it is possible and not guaranteed, including ties in the other pairs.

Guaranteed strict expansion is equivalent to $n_F^+<B_O$ and $S_O>0$ everywhere on $[B_O-h/(1+\iota),n_F^+]$. Indeed $n_F^+\ge B_F-h/(1+\iota)>B_O-h/(1+\iota)$, and before the first open root the continuous residual is strictly positive by its left endpoint sign. Conversely positivity on that entire interval rules out every root there, including a tangency. For a weak target $z>0$, require $n_F^++z\le B_O$ and strict positivity on $[B_O-h/(1+\iota),n_F^++z)$. A root at $n_F^++z$ is allowed.

**A change in incentives at the original share.** Under guaranteed expansion, every $n\in E_F$ lies in the interval just tested. Hence
$$
0<S_O(n)-S_F(n)=h[f(q_F(n))-f(q_O(n))]-d.
$$
Since $f$ increases strictly, $q_F(n)>q_O(n)$. But $\mathcal L_F(n)-\mathcal L_O(n)=nd>0$, so $Q_O(n)\ge Q_F(n)$. Thus $\pi_O(n)<\pi_F(n)$. In fact $q_F(n)>0$ implies $p(n)>0$ and $a_F(n)<1$, so $0<a_O(n)<a_F(n)$. The electoral interval $T_F(n)<\beta\le T_O(n)$ has strictly positive probability at every closed root. This proves necessity in Proposition 2.

**Either base in a single pair.** Suppose $n_F<n_O$. Both shares lie in the overlap since $B_O-h/(1+\iota)<B_F-h/(1+\iota)\le n_F<n_O\le B_O<B_F$. By the endpoint signs in A.1,
$$
\begin{aligned}
n_F<\min E_O &\implies S_O(n_F)>0=S_F(n_F),\\
n_O>\max E_F &\implies S_O(n_O)=0>S_F(n_O).
\end{aligned}
$$
The preceding argument gives $\pi_O<\pi_F$ at the corresponding base in each case. If decisions stay unchanged at both bases, $\min E_O\le n_F<n_O\le\max E_F$, requiring multiplicity under both policies. Neither implication uses Proposition 1.

**Why the converse fails.** Take $m_2=1$, $Z=2$ almost surely and $c>\mathcal L_F(B_F)$. Then $p=1$, $D=n$, $0<a_F<1$ and Proposition 1 gives a unique forced share $r_F<B_F$. Choose $\max\{h,r_F\}<B_O<B_F$. For $\beta$ uniform on $[0,H]$ as $H$ grows, $\pi_F$ converges uniformly to one since $T_F$ is bounded. All closed roots approach $r_F$ by compactness and uniqueness of the limiting root. Hence for large finite $H$ they all lie below $B_O$.

On the overlap $0<T_F<T_O<H$ for large $H$, so the frequency falls strictly everywhere there. Yet both frequencies approach one uniformly. Since $Q_O\ge Q_F$, the limiting difference $S_O-S_F$ is at most $-d$ throughout the overlap. For large finite $H$ the open residual is therefore negative at every closed root, ruling out guaranteed expansion. A.5 proves the remaining claim of Proposition 2 for an expanding pair.

**Political effects.** In each pair,
$$
R_A=A_F-A_O=a_F(\pi_F-\pi_O)+\pi_O(a_F-a_O),\qquad
\pi_F-\pi_O=G(T_O-\mu)-G(T_F-\mu).
$$
For $\delta\in[0,1]$, $R_A\ge\delta$ iff $A_F\ge\delta$ and, if $a_O>0$, $\pi_O\le(A_F-\delta)/a_O$. The developer forgoes foreign exclusivity income $R>0$ and accepts $\tau\ge R$. Domestic transfers cancel and raising funds costs $\phi\tau$. With the tie rules the cheapest accepted payment $\tau=R$ is optimal among successful offers. Beijing releases iff $vR_A>C=(1+\phi)R$ and otherwise retains.

Write $R_A^-=A_F^--A_O^+$ and $R_A^+=A_F^+-A_O^-$. These are exactly the extrema of $R_A$. Therefore Beijing always publishes iff $vR_A^->C$, never publishes iff $vR_A^+\le C$ and its choice depends on expectations iff $vR_A^-\le C<vR_A^+$. This includes $v=0$. Actual loss relative to retention equals $R_A$ on funded pairs and zero elsewhere. For $\delta>0$, a realized loss of at least $\delta$ is guaranteed iff $R_A^-\ge\delta$ and $vR_A^->C$. Possibility uses the same two tests with $R_A^+$.

Ordinary service yields both margins and the option value $V_j$ in A.1 already deducts expected costs of failure. Thus $U_j=(m_1+m_2)n_j+V_j$. Washington strictly prefers release in all pairs iff $U_O^->U_F^+$ and in some pair iff $U_O^+>U_F^-$. These tests compare policies regardless of funding. Observing payment restricts attention to pairs with $vR_A>C$. This set need not be compact. To infer expansion, check directly that this set is nonempty and $n_O>n_F$ for every member. Actual expansion relative to retention is possible iff both inequalities hold in the same pair and guaranteed iff both hold in every pair.

**Sensitivity to Chinese profits.** Fix a closed equilibrium and a rule for demands. Suppose the developer forgoes $R(n_F)>0$ on publication and the change in other Chinese providers' profits is $\Delta H$ for the chosen pair. The smallest accepted offer is now $\tau=R(n_F)$. The transfer cancels in national income, leaving the developer's loss and the cost of raising funds. Relative to retention Beijing gains
$$
v(A_F-A_O)+\Delta H-R(n_F)-\phi R(n_F).
$$
Strict positivity is necessary and sufficient for payment. A negative $\Delta H$ can reverse the sign of a positive baseline gain. Local use need not involve a purchase from a Chinese host, so market shares alone do not determine $\Delta H$. For inference after payment, retain exactly the pairs with positive gain under the rule in question and apply the same nonempty-set test as above. For one worldwide release sum the national alignment and hosting terms and subtract $(1+\phi)$ times the developer's total forgone rent once.

### A.4. Proposition 3 and Corollary 1

**Three rules for demands.** Fix $n_F\in E_F$. Under the prior rule let $u\in E_O^{\pi_F(n_F)}$ be an open share at the constant demand frequency $\pi_F(n_F)$. Under the closed schedule let $w\in E_O^\pi$ with $\pi(n)=\pi_F(\max\{n,B_F-h/(1+\iota)\})$ on $I_O$. For each election only the decision to demand alignment is imposed. The partner chooses effort and Washington decides on exceptions optimally under open weights. Under discretion let $n_O\in E_O$. Beijing's gross benefits from release are
$$
\begin{aligned}
b^P(n_F,u)&=v[A_F(n_F)-\pi_F(n_F)a_O(u)],\\
b^S(n_F,w)&=v[A_F(n_F)-\pi(w)a_O(w)],\\
b^D(n_F,n_O)&=v[A_F(n_F)-A_O(n_O)].
\end{aligned}
$$
Each $n_F$ admits all three kinds of open continuation by A.1. The quadruples $(n_F,u,w,n_O)$ form a compact set since the residuals are continuous, including jointly in $n_F,u$ under the prior rule. Holding $n_F$ fixed, the three open shares can be chosen independently. Beijing retains in a tie.

For either imposed rule $k=P,S$, discretion induces release otherwise withheld iff $b^k\le C<b^D$. For reversal against both rules replace $b^k$ by $b^*=\max\{b^P,b^S\}$. Thus reversal against both is guaranteed iff $\max b^*\le C<\min b^D$ over feasible quadruples. It is possible iff at some common $n_F$,
$$
\max\{\min_u b^P(n_F,u),\min_w b^S(n_F,w)\}\le C<\max_{n_O} b^D(n_F,n_O).
$$
Dropping either term inside the maximum gives the corresponding test for one imposed rule.

**Proof of Proposition 3.** I first construct a market where release eliminates demands under discretion. I bound the concession that survives when Washington can still respond to sales along the closed schedule. Finally I allow all primitives to vary and check every admissible continuation.

*Construction.* For the illustration set $\iota=0.10$, $Z=2$ almost surely, $m_1=m_2=1$ and
$$
\begin{gathered}
(h,B_F,B_O,c)=(0.265,0.55,0.52,0.42375),\qquad
\mu=0.27,\quad \varepsilon\sim U[-0.01,0.01],\\
(v,R,\phi)=(0.30,0.10,0.20).
\end{gathered}
$$
Thus $C/v=0.40$. Each failure ends in suspension since $m_2n<2$. Hence $p=1$, $D=n$ and $(1-p)/n=0$. Proposition 1 gives a unique share $r_j$ under mandatory demands in each policy. On each feasible interval,
$$
0<\mathcal L_j(n)\le\mathcal L_F(B_F)=0.297<c,\qquad
a_j(n)=\mathcal L_j(n)/c,\qquad T_j(n)=\frac{c}{B_j+h-n/2}-n .
$$
Both thresholds decrease strictly because $B_j+h-n/2\ge0.525$ and $c<2(0.525)^2$.

At $n=1/2$ in $F$, the partner stands to lose $0.2825$ and concedes $2/3$ if pressed. The resulting risk of $1/3$ reproduces the forecast since $0.55-0.265f(1/3)=0.50$. Thus $r_F=1/2$, $\alpha_F=2/3$ and $T_F(r_F)=1/4$.

*Discretion.* Below $r_F$ the residual under mandatory demands is strictly positive by A.1. Discretion can only reduce risk at a given share, so no lower share solves. At and above $r_F$, $T_F(n)\le0.25<0.26=\min\beta$. Every administration demands alignment and the only solution is $r_F$. In $O$, even the lowest threshold satisfies
$$
T_O(B_O)=0.42375/0.525-0.52>0.28=\max\beta .
$$
No administration demands alignment. The unique open share is $B_O=0.52$.

*The prior rule.* Every administration demands at $n_F=1/2$, so $u=r_O$. Since $a_O(0.44)=0.44(0.785-0.22)/0.42375>0.58$, the mandatory residual there exceeds $0.08-0.265f(0.42)>0$. Thus $r_O>0.44$ and $2/3-\alpha_O<0.09<0.40<2/3$ with $\alpha_O=a_O(r_O)$. Beijing strictly prefers retention under the prior rule and release under discretion. In general, under complete deterrence with unique mandatory shares and $v>0$, the interval of positive costs giving this strict reversal against the prior rule has width $v\min\{\alpha_F,\alpha_O\}$.

*The closed schedule.* Since $T_F$ falls, $\pi$ is nondecreasing. Each solution satisfies $w=N(B_O,\pi(w))$. Proposition 1 makes the right side nonincreasing, so the solution is unique. For $0.466\le n\le0.467$ the relevant functions are
$$
\pi(n)=\frac{0.28+n-0.42375/(0.815-n/2)}{0.02},\qquad a_O(n)=\frac{n(0.785-n/2)}{0.42375}.
$$
Both increase on this interval. At $0.466$, $\pi<0.90$ and $a_O>0.607$, so the implied risk satisfies
$$
\pi Q_O<0.90(0.393)<\frac{2.1(0.52-0.466)}{0.265+0.52-0.466}.
$$
The right side is the risk required to reproduce the forecast. At $0.467$, $\pi>0.91$ and $a_O<0.61$, giving
$$
\pi Q_O>0.91(0.39)>
\frac{2.1(0.52-0.467)}{0.265+0.52-0.467}.
$$
Thus the residual changes from positive to negative. Since $\pi(0.466)>0.89$ and $\pi(0.467)<0.92$, at the root $0.466<w<0.467$ we have
$$
0.48<0.89(0.60)<\pi(w)a_O(w)<0.92(0.61).
$$
Beijing can prevent less than $2/3-0.48<0.40=C/v$. It strictly prefers retention even when Washington can adjust its decision to sales.

*American preferences.* Under discretion the American share rises by two percentage points and expected alignment falls from $2/3$ to zero. Under complete deterrence $V_O=0$ and $V_F=\alpha_F[\mu-T_F(r_F)]$ because the closed demand is made with probability one. Washington gains
$$
U_O-U_F=2(0.52-0.50)-\tfrac23(0.27-0.25)=\tfrac{2}{75}>0 .
$$

*An open set of primitives.* The five margins
$$
C-b^P,\quad C-b^S,\quad b^D-C,\quad n_O-n_F,\quad U_O(n_O)-U_F(n_F)
$$
are strictly positive at every constructed quadruple. The third implies $A_F(n_F)>A_O(n_O)$ since $C,v>0$. Suppose arbitrarily small perturbations admitted a quadruple violating one of these tests. Take a sequence tending to the construction and a subsequence with the same nonpositive margin and quadruples converging in $[0,1]^4$. The limiting shares belong to their limiting feasible intervals.

Use the ordinary topology for scalar parameters. Within the admissible laws allow weak convergence of both shocks, with convergence of the first absolute moment of the electoral shock. At the construction no relevant $m_2n$ is an atom of $Z$. Thus $p$ converges even at moving cutoffs, and $D$ converges because the truncated costs are bounded locally and Lipschitz in the cutoff. Since $p>0$ and $0<a_j<1$ at the limit, the thresholds converge. Continuity of the limiting electoral distribution gives convergence of demand probabilities.

For each perturbation the schedule is that economy's closed schedule. Its argument $\max\{w,B_F-h/(1+\iota)\}$ converges to the corresponding limiting argument, so $\pi(w)$ converges as well. All four residuals therefore converge, including the one imposing $\pi_F(n_F)$ at $u$. The limiting quadruple is admissible. The option values converge by truncation and uniform integrability of $\beta$, which bounds the positive part.

The same margin would be nonpositive at a limiting quadruple, a contradiction. Hence all six comparisons hold on a relatively open neighborhood, even if new equilibria appear. Neither complete deterrence nor uniqueness need persist. At the example the mandatory open root exceeds $0.44>B_F-h/(1+\iota)$. Strict positivity of the mandatory residual below the closed interval persists locally by compactness. Thus how the schedule is extended there does not affect the example.

**Why the two restrictions differ.** Change only $R$ to $0.0225$, so $C/v=0.09$. Forecasts are unchanged. Under the prior rule $2/3-\alpha_O<0.09$, whereas under the closed schedule $2/3-0.92(0.61)>0.09$. Beijing now pays under the closed schedule as well as under discretion.

**Any finite discount rate.** Keep $B_F,h,c,Z$ and the margins as above. For each $\iota$ put $t=B_F-r_F>0$, $B_O=B_F-0.6t$ and draw $\beta$ uniformly on $[T_F(r_F)+0.2t,T_F(r_F)+0.6t]$. If $0.49$ is feasible in F, the mandatory residual there is positive at rate zero and increases with the rate. Otherwise even the lowest feasible share exceeds $0.49$. Thus $t<0.06$ and $B_O>0.514$. Both thresholds still fall since $c<2(0.514/2+h)^2$. Since $T_O(B_O)-T_F(r_F)=t[0.8c/((0.54-0.3t)(0.54+0.5t))-0.4]\ge t[0.8c/(0.54\cdot0.57)-0.4]>0.6t$, the same argument gives unique discretionary shares $r_F,B_O$. Washington gains $(0.8-0.4\alpha_F)t>0$. Expected open alignment is positive under both imposed rules. Under the schedule a zero would require $w=B_O>r_F$, where all demand. Compactness therefore gives a positive minimum across the imposed continuations. Choose $C/v$ strictly below $\alpha_F$ and above both zero and the largest reduction under either imposed rule. The same openness proof applies at this rate. These markets vary with the rate, as the bound in A.2 requires.

**Corollary 1.** With additive payoffs and unrestricted country decisions, optimization separates for every common election draw. Each partner faces only its local decisions and the forecasts are combinable across markets. For positive buyer weights summing to one (here $1/J$), guaranteed strict expansion given release is therefore equivalent to
$$
\sum_i\omega_i n_{Oi}^->\sum_i\omega_i n_{Fi}^+.
$$
Possibility reverses the superscripts, keeping the inequality direction. The extrema are simultaneously attainable. Guaranteed actual expansion additionally requires $v\sum_i R_{A,i}^->C$. Washington compares the sum of its national payoff changes to zero. For each rule $k=P,S,D$, sum $b_i^k$ across countries using the same closed vector throughout. Apply the financing tests to these sums, counting $C$ once. For reversal against both rules, take the larger of the two sums under the imposed rules.

Under Proposition 1 each fixed closed vector implies strictly lower prior shares in every market. A worldwide gain under discretion therefore requires a national sign reversal and a strict drop in demand frequency there, for any discretionary pair of vectors. This compares shares given release. Even without the ratio restriction, a positive weighted sum of $n_{Oi}^- - n_{Fi}^+$ requires at least one strictly positive term.

Without the ratio restriction, fix a closed vector and let $\lambda_i=\pi_{Fi}(n_{Fi})$. Since $n_{Fi}$ solves the constant-frequency problem at $\lambda_i$, A.2 puts the smallest open solution strictly below $n_{Fi}$. If it is unique in each country, all lose customers under the prior rule. A worldwide gain under discretion then reverses the sign somewhere. In any gaining country $n_{Oi}>n_{Fi}$ lies above the unique prior root. Continuity and the right endpoint sign imply $S_{Oi}^{\lambda_i}(n_{Oi})<0=S_{Oi}(n_{Oi})$. Since the residual weakly decreases in demand frequency, $\pi_{Oi}(n_{Oi})<\lambda_i$. With multiple prior roots, A.2's funded example can be repeated across countries to give a worldwide gain with no drop in frequency or change of rule.

For given continuations, the reversal from retention under the prior rule to payment under discretion and Washington's preference under discretion have the respective tests
$$
\begin{aligned}
v\sum_i(A_{Fi}-A_i^P)&\le C<v\sum_i(A_{Fi}-A_i^D),\\
(m_1+m_2)\sum_i(n_{Oi}-n_{Fi})&>\sum_i(V_{Fi}-V_{Oi}).
\end{aligned}
$$
The first applies the bilateral payment rule to the sum of benefits. The second sums $U_{Oi}-U_{Fi}$ from A.3. Equal country masses give each national term the same weight.

For opposite national effects, add a second country to the construction in Proposition 3 with $\mu_2=0.02$ and the same election. There $\beta_2\le0.03$. Both thresholds decrease to minima above $0.03$, since $T_F(B_F)=0.42375/0.54-0.55>0.03$ and $T_O(B_O)>0.28$. Ordinary service prevails. The American share falls from $0.55$ to $0.52$ while it rises from $0.50$ to $0.52$ in the first country. The second contributes zero alignment under either policy, so Beijing still pays for release under discretion. For the family at any finite rate, keep $\mu_2=0.02$. The common shock has magnitude at most $0.2t<0.012$, so neither threshold is reached. The two share changes are $0.4t$ and $-0.6t$.



**How much margin compression can the two governments tolerate?** Keep closed terms fixed. After release let US margins be $m_t-\kappa_t>0$ on dates $t=1,2$, with $\kappa_t\ge0$. Let $B$ denote the revised $B_O$, common to both dates, with $h<B<B_F$. Use the same terms under all three rules. For example, a price cut of $x$ on each date at unchanged unit costs gives $\kappa_1=\kappa_2=x$ and $B=B_O+x$.

Write $s=(\kappa_1,\kappa_2,B)$ and $s_0=(0,0,B_O)$. At each $s$, use $(m_2-\kappa_2)n$ for open exceptions and $B$ for the partner's loss and buyers' choices. Keep the continuity assumption on $p$. At fixed $n$, raising $B$ increases $\mathcal L_O$ by $n$ times the increase in $B$. Together with A.2 this weakly raises $a_O$ and weakly lowers $T_O$. Since both $p$ and $a_O$ can rise, $p(1-a_O)$ need not fall. Recompute all open roots, imposing only the demand decision under $P$ and $S$.

Let $L(s)=\max b^*$ and $H(s)=\min b^D$ over the resulting quadruples. Beijing's strict reversal holds for all quadruples exactly when
$$
L(s)-L(s_0)<C-L(s_0),\qquad H(s_0)-H(s)<H(s_0)-C .
$$
Indeed these inequalities rearrange to $L(s)<C<H(s)$. The first bounds the increase in the largest benefit under either imposed rule. The second bounds the loss in the smallest benefit under discretion. At equality on the left Beijing still retains in the binding comparison but loses its strict preference.

For each discretionary pair, Washington loses $(\kappa_1+\kappa_2)n_O$ relative to valuing the new customer base at the old margins, holding the new option value fixed. Subtracting $U_F$ and dividing by $n_O>0$ gives the exact condition for a strict preference across all pairs,
$$
\kappa_1+\kappa_2 <
\min_{n_F,n_O}\frac{(m_1+m_2)(n_O-n_F)+V_O-V_F}{n_O}.
$$
Here $n_O$ and $V_O$ incorporate the new terms. For all of Proposition 3 also check $\min E_O>\max E_F$. Lower alignment follows from $H(s)>C$. For worldwide release sum benefits by rule before taking extrema and count $C$ once. For common cuts sum the numerator and denominator separately across countries before minimizing over vectors.

In the construction $A_F-C/v=2/3-2/5=4/15$. Thus both imposed rules must keep expected alignment strictly above $4/15$ at every root and discretion must keep it strictly below. With only a first-period cost increase, roots and option values stay fixed, so Washington's ceiling is $(2/75)/0.52=2/39$. For the equal price cut $0\le x<0.03$, $p=1$ still holds and $T_O$ still decreases since its derivative is $(1-x)[c/(2(B+h-n/2)^2)-1]<0$. Hence all administrations forgo demands at every open forecast exactly when
$$
(1-x)\left[\frac{0.42375}{0.525+x/2}-0.52-x\right]\ge 0.28.
$$
Substitute $n=B$ in $T_O$ and compare with $\max\beta$. This bound tests complete deterrence. The financing test allows demands as long as expected alignment stays below $4/15$ under discretion and above it under both imposed rules.

\newpage

### A.5. Proposition 4. Political stakes and the roots

**(a) Ordering.** Raising $\mu$ weakly increases $\pi_j$ at every forecast, so the residual weakly decreases. It is nonpositive at the old smallest root and remains nonnegative at the left endpoint. Thus the new smallest root is weakly lower. Above the old largest root the residual was already strictly negative and stays so. The largest root also weakly falls. At a unique interior root where $S$ is continuously differentiable nearby and $S_n\ne0$, the crossing implies $S_n<0$ and the local branch satisfies $dn/d\mu=-S_\mu/S_n$. Neither argument orders arbitrary roots.

**(b) Inversion.** Under the assumptions of part (b), suppress $j$. Since $0<Q<1$ on $I$, the unique forced share satisfies $B-h/(1+\iota)<r<B$. Below $r$ the forced residual is positive, hence so is the discretionary residual. For $n\in[r,B]$ the risk required by buyers is $(2+\iota)(B-n)/(h+B-n)$. Divide by $Q(n)$ to obtain the required frequency
$$
w(n)=\frac{(2+\iota)(B-n)}{(h+B-n)Q(n)}.
$$
At $r$, $w=1$. Above $r$ the forced residual is negative, so required risk is below $Q$. Thus $0<w<1$ in the interior and $w(B)=0$. In the interior $\pi=w$ iff $\mu=M(n)=T(n)-G^{-1}(1-w(n))$. Using the support endpoints for the extreme quantiles extends $M$ continuously to $L=M(r)=T(r)+e$ and $K=M(B)=T(B)-e$. At $r$ every $\mu\ge L$ gives the required probability one. At $B$ every $\mu\le K$ gives zero. These conditions are necessary too, since $G$ increases strictly on its support.

Count the qualifying endpoints and all distinct interior intersections. If $M$ strictly increases there are two roots at $L,K$, three between and one elsewhere. If it strictly decreases there is one root everywhere, interior for $K<\mu<L$. In Table 1's economy $L_O<K_O$. For any $\mu_1<\mu_2$ between them both $r_O$ and $B_O$ solve at both means. Comparing $r_O$ at the lower mean with $B_O$ at the higher gives the increase allowed by part (a).

**(c) Complete deterrence.** A pair with certain demands in F and none in O exists iff $L_F\le\mu\le K_O$. Only that pair survives throughout
$$
\max M_F<\mu<\min M_O.
$$
Unique complete deterrence requires the corresponding weak inequalities. Indeed $r_F$ alone requires $\mu\ge L_F$, $\mu>K_F$ and no interior intersection, so by continuity $M_F(n)<\mu$ for all $n>r_F$ in its domain. Symmetrically $B_O$ alone requires $\mu\le K_O$ and $M_O(n)>\mu$ for all $n<B_O$. At equality with the maximum only $r_F$ may attain it, and at equality with the minimum only $B_O$ may attain it. These rules allow a singleton. Always intersect with $\mu\ge e$.

**Influence under complete deterrence.** In such a pair $R_A=\alpha_F=a_F(r_F)$, so for $\delta\in(0,1]$ the target is met iff $p(r_F)\mathcal L_F(r_F)\ge c\delta$. It is realized if in addition $v\alpha_F>C$. Washington has $V_O=0$ and $V_F=\alpha_F[\mu-T_F(r_F)]$, so prefers release below
$$
\mu^*=T_F(r_F)+(m_1+m_2)(B_O-r_F)/\alpha_F
$$
and opposes it above for that pattern. The first margin affects preferences before the election but only the second enters enforcement.

At every closed root $A_F=J_F(n_F)$ with $J_F(n)=w_F(n)a_F(n)$ on $[r_F,B_F]$. If $J_F$ is maximized at $r_F$, then $R_A\le\alpha_F$ in all pairs. A sufficient condition is nonincreasing $p\mathcal L_F$ there since $w_F\le1$. If there exists a complete deterrence pair at some admissible mean, this upper bound is attained. Over all means and pairs a realized reduction of at least $\delta>0$ is then possible iff $\alpha_F\ge\delta$ and $v\alpha_F>C$. This need not guarantee that loss at that mean.

\newpage

**A test at one forecast under uniqueness.** Fix any closed root $n=n_F$. If O has a unique root, then $n_O>n$ iff $n<B_O$ and $S_O(n)>0$, by the sign property on $I_O$ and $n>B_O-h/(1+\iota)$. Equivalently the second test is $q_O(n)<(2+\iota)(B_O-n)/(h+B_O-n)$. For a gain of at least $z>0$, replace $n$ in these tests by $n+z$ and allow equality. Because $Q_O(n)\ge Q_F(n)$ on the overlap, the strict test requires $\pi_O(n)<\pi_F(n)$. Guaranteed expansion across all pairs also gives the strict test at every closed root by A.3, even with many open roots.

**Electoral mass.** *Required risk reduction.* Fix $n=n_F$ passing the strict local test. Write $k=2+\iota$, $q=q_F$, $t=B_F-n$ and suppress the common argument $n$ throughout. Since $n<B_O$, $t>d$. Subtract the maximum risk compatible with keeping the original share from $q=kt/(h+t)$ to obtain
$$
q-q_O>\frac{kt}{h+t}-\frac{k(t-d)}{h+t-d}
=\frac{khd}{(h+t)(h+t-d)}.
$$

*Administrations that switch.* Since $Q_O\ge Q_F>0$, the risk reduction is at most $Q_F(\pi_F-\pi_O)$. If the electoral density is bounded by $\rho>0$, then
$$
\frac{khd}{(h+t)(h+t-d)Q_F}<\pi_F-\pi_O
\le \rho(T_O-T_F).
$$
The left side is a lower bound on the drop the cheaper Chinese offer requires. The right side caps the electoral probability between the thresholds.

*Necessary bound.* Write $\ell=\mathcal L_F(n)/n=h+t+n/2$. Since $q>0$, $0<a_O=a_F(\ell-d)/\ell<a_F<1$. Thus $T_O-T_F=Dd/[a_F(\ell-d)]$. Substitute this difference and $Q_F=p(1-a_F)$, cancel $d$ and use $h+t=kh/(k-q)$. Then
$$
pT_F>\frac{kh(\ell-d)}{\rho(h+t)(h+t-d)}
\ge\frac{k-q}{\rho}\left(1+\frac{n(k-q)}{2kh}\right)
>\frac{(k-q)(3k-2q)}{2k\rho}.
$$
The weak inequality uses $(\ell-d)/(h+t-d)=1+n/[2(h+t-d)]$. The last step uses $B_F>h$, hence $n/h>(k-2q)/(k-q)$. Multiplying by $A_F>0$ and using $A_F pT_F=Dq$ gives
$$
D(n_F)q_F>\frac{A_F(k-q_F)(3k-2q_F)}{2k\rho}.
$$
Passing this test alone does not ensure enough administrations switch.

\newpage

**Proposition 2. Expansion under an unchanged decision rule.** Set $\iota=0.10$, $m_2=1$, $Z$ uniform on $[0,1]$, $\beta$ uniform on $[0.51,0.61]$ and $(B_F,B_O,h,c)=(0.84,0.83,0.80,0.3968)$.

*At 80%* in F,
$$
p=0.20,\quad \mathcal L_F=0.992,\quad a_F=0.50,\quad D=0.48,\quad T_F=0.48.
$$
Hence $\pi_F=1$ and $q_F=0.10$. Buyers reproduce the forecast since $0.84-0.80(0.10/2.00)=0.80$. At this same forecast in O, $\mathcal L_O=0.984$, $a_O=0.1968/0.3968$ and $T_O<0.51$. Every administration still demands alignment. Since $Q_O\ge Q_F$ there, $S_O(0.80)\le-d<0$. There is a smaller open root by continuity.

*At 83%* in O, $\mathcal L_O=1.00845$, $p=0.17$, $D=0.48555$ and $T_O>0.61$. No one demands and $B_O=0.83$ is an open root. In F, $\mathcal L_F=1.01675$ and $a_F=0.17(1.01675)/0.3968$, so $T_F(0.83)>0.61$ as well. The decisions agree across policies at both forecasts, although the thresholds differ.

*At 84%* in F, $a_F\simeq0.41323$ and $D=0.4872$, so $T_F>0.61$ and $B_F=0.84$ is a closed root. Comparing the two largest shares gives a loss.

Impose the closed decision at every election and share under both policies, using the decision at $B_F-h/(1+\iota)$ for lower forecasts. This gives a continuous frequency $\pi(n)=\pi_F(\max\{n,B_F-h/(1+\iota)\})$. The pair $(0.80,0.83)$ survives, with demand frequency falling from one to zero. The imposed decisions need not be optimal elsewhere under open weights. This proves the possibility in Proposition 2 without implying that release coordinates buyers on this pair.

The strict local test fails at $0.80$. With $\rho=10$, the two sides of the necessary density inequality are $0.048$ and $61/420\simeq0.14524$. The inequality fails too, despite the gain in this pair.

**Partial demands.** Under unique adoption in both regimes, take brackets $[l,u]\subseteq I_j$ with $S_j(l)\ge0\ge S_j(u)$. The root lies inside. Because $\mathcal L_j$ increases and $p$ decreases weakly, lower and upper bounds on $a_j$ are $\min(1,p(u)\mathcal L_j(l)/c)$ and $\min(1,p(l)\mathcal L_j(u)/c)$. For $p>0$ throughout the brackets multiply these by $1-G(\max T_j-\mu)$ and $1-G(\min T_j-\mu)$ respectively, taking extrema on the bracket. Subtract the opposite bounds across regimes to bound $R_A$. Bisection retaining the signs converges to the roots and these bounds resolve every strict comparison by continuity. Tracking one sign change need not bound all solutions under multiplicity.

As a special case, under A.5's inversion assumptions, if both $M_j$ increase strictly and $e<L_F<K_F<L_O<K_O$, the unique pairs outside the two closed bands are $(B_F,B_O),(r_F,B_O),(r_F,r_O)$ in order. The respective reductions are $0,\alpha_F,\alpha_F-\alpha_O$ with $\alpha_j=a_j(r_j)>0$, so the middle reduction is strictly largest even without the bound on $J_F$. The corresponding share changes are $-d,B_O-r_F,r_O-r_F$. The last is strictly negative by A.2's common-rule comparison with $\pi\equiv1$ and unique forced shares. The illustrations do not assume this ordering of bands.

For buyer fractions $\omega_L,\omega_M,\omega_H$ in those three ranges, the aggregate change is $-\omega_Ld+\omega_M(B_O-r_F)-\omega_H(r_F-r_O)$. Hence worldwide expansion given release occurs iff $\omega_M(B_O-r_F)>\omega_Ld+\omega_H(r_F-r_O)$. With only the first two patterns and $B_O>r_F$, the change is positive iff $\omega_L<(B_O-r_F)/(B_F-r_F)$. The same averaging applies to any given pair of countries displaying just these two patterns.

\newpage

### A.6. Individual offers

**The offer at fixed coverage.** At a common discount rate $\iota$ and risk $q$, give the treatment group the improved Chinese option for both dates and the control group access to the improvement only after the second decision. Fix the fraction offered early help and randomize the offer independently of permanent type. In each group the population distribution of $x$ remains uniform on $[0,1]$. An individual firm's assignment leaves the aggregate environment unchanged.

**The private contrast.** Perfect delivery, common $h$ and unchanged American prices shift the first US purchase threshold by exactly $-d$. To see this, apply A.1 with $B_O$ to early recipients and $B_F$ to late recipients. The latter cannot use the improvement on either date. The thresholds are interior because $0\le f(q)\le 1/(1+\iota)$ and $0<h<B_O<B_F<1$. For either threshold $t$ the share buying American service is $\Pr(x<t)=t$. Thus
$$
\begin{aligned}
&\Pr(\text{US first}\mid\text{early})-\Pr(\text{US first}\mid\text{late})\\
&\qquad=(B_O-h f(q))-(B_F-h f(q))=-d .
\end{aligned}
$$
The risk adjustment cancels because the two groups anticipate the same risk at the same discount rate and earn the same return to experience. An intervention changing experience, prices of US service or individual beliefs differently would not isolate that private channel.

**The policy contrast.** Under universal release the risks need not agree. Subtracting the two policy shares in A.2 instead gives $-d+h[f(q_F)-f(q_O)]$. Since $d>0$, this reverses the sign of the individual contrast exactly when $h[f(q_F)-f(q_O)]>d$. An individual offer experiment at one coverage cannot by itself identify the political effect of coverage.

The distinction persists across markets. For country $i$ at a given share $n$, the demand indicator under discretion is $\mathbf 1\{\varepsilon>T_j(n)-\mu_i\}$. Its expectation over elections is $1-G(T_j(n)-\mu_i)$. In a single election all markets share the same draw of $\varepsilon$. Variation across those markets therefore compares decisions conditional on that draw. The two policy regimes supply no decision rule for intermediate coverage rates.

\clearpage

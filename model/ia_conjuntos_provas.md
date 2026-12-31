### A.1. Buyer choice, continuation and equilibrium

The setup is that of the model section. Normalize the Chinese payoff without experience to zero. If access continues, the second-period values for US and Chinese starters are respectively $\max(g+h,0)$ and $\max(g,h)$. Under a US cutoff they are $0$ and $h$. A firm takes the probability $q$ of a cutoff as given. The difference between starting with the US and China is
$$
g+\frac{(1-q)[\max(g+h,0)-\max(g,h)]-qh}{1+r}.
$$
For $g>h$ this is at least $g-h/(1+r)>0$. For $g<-h$ it equals $g-h/(1+r)<0$. In between, multiplying by $1+r$ gives $(2+r-q)g-qh$. The marginal type satisfies $g=h f_r(q)$ where $f_r(q)=q/(2+r-q)$. Hence $n=B_j-h f_r(q)$ in $I_j=[B_j-h/(1+r),B_j]$. Even a certain cutoff leaves the first service and sacrifices the experience a Chinese start would have earned.

In particular, the marginal buyer compares the current gain $g$, the additional gain $g$ if service continues and the loss of experience $h$ otherwise. Its indifference equation is $(1+r)g+(1-q)g-qh=0$. If instead $h=0$, both continuation maxima are $\max(g,0)$ with access and zero without it. With fully transferable experience either start adds $h$ to both of these continuation values. In either benchmark the continuation difference vanishes, so the initial choice depends only on the sign of $g$ and the American share is $B_j$.

On any such threshold allocation, US starters have $g\ge0$ and Chinese starters have $g\le h$. Up to null ties all repeat with access. Losing access therefore costs the partner
$$
\mathcal L_j(n)=\int_0^n (B_j-x+h)\,dx=n(B_j+h)-n^2/2 .
$$
Since $\mathcal L_j'(n)=B_j+h-n\ge h$ on $I_j$, exposure rises with the number of American customers. For a given share in the overlap, $\mathcal L_{\mathrm{C}}(n)-\mathcal L_{\mathrm{O}}(n)=nd$. The two signs put no general ordering on losses evaluated at different equilibrium shares.

The public history records the share. For unexpected shares, assign the lowest $n$ types to US starts. For any composition use the same continuation maxima to calculate the mass $n_2$ that would use US service with access and the total loss from a cutoff. In the decisions below use $m_2n_2$ as the margin at risk and the corresponding loss. No individual deviation changes the share. On $I_j$ under these beliefs $n_2=n$.

The shocks satisfy Assumption \ref{ass:shocks}, and $Z$ is learned only after failure. Under ordinary service the partner minimizes $ca^2/2$ and chooses zero. Under certification it fails with probability $1-a$, so maximizing \eqref{eq:partner} means minimizing $ca^2/2+(1-a)p\mathcal L_j$. The derivative is $ca-p\mathcal L_j$ and the second derivative is $c>0$. Projecting the unconstrained optimum onto $[0,1]$ gives the unique minimizer in \eqref{eq:effort}. After failure Washington compares the cost $Z$ of an exception with the margin $m_2n$ that suspension sacrifices and grants the exception at equality, which gives $p$ and $D$ in \eqref{eq:excep}. Washington keeps the first margin either way. Relative to uninterrupted service, failure costs the smaller of the second margin and the political cost of an exception, while the effort is valuable even if certification fails. Comparing certification with ordinary service gives the increment $\beta a_j-(1-a_j)D$. Washington demands alignment only for a positive increment, which gives the threshold and frequency in \eqref{eq:threshold}, with $q_j=\pi_jQ_j$ and $A_j=\pi_ja_j$. At $a_j=1$ a demand involves no suspension. Since $D$ is Lipschitz and $q_j\le p$, the residual $S_j$ of the adoption equation \eqref{eq:residual} is continuous even where $p=0$. It is nonnegative on the left endpoint and nonpositive on the right. Its zeros are necessary by buyer optimality and sufficient by the continuation strategies just constructed. With one zero its sign is strictly positive below and strictly negative above that zero. This argument also applies to an imposed continuous demand probability. Unless an argument is shown, evaluate each variable at its own policy's root.

**Attainability.** At fixed $\mu$ write $E_j=\{n\in I_j:S_j(n)=0\}$. This nonempty closed subset of a compact interval is compact. The functions $\mathcal L_j,a_j,q_j$ are continuous. So are $A_j$ and $\pi_j$. In fact, where $p=0$, $A_j\le a_j$ tends to zero, and if $\Pr(Z>0)>0$ then $D(n)>0$ for $n>0$, so $T_j$ tends to infinity as $a_j$ tends to zero. If $Z=0$ almost surely then $\pi_j=0$ everywhere. Moreover,
$$
V_j(n)=\mathbb E[(\beta a_j(n)-(1-a_j(n))D(n))_+]
$$
is continuous by dominated convergence with integrable bound $\beta$ and is at most $\mu a_j(n)$. Profits and government values are continuous as well. For each continuous outcome $X_j$ denote its attained extrema on $E_j$ by $X_j^-,X_j^+$. These need not occur at the smallest or largest share.

Choose any pair in $E_{\mathrm{C}}\times E_{\mathrm{O}}$. Use the specified closed continuation after no offer and after any rejected offer, and the specified open continuation after every accepted offer. Complete play by A.1 and the optimal financing decision below. No forecast depends on the payment within an access policy. Every such pair therefore supports the associated optimal choice. A counterfactual share in an unreached continuation need not be observed. I attach no probabilities to pairs.

### A.2. Proposition 1, Lemma 2 and their limits

**The restriction on exceptions.** If $Z$ has continuous density $f_Z$ and distribution function $F_Z$, set $z=m_2n>0$. Differentiating gives
$$
\frac{d}{dn}\frac{1-p(n)}{n}
=\frac{z f_Z(z)-F_Z(z)}{n^2}.
$$
On each feasible interval the derivative is nonpositive exactly when $f_Z(z)\le F_Z(z)/z$. The right side averages the density over $[0,z]$. Strict increase over that whole range implies a strict violation, whereas a positive slope near $z$ alone does not establish one. The proof below uses the ratio directly and does not require a density.

\bproof{Proof of Proposition \ref{prop:frequency}}

*Step 1, constant frequency.* Let $p$ be continuous and nonincreasing. Assume in addition that $(1-p(n))/n$ is nonincreasing on each feasible interval under comparison. A unit second margin and $Z$ uniform on $[0,1]$ give $p(n)=1-n$ and a constant ratio. For a fixed demand probability $\lambda\in[0,1]$ independent of the forecast, buyer types and $Z$, put
$$
a_B(n)=\min\{1,p(n)n(B+h-n/2)/c\},\qquad q=\lambda p(n)[1-a_B(n)].
$$
A.1 gives existence. Inverting demand gives $q=(2+r)(B-n)/(B+h-n)$. Divide the required and actual probabilities of uninterrupted service by $n$. The fixed point is equivalent to $P_B^{\rm req}(n)=P_{B,\lambda}^{\rm act}(n)$, where
$$
\begin{aligned}
P_B^{\rm req}(n)&=\frac{(1+r)[1-(B-h/(1+r))/n]}{B+h-n},\\
P_{B,\lambda}^{\rm act}(n)&=\frac{1-\lambda p(n)[1-a_B(n)]}{n}\\
&=\min\left\{\frac1n,\frac{1-\lambda}{n}
+\lambda\frac{1-p(n)}{n}+\frac{\lambda p(n)^2(B+h-n/2)}{c}\right\}.
\end{aligned}
$$
All denominators are positive on $I_B=[B-h/(1+r),B]$. The minimum implements the alignment cap, including $a_B=1$ on any number of subintervals. The numerator of $P_B^{\rm req}$ is nonnegative and strictly increasing and its denominator strictly decreases. Both entries of the minimum are nonincreasing by the ratio assumption and the monotonicity of $p$ and $B+h-n/2$. Thus $P_B^{\rm req}-P_{B,\lambda}^{\rm act}$ strictly increases. There is exactly one zero $N(B,\lambda)$, even for $\lambda=0,1$ or an endpoint solution.

*Step 2, comparative statics.* At fixed $\lambda$ let $B_2>B_1$. If $N(B_1,\lambda)<B_2-h/(1+r)$, the second share is strictly larger. Otherwise the first root is in both intervals since it is at most $B_1<B_2$. There $P_B^{\rm req}$ falls strictly with $B$ and $P_{B,\lambda}^{\rm act}$ rises weakly. Hence the new difference is strictly negative and its zero strictly higher. At fixed $B,n$, $P_{B,\lambda}^{\rm act}$ is weakly decreasing in $\lambda$, even at saturation. The zero therefore moves weakly left. Under the prior rule $\lambda=\pi_{\mathrm{C}}(n_{\mathrm{C}})$ in both policies and $n_{\mathrm{C}}=N(B_{\mathrm{C}},\lambda)$, so release strictly lowers the share.

*Step 3, discretion.* Take any two discretionary equilibria. Atomistic buyers treat the share as given. Replacing the decision by its frequency at the root preserves the adoption equation at that point. Hence if $\pi_{\mathrm{O}}(n_{\mathrm{O}})\ge\pi_{\mathrm{C}}(n_{\mathrm{C}})$,
$$
n_{\mathrm{O}}=N(B_{\mathrm{O}},\pi_{\mathrm{O}})\le N(B_{\mathrm{O}},\pi_{\mathrm{C}})<N(B_{\mathrm{C}},\pi_{\mathrm{C}})=n_{\mathrm{C}} .
$$
This proves part (b) without ordering the discretionary roots within either policy. The condition is necessary for expansion and insufficient, as $\mu=0.631$ in Table \ref{tab:payoffs} shows.
\eproof

\bproof{Proof of Lemma \ref{lem:common}}
*Step 1.* For a common continuous rule $\pi(n)$ let $S_j^\pi=B_j-hf_r(\pi Q_j)-n$ and $E_j^\pi$ be its zero set on $I_j$. On the overlap $\mathcal L_{\mathrm{C}}-\mathcal L_{\mathrm{O}}=nd>0$ implies $Q_{\mathrm{O}}\ge Q_{\mathrm{C}}$ and $S_{\mathrm{O}}^\pi\le S_{\mathrm{C}}^\pi-d$.

*Step 2.* Any closed extremum above $B_{\mathrm{O}}$ exceeds every open root. Otherwise it lies in the overlap. At $\min E_{\mathrm{C}}^\pi$ the open residual is then strictly negative, so the left endpoint sign gives a smaller open root. At and above $\max E_{\mathrm{C}}^\pi$ in the overlap the closed residual is nonpositive, so the open residual is strictly negative throughout. Thus $\min E_{\mathrm{O}}^\pi<\min E_{\mathrm{C}}^\pi$ and $\max E_{\mathrm{O}}^\pi<\max E_{\mathrm{C}}^\pi$. This orders corresponding extrema without ordering every pair.
\eproof

**A funded gain through exceptions.** At $r=0.10$, outside the ratio restriction, set $m_1=m_2=c=v=1$, $R=0.02$, $\phi=0$, $(B_{\mathrm{C}},B_{\mathrm{O}},h)=(0.32,0.30,0.20)$ and $\beta$ uniform on $[25,26]$. With probability $0.7$ draw $Z$ uniformly on $[0.20,0.22]$ and otherwise set $Z=1$. Across that band $p$ falls continuously from one to $0.3$ and $(1-p)/n$ rises. On both feasible intervals $\mathcal L_j\ge0.045$, $a_j\ge0.0135$ and $D\le0.32$. Thus $T_j<25$ and every administration demands alignment.

In $\mathrm{C}$, $q_{\mathrm{C}}(0.20)=0.916$ makes the residual negative there. In $\mathrm{O}$, $q_{\mathrm{O}}(0.22)\le0.30$ makes it positive there. The endpoint signs give a closed root below $0.20$ and an open root above $0.22$. Then $A_{\mathrm{C}}\ge\mathcal L_{\mathrm{C}}(0.32-0.20/1.10)>0.0623$ since $p(n_{\mathrm{C}})=1$, and $A_{\mathrm{O}}\le0.3\mathcal L_{\mathrm{O}}(0.30)=0.0315$. Beijing pays since $R_A>K/v=0.02$. More frequent exceptions sustain expansion in this pair. The common rule $\pi\equiv1$ precludes a guarantee.

**Size of the gain.** For every pair, with $f_r(q)=q/(2+r-q)$,
$$
\Delta n=h[f_r(q_{\mathrm{C}})-f_r(q_{\mathrm{O}})]-d,\qquad \Pi_j=n_j[m_1+m_2(1-q_j)].
$$
Subtract the shares in A.1 and count $n_j$ sales today and $(1-q_j)n_j$ in expectation tomorrow. Since $f_r'(q)=(2+r)/(2+r-q)^2>0$, $n_{\mathrm{O}}>n_{\mathrm{C}}$ requires $q_{\mathrm{O}}<q_{\mathrm{C}}$. Hence $(1-q_{\mathrm{O}})n_{\mathrm{O}}>(1-q_{\mathrm{C}})n_{\mathrm{C}}$. Even with fewer initial sales the second margin can cover the loss (Table \ref{tab:payoffs}, $\mu=0.631$). A gain in share requires $h f_r(q_{\mathrm{C}})>d$ even at $q_{\mathrm{O}}=0$. Multiplying by $2+r-q_{\mathrm{C}}>0$ gives $(h+d)q_{\mathrm{C}}>(2+r)d$, impossible if $h\le(1+r)d$. At fixed $q_{\mathrm{C}}>q_{\mathrm{O}}$ the difference $f_r(q_{\mathrm{C}})-f_r(q_{\mathrm{O}})$ falls with $r$ since $q/(2+r-q)^2$ increases in $q$. Equilibrium risks can change as well.

Expansion implies lower risk and higher profit, and requires $q_{\mathrm{C}}>(2+r)d/(h+d)$. If $q_{\mathrm{C}}\le\bar q\in(0,1]$ and $\Delta n\ge z>0$, put $\eta=(2+r-\bar q)/\bar q$. Then $t=B_{\mathrm{C}}-n_{\mathrm{C}}=h f_r(q_{\mathrm{C}})\ge d+z$, so $h\ge \eta t\ge \eta(d+z)$ and $d+z<1/\eta$. Since $h<B_{\mathrm{O}}=n_{\mathrm{C}}+t-d$, it follows that $n_{\mathrm{C}}>h-t+d\ge(\eta-1)z+\eta d$.

**Sensitivity to American margins.** At fixed $n,B_j$, a fall in $m_2$ expands the event $Z>m_2n$ weakly and lowers $\min\{Z,m_2n\}$ weakly for each $Z$. Hence $p$ weakly increases, $D$ weakly decreases and $a_j$ weakly increases. Where $a_j>0$, both nonnegative factors in $T_j=D(1/a_j-1)$ weakly decrease. Starting from $a_j=0$, the old threshold is infinite. A price cut that also changes $B_j$ or equilibrium adoption need not have just this effect.

With policy-specific margins, uninterrupted business is worth $(m_{1,j}+m_{2,j})n_j$ to Washington, while suppliers earn $[m_{1,j}+m_{2,j}(1-q_j)]n_j$. To see why a gain in customers need not raise either amount, fix an expanding pair from A.4. Hold buyers' terms and $m_2$ fixed and vary the first margin through unit costs. Neither the adoption equation nor the demand decision depends on $m_1$. Since $n_{\mathrm{C}}>0$, taking $m_{1,\mathrm{C}}$ sufficiently large relative to fixed $m_{1,\mathrm{O}}$ makes both amounts larger under retention. This is a comparison of given margins, without an optimal pricing assumption.

### A.3. Proposition 2 and the guarantee tests

**Commercial effects.** By A.1, for continuous outcomes the extrema of $X_{\mathrm{O}}-X_{\mathrm{C}}$ are $X_{\mathrm{O}}^--X_{\mathrm{C}}^+$ and $X_{\mathrm{O}}^+-X_{\mathrm{C}}^-$. They are attainable but intermediate differences may be absent. Imposing publication in every pair, strict expansion is guaranteed iff $n_{\mathrm{O}}^->n_{\mathrm{C}}^+$ and possible iff $n_{\mathrm{O}}^+>n_{\mathrm{C}}^-$. A positive effect depends on expectations exactly when it is possible and not guaranteed, including ties in the other pairs.

Guaranteed strict expansion is equivalent to $n_{\mathrm{C}}^+<B_{\mathrm{O}}$ and $S_{\mathrm{O}}>0$ everywhere on $[B_{\mathrm{O}}-h/(1+r),n_{\mathrm{C}}^+]$. Indeed $n_{\mathrm{C}}^+\ge B_{\mathrm{C}}-h/(1+r)>B_{\mathrm{O}}-h/(1+r)$, and before the first open root the continuous residual is strictly positive by its left endpoint sign. Conversely positivity on that entire interval rules out every root there, including a tangency. For a weak target $z>0$, require $n_{\mathrm{C}}^++z\le B_{\mathrm{O}}$ and strict positivity on $[B_{\mathrm{O}}-h/(1+r),n_{\mathrm{C}}^++z)$. A root at $n_{\mathrm{C}}^++z$ is allowed.

\bproof{Proof of Proposition \ref{prop:reveals}}

*Step 1, part (a).* Under guaranteed expansion, every $n\in E_{\mathrm{C}}$ lies in the interval just tested. Hence
$$
0<S_{\mathrm{O}}(n)-S_{\mathrm{C}}(n)=h[f_r(q_{\mathrm{C}}(n))-f_r(q_{\mathrm{O}}(n))]-d.
$$
Since $f_r$ increases strictly, $q_{\mathrm{C}}(n)>q_{\mathrm{O}}(n)$. But $\mathcal L_{\mathrm{C}}(n)-\mathcal L_{\mathrm{O}}(n)=nd>0$, so $Q_{\mathrm{O}}(n)\ge Q_{\mathrm{C}}(n)$. Thus $\pi_{\mathrm{O}}(n)<\pi_{\mathrm{C}}(n)$. In fact $q_{\mathrm{C}}(n)>0$ implies $p(n)>0$ and $a_{\mathrm{C}}(n)<1$, so $0<a_{\mathrm{O}}(n)<a_{\mathrm{C}}(n)$. The electoral interval $T_{\mathrm{C}}(n)<\beta\le T_{\mathrm{O}}(n)$ has strictly positive probability at every closed root. This proves part (a).

*Step 2, part (b).* 
Take $m_2=1$, $Z=2$ almost surely and $c>\mathcal L_{\mathrm{C}}(B_{\mathrm{C}})$. Then $p=1$, $D=n$, $0<a_{\mathrm{C}}<1$ and Proposition \ref{prop:frequency} gives a unique mandatory share $n_{\mathrm{C}}^{\mathrm{all}}<B_{\mathrm{C}}$. Choose $\max\{h,n_{\mathrm{C}}^{\mathrm{all}}\}<B_{\mathrm{O}}<B_{\mathrm{C}}$. For $\beta$ uniform on $[0,H]$ as $H$ grows, $\pi_{\mathrm{C}}$ converges uniformly to one since $T_{\mathrm{C}}$ is bounded. All closed roots approach $n_{\mathrm{C}}^{\mathrm{all}}$ by compactness and uniqueness of the limiting root. Hence for large finite $H$ they all lie below $B_{\mathrm{O}}$.

On the overlap $0<T_{\mathrm{C}}<T_{\mathrm{O}}<H$ for large $H$, so the frequency falls strictly everywhere there. Yet both frequencies approach one uniformly. Since $Q_{\mathrm{O}}\ge Q_{\mathrm{C}}$, the limiting difference $S_{\mathrm{O}}-S_{\mathrm{C}}$ is at most $-d$ throughout the overlap. For large finite $H$ the open residual is therefore negative at every closed root, ruling out guaranteed expansion. This proves part (b).

*Step 3, part (c).* Set $r=0.10$, $m_2=1$, $Z$ uniform on $[0,1]$, $\beta$ uniform on $[0.51,0.61]$ and $(B_{\mathrm{C}},B_{\mathrm{O}},h,c)=(0.84,0.83,0.80,0.3968)$.

*At 80%* in $\mathrm{C}$,
$$
p=0.20,\quad \mathcal L_{\mathrm{C}}=0.992,\quad a_{\mathrm{C}}=0.50,\quad D=0.48,\quad T_{\mathrm{C}}=0.48.
$$
Hence $\pi_{\mathrm{C}}=1$ and $q_{\mathrm{C}}=0.10$. Buyers reproduce the forecast since $0.84-0.80(0.10/2.00)=0.80$. At this same forecast in $\mathrm{O}$, $\mathcal L_{\mathrm{O}}=0.984$, $a_{\mathrm{O}}=0.1968/0.3968$ and $T_{\mathrm{O}}<0.51$. Every administration still demands alignment. Since $Q_{\mathrm{O}}\ge Q_{\mathrm{C}}$ there, $S_{\mathrm{O}}(0.80)\le-d<0$. There is a smaller open root by continuity.

*At 83%* in $\mathrm{O}$, $\mathcal L_{\mathrm{O}}=1.00845$, $p=0.17$, $D=0.48555$ and $T_{\mathrm{O}}>0.61$. No one demands and $B_{\mathrm{O}}=0.83$ is an open root. In $\mathrm{C}$, $\mathcal L_{\mathrm{C}}=1.01675$ and $a_{\mathrm{C}}=0.17(1.01675)/0.3968$, so $T_{\mathrm{C}}(0.83)>0.61$ as well. The decisions agree across policies at both forecasts, although the thresholds differ.

*At 84%* in $\mathrm{C}$, $a_{\mathrm{C}}\simeq0.41323$ and $D=0.4872$, so $T_{\mathrm{C}}>0.61$ and $B_{\mathrm{C}}=0.84$ is a closed root. Comparing the two largest shares gives a loss.

Impose the closed schedule under both policies, using the closed decision at $B_{\mathrm{C}}-h/(1+r)$ for lower forecasts. This gives a continuous frequency $\pi(n)=\pi_{\mathrm{C}}(\max\{n,B_{\mathrm{C}}-h/(1+r)\})$. The pair $(0.80,0.83)$ survives, with demand frequency falling from one to zero. The imposed decisions need not be optimal elsewhere under open weights. This proves part (c) without implying that release coordinates buyers on this pair.

Isolating all roots with the method of A.7 shows that the closed equilibrium shares are $0.80$, $0.8138$ and $0.84$, and the open ones $0.7893$, $0.8205$ and $0.83$, rounded to four decimals.
\eproof

**Either share in a single pair.** Suppose $n_{\mathrm{C}}<n_{\mathrm{O}}$. Both shares lie in the overlap since $B_{\mathrm{O}}-h/(1+r)<B_{\mathrm{C}}-h/(1+r)\le n_{\mathrm{C}}<n_{\mathrm{O}}\le B_{\mathrm{O}}<B_{\mathrm{C}}$. By the endpoint signs in A.1,
$$
\begin{aligned}
n_{\mathrm{C}}<\min E_{\mathrm{O}} &\implies S_{\mathrm{O}}(n_{\mathrm{C}})>0=S_{\mathrm{C}}(n_{\mathrm{C}}),\\
n_{\mathrm{O}}>\max E_{\mathrm{C}} &\implies S_{\mathrm{O}}(n_{\mathrm{O}})=0>S_{\mathrm{C}}(n_{\mathrm{O}}).
\end{aligned}
$$
The argument of Step 1 gives $\pi_{\mathrm{O}}<\pi_{\mathrm{C}}$ at the corresponding share in each case. If decisions stay unchanged at both shares, $\min E_{\mathrm{O}}\le n_{\mathrm{C}}<n_{\mathrm{O}}\le\max E_{\mathrm{C}}$, requiring multiplicity under both policies. Neither implication uses Assumption \ref{ass:ratio}.

**Political effects.** In each pair, $R_A$ decomposes as in \eqref{eq:RA}, with
$$
\pi_{\mathrm{C}}-\pi_{\mathrm{O}}=G(T_{\mathrm{O}}-\mu)-G(T_{\mathrm{C}}-\mu).
$$
For $\delta\in[0,1]$, $R_A\ge\delta$ iff $A_{\mathrm{C}}\ge\delta$ and, if $a_{\mathrm{O}}>0$, $\pi_{\mathrm{O}}\le(A_{\mathrm{C}}-\delta)/a_{\mathrm{O}}$. The developer forgoes foreign exclusivity income $R>0$ and accepts $\tau\ge R$. Domestic transfers cancel and raising funds costs $\phi\tau$. With the tie rules the cheapest accepted payment $\tau=R$ is optimal among successful offers. Beijing releases iff $vR_A>K=(1+\phi)R$ and otherwise retains.

Write $R_A^-=A_{\mathrm{C}}^--A_{\mathrm{O}}^+$ and $R_A^+=A_{\mathrm{C}}^+-A_{\mathrm{O}}^-$. These are exactly the extrema of $R_A$. Therefore Beijing always publishes iff $vR_A^->K$, never publishes iff $vR_A^+\le K$ and its choice depends on expectations iff $vR_A^-\le K<vR_A^+$. This includes $v=0$. Actual loss relative to retention equals $R_A$ on funded pairs and zero elsewhere. For $\delta>0$, a realized loss of at least $\delta$ is guaranteed iff $R_A^-\ge\delta$ and $vR_A^->K$. Possibility uses the same two tests with $R_A^+$.

Ordinary service yields both margins and the option value $V_j$ in A.1 already deducts expected costs of failure. Thus $U_j=(m_1+m_2)n_j+V_j$. Washington strictly prefers release in all pairs iff $U_{\mathrm{O}}^->U_{\mathrm{C}}^+$ and in some pair iff $U_{\mathrm{O}}^+>U_{\mathrm{C}}^-$. These tests compare policies regardless of funding. Observing payment restricts attention to pairs with $vR_A>K$. This set need not be compact. To infer expansion, check directly that this set is nonempty and $n_{\mathrm{O}}>n_{\mathrm{C}}$ for every member. Actual expansion relative to retention is possible iff both inequalities hold in the same pair and guaranteed iff both hold in every pair.

**Sensitivity to Chinese profits.** Fix a closed equilibrium and a rule for demands. Suppose the developer forgoes $R(n_{\mathrm{C}})>0$ on publication and the change in other Chinese providers' profits is $\Delta H$ for the chosen pair. The smallest accepted offer is now $\tau=R(n_{\mathrm{C}})$. The transfer cancels in national income, leaving the developer's loss and the cost of raising funds. Relative to retention Beijing gains
$$
v(A_{\mathrm{C}}-A_{\mathrm{O}})+\Delta H-R(n_{\mathrm{C}})-\phi R(n_{\mathrm{C}}).
$$
Strict positivity is necessary and sufficient for payment. A negative $\Delta H$ can reverse the sign of a positive baseline gain. Local use need not involve a purchase from a Chinese host, so market shares alone do not determine $\Delta H$. For inference after payment, retain exactly the pairs with positive gain under the rule in question and apply the same nonempty-set test as above. For one worldwide release sum the national alignment and hosting terms and subtract $(1+\phi)$ times the developer's total forgone rent once.

### A.4. Lemma 3, Proposition 3 and Corollary 1

**Gross benefits under the three rules.** Fix $n_{\mathrm{C}}\in E_{\mathrm{C}}$. 
Under the prior rule let $n_{\mathrm{O}}^{\mathrm{P}}\in E_{\mathrm{O}}^{\pi_{\mathrm{C}}(n_{\mathrm{C}})}$ be an open share at the constant demand frequency $\pi_{\mathrm{C}}(n_{\mathrm{C}})$. Under the closed schedule let $n_{\mathrm{O}}^{\mathrm{S}}\in E_{\mathrm{O}}^\pi$ with $\pi(n)=\pi_{\mathrm{C}}(\max\{n,B_{\mathrm{C}}-h/(1+r)\})$ on $I_{\mathrm{O}}$. For each election only the decision to demand alignment is imposed. The partner chooses effort and Washington decides on exceptions optimally under open weights. Under discretion let $n_{\mathrm{O}}^{\mathrm{D}}\in E_{\mathrm{O}}$. Beijing's gross benefits from release are
$$
\begin{aligned}
b^{\mathrm{P}}(n_{\mathrm{C}},n_{\mathrm{O}}^{\mathrm{P}})&=v[A_{\mathrm{C}}(n_{\mathrm{C}})-\pi_{\mathrm{C}}(n_{\mathrm{C}})a_{\mathrm{O}}(n_{\mathrm{O}}^{\mathrm{P}})],\\
b^{\mathrm{S}}(n_{\mathrm{C}},n_{\mathrm{O}}^{\mathrm{S}})&=v[A_{\mathrm{C}}(n_{\mathrm{C}})-\pi(n_{\mathrm{O}}^{\mathrm{S}})a_{\mathrm{O}}(n_{\mathrm{O}}^{\mathrm{S}})],\\
b^{\mathrm{D}}(n_{\mathrm{C}},n_{\mathrm{O}}^{\mathrm{D}})&=v[A_{\mathrm{C}}(n_{\mathrm{C}})-A_{\mathrm{O}}(n_{\mathrm{O}}^{\mathrm{D}})].
\end{aligned}
$$
Each $n_{\mathrm{C}}$ admits all three kinds of open continuation by A.1. The quadruples $(n_{\mathrm{C}},n_{\mathrm{O}}^{\mathrm{P}},n_{\mathrm{O}}^{\mathrm{S}},n_{\mathrm{O}}^{\mathrm{D}})$ form a compact set since the residuals are continuous, including jointly in $n_{\mathrm{C}},n_{\mathrm{O}}^{\mathrm{P}}$ under the prior rule. Holding $n_{\mathrm{C}}$ fixed, the three open shares can be chosen independently. Beijing retains in a tie.

For either imposed rule $\sigma\in\{\mathrm{P},\mathrm{S}\}$, discretion induces release otherwise withheld iff $b^\sigma\le K<b^{\mathrm{D}}$. For reversal against both rules replace $b^\sigma$ by $b^*=\max\{b^{\mathrm{P}},b^{\mathrm{S}}\}$. Thus reversal against both is guaranteed iff $\max b^*\le K<\min b^{\mathrm{D}}$ over feasible quadruples. It is possible iff at some common $n_{\mathrm{C}}$,
$$
\max\{\min_{n_{\mathrm{O}}^{\mathrm{P}}} b^{\mathrm{P}}(n_{\mathrm{C}},n_{\mathrm{O}}^{\mathrm{P}}),\min_{n_{\mathrm{O}}^{\mathrm{S}}} b^{\mathrm{S}}(n_{\mathrm{C}},n_{\mathrm{O}}^{\mathrm{S}})\}\le K<\max_{n_{\mathrm{O}}^{\mathrm{D}}} b^{\mathrm{D}}(n_{\mathrm{C}},n_{\mathrm{O}}^{\mathrm{D}}).
$$
Dropping either term inside the maximum gives the corresponding test for one imposed rule.

\bproof{Proof of Lemma \ref{lem:closed}}

*Step 1, concessions and thresholds.* Since $\Pr(Z>m_2n)=1$, $p=1$ and $D(n)=m_2n$. On $I_j$ the loss $\mathcal L_j(n)$ is positive and increasing, and $\mathcal L_{\mathrm{O}}(n)\le\mathcal L_{\mathrm{O}}(B_{\mathrm{O}})<\mathcal L_{\mathrm{C}}(B_{\mathrm{C}})=B_{\mathrm{C}}(B_{\mathrm{C}}/2+h)<c$. Hence $0<a_j=\mathcal L_j/c<1$. Writing $\ell_j(n)=B_j+h-n/2$, so that $\mathcal L_j=n\ell_j$,
$$
T_j=\frac{D}{a_j}-D=m_2\left[\frac{c}{\ell_j(n)}-n\right],\qquad
T_j'(n)=m_2\left[\frac{c}{2\ell_j(n)^2}-1\right].
$$
Since $\ell_j(n)\ge B_j/2+h\ge B_{\mathrm{O}}/2+h$ and $c<2(B_{\mathrm{O}}/2+h)^2$, both thresholds decrease.

*Step 2, mandatory shares.* The ratio $(1-p)/n$ is identically zero, so Proposition \ref{prop:frequency} gives a unique share $n_j^{\mathrm{all}}$ under mandatory demands, with $n_{\mathrm{O}}^{\mathrm{all}}<n_{\mathrm{C}}^{\mathrm{all}}$. By A.1 the mandatory residual is strictly positive below $n_j^{\mathrm{all}}$.

*Step 3, closed weights.* Washington's frequency is at most one, so the discretionary residual is at least the mandatory one and no share below $n_{\mathrm{C}}^{\mathrm{all}}$ solves. For $n\ge n_{\mathrm{C}}^{\mathrm{all}}$ in $I_{\mathrm{C}}$ one has $n\ge\max\{n_{\mathrm{O}}^{\mathrm{all}},B_{\mathrm{C}}-h/(1+r)\}$, so by Step 1 and condition (i), $T_{\mathrm{C}}(n)\le\mu-e$. Every administration demands alignment, since $G$ is continuous and the event $\beta\le T_{\mathrm{C}}(n)$ has probability zero. The residual is then the mandatory one. The unique closed share is $n_{\mathrm{C}}^{\mathrm{all}}$.

*Step 4, open weights under discretion.* For $n\in I_{\mathrm{O}}$, $T_{\mathrm{O}}(n)\ge T_{\mathrm{O}}(B_{\mathrm{O}})\ge\mu+e$ by Step 1 and condition (i). No administration demands alignment, the residual is $B_{\mathrm{O}}-n$, and the unique share is $B_{\mathrm{O}}$.

*Step 5, open weights under the imposed rules.* The prior rule imposes the closed frequency at $n_{\mathrm{C}}^{\mathrm{all}}$, which is one, so its unique share is $n_{\mathrm{O}}^{\mathrm{all}}$. The closed schedule imposes $\pi_{\mathrm{C}}(\max\{n,B_{\mathrm{C}}-h/(1+r)\})$. Below $n_{\mathrm{O}}^{\mathrm{all}}$ its residual is at least the mandatory one and hence positive. For $n\ge n_{\mathrm{O}}^{\mathrm{all}}$ the argument of $\pi_{\mathrm{C}}$ is at least $\max\{n_{\mathrm{O}}^{\mathrm{all}},B_{\mathrm{C}}-h/(1+r)\}$, so by condition (i) the frequency is one. The unique share is $n_{\mathrm{O}}^{\mathrm{all}}$.

*Step 6, the six comparisons.* The closed concession is $A_{\mathrm{C}}=\alpha_{\mathrm{C}}$. Both imposed rules give $A^{\mathrm{P}}=A^{\mathrm{S}}=\alpha_{\mathrm{O}}$, and discretion gives $A^{\mathrm{D}}=0$. Condition (iii) therefore gives $v(\alpha_{\mathrm{C}}-\alpha_{\mathrm{O}})<K<v\alpha_{\mathrm{C}}$, which yields comparisons (i), (ii) and (iii). Condition (ii) gives comparison (iv). Alignment falls from $\alpha_{\mathrm{C}}>0$ to zero, which is comparison (v). Finally $V_{\mathrm{O}}=0$, and since $\beta\ge\mu-e\ge T_{\mathrm{C}}(n_{\mathrm{C}}^{\mathrm{all}})$ and $\beta$ has mean $\mu$, $V_{\mathrm{C}}=\alpha_{\mathrm{C}}[\mu-T_{\mathrm{C}}(n_{\mathrm{C}}^{\mathrm{all}})]$. Condition (iv) then gives $U_{\mathrm{O}}-U_{\mathrm{C}}>0$, which is comparison (vi).
\eproof

**An instance of Lemma 3.** Take the schedule market, $(h,B_{\mathrm{C}},B_{\mathrm{O}},c)=(0.265,0.55,0.52,0.42375)$, $r=0.10$, $Z=2$, $m_1=m_2=1$, $(v,R,\phi)=(0.30,0.10,0.20)$, with $\mu=0.27$ and $e=0.004$. The bounds on $c$ read $0.297<0.42375<0.55125$. At $n=1/2$ one has $a_{\mathrm{C}}=2/3$ and $0.55-0.265f_r(1/3)=1/2$, so $n_{\mathrm{C}}^{\mathrm{all}}=1/2$, $\alpha_{\mathrm{C}}=2/3$ and $T_{\mathrm{C}}(1/2)=0.25$. The mandatory open residual is positive at $0.457$ and negative at $0.459$, so $0.457<n_{\mathrm{O}}^{\mathrm{all}}<0.459$ and $0.600<\alpha_{\mathrm{O}}<0.602$. Condition (i) holds since $n_{\mathrm{O}}^{\mathrm{all}}>B_{\mathrm{C}}-h/(1+r)$, $T_{\mathrm{C}}(0.457)<0.2656<0.266$, and $T_{\mathrm{O}}(B_{\mathrm{O}})>0.287>0.274$. Condition (ii) is $0.50<0.52$. Condition (iii) holds since $\alpha_{\mathrm{C}}-\alpha_{\mathrm{O}}<0.067<0.40<\alpha_{\mathrm{C}}$. Condition (iv) is $0.04>(2/3)(0.02)$.

\bproof{Proof of Proposition \ref{prop:reversal}}

The proof has four parts. I construct a market where release eliminates demands under discretion (part 1). I bound the concession that survives when demands are imposed, including when they respond to sales along the closed schedule (part 2). I then allow all primitives to vary and check every admissible continuation (part 3). Finally I extend the construction to every finite buyer discount rate (part 4).

**Part 1. Construction and discretion.** 
For the illustration set $r=0.10$, $Z=2$ almost surely, $m_1=m_2=1$ and
$$
\begin{gathered}
(h,B_{\mathrm{C}},B_{\mathrm{O}},c)=(0.265,0.55,0.52,0.42375),\qquad
\mu=0.27,\quad \varepsilon\sim U[-0.01,0.01],\\
(v,R,\phi)=(0.30,0.10,0.20).
\end{gathered}
$$
Thus $K/v=0.40$. Each failure ends in suspension since $m_2n<2$. Hence $p=1$, $D=n$ and $(1-p)/n=0$. Proposition \ref{prop:frequency} gives a unique share $n_j^{\mathrm{all}}$ under mandatory demands in each policy. Write $\alpha_j=a_j(n_j^{\mathrm{all}})$. On each feasible interval,
$$
0<\mathcal L_j(n)\le\mathcal L_{\mathrm{C}}(B_{\mathrm{C}})=0.297<c,\qquad
a_j(n)=\mathcal L_j(n)/c,\qquad T_j(n)=\frac{c}{B_j+h-n/2}-n .
$$
Both thresholds decrease strictly because $B_j+h-n/2\ge0.525$ and $c<2(0.525)^2$.

At $n=1/2$ in $\mathrm{C}$, the partner stands to lose $0.2825$ and concedes $2/3$ if pressed. The resulting risk of $1/3$ reproduces the forecast since $0.55-0.265f_r(1/3)=0.50$. Thus $n_{\mathrm{C}}^{\mathrm{all}}=1/2$, $\alpha_{\mathrm{C}}=2/3$ and $T_{\mathrm{C}}(n_{\mathrm{C}}^{\mathrm{all}})=1/4$.

*Discretion.* Below $n_{\mathrm{C}}^{\mathrm{all}}$ the residual under mandatory demands is strictly positive by A.1. Discretion can only reduce risk at a given share, so no lower share solves. At and above $n_{\mathrm{C}}^{\mathrm{all}}$, $T_{\mathrm{C}}(n)\le0.25<0.26=\min\beta$. Every administration demands alignment and the only solution is $n_{\mathrm{C}}^{\mathrm{all}}$. In $\mathrm{O}$, even the lowest threshold satisfies
$$
T_{\mathrm{O}}(B_{\mathrm{O}})=0.42375/0.525-0.52>0.28=\max\beta .
$$
No administration demands alignment. The unique open share is $n_{\mathrm{O}}^{\mathrm{D}}=B_{\mathrm{O}}=0.52$.

**Part 2. The imposed rules and American preferences.** 
*The prior rule.* Every administration demands at $n_{\mathrm{C}}=1/2$, so $n_{\mathrm{O}}^{\mathrm{P}}=n_{\mathrm{O}}^{\mathrm{all}}$. Since $a_{\mathrm{O}}(0.44)=0.44(0.785-0.22)/0.42375>0.58$, the mandatory residual there exceeds $0.08-0.265f_r(0.42)>0$. Thus $n_{\mathrm{O}}^{\mathrm{all}}>0.44$ and $2/3-\alpha_{\mathrm{O}}<0.09<0.40<2/3$. Beijing strictly prefers retention under the prior rule and release under discretion. In general, under complete deterrence with unique mandatory shares and $v>0$, the interval of positive costs giving this strict reversal against the prior rule has width $v\min\{\alpha_{\mathrm{C}},\alpha_{\mathrm{O}}\}$.

*The closed schedule.* Since $T_{\mathrm{C}}$ falls, $\pi$ is nondecreasing. Each solution satisfies $n_{\mathrm{O}}^{\mathrm{S}}=N(B_{\mathrm{O}},\pi(n_{\mathrm{O}}^{\mathrm{S}}))$. Proposition \ref{prop:frequency} makes the right side nonincreasing, so the solution is unique. For $0.466\le n\le0.467$ the relevant functions are
$$
\pi(n)=\frac{0.28+n-0.42375/(0.815-n/2)}{0.02},\qquad a_{\mathrm{O}}(n)=\frac{n(0.785-n/2)}{0.42375}.
$$
Both increase on this interval. At $0.466$, $\pi<0.90$ and $a_{\mathrm{O}}>0.607$, so the implied risk satisfies
$$
\pi Q_{\mathrm{O}}<0.90(0.393)<\frac{2.1(0.52-0.466)}{0.265+0.52-0.466}.
$$
The right side is the risk required to reproduce the forecast. At $0.467$, $\pi>0.91$ and $a_{\mathrm{O}}<0.61$, giving
$$
\pi Q_{\mathrm{O}}>0.91(0.39)>
\frac{2.1(0.52-0.467)}{0.265+0.52-0.467}.
$$
Thus the residual changes from positive to negative. Since $\pi(0.466)>0.89$ and $\pi(0.467)<0.92$, at the root $0.466<n_{\mathrm{O}}^{\mathrm{S}}<0.467$ one has
$$
0.48<0.89(0.60)<\pi(n_{\mathrm{O}}^{\mathrm{S}})a_{\mathrm{O}}(n_{\mathrm{O}}^{\mathrm{S}})<0.92(0.61).
$$
Beijing can prevent less than $2/3-0.48<0.40=K/v$. It strictly prefers retention even when Washington can adjust its decision to sales.

*American preferences.* Under discretion the American share rises by two percentage points and expected alignment falls from $2/3$ to zero. Under complete deterrence $V_{\mathrm{O}}=0$ and $V_{\mathrm{C}}=\alpha_{\mathrm{C}}[\mu-T_{\mathrm{C}}(n_{\mathrm{C}}^{\mathrm{all}})]$ because the closed demand is made with probability one. Washington gains
$$
U_{\mathrm{O}}-U_{\mathrm{C}}=2(0.52-0.50)-\tfrac23(0.27-0.25)=\tfrac{2}{75}>0 .
$$

**Part 3. An open set of primitives.** 
The five margins
$$
K-b^{\mathrm{P}},\quad K-b^{\mathrm{S}},\quad b^{\mathrm{D}}-K,\quad n_{\mathrm{O}}^{\mathrm{D}}-n_{\mathrm{C}},\quad U_{\mathrm{O}}(n_{\mathrm{O}}^{\mathrm{D}})-U_{\mathrm{C}}(n_{\mathrm{C}})
$$
are strictly positive at every constructed quadruple. The third implies $A_{\mathrm{C}}(n_{\mathrm{C}})>A_{\mathrm{O}}(n_{\mathrm{O}}^{\mathrm{D}})$ since $K,v>0$. Suppose arbitrarily small perturbations admitted a quadruple violating one of these tests. Take a sequence tending to the construction and a subsequence with the same nonpositive margin and quadruples converging in $[0,1]^4$. The limiting shares belong to their limiting feasible intervals.

Use the ordinary topology for scalar parameters. Within the admissible laws allow weak convergence of both shocks, with convergence of the first absolute moment of the electoral shock. At the construction no relevant $m_2n$ is an atom of $Z$. Thus $p$ converges even at moving cutoffs, and $D$ converges because the truncated costs are bounded locally and Lipschitz in the cutoff. Since $p>0$ and $0<a_j<1$ at the limit, the thresholds converge. Continuity of the limiting electoral distribution gives convergence of demand probabilities.

For each perturbation the schedule is that economy's closed schedule. Its argument $\max\{n_{\mathrm{O}}^{\mathrm{S}},B_{\mathrm{C}}-h/(1+r)\}$ converges to the corresponding limiting argument, so $\pi(n_{\mathrm{O}}^{\mathrm{S}})$ converges as well. All four residuals therefore converge, including the one imposing $\pi_{\mathrm{C}}(n_{\mathrm{C}})$ at $n_{\mathrm{O}}^{\mathrm{P}}$. The limiting quadruple is admissible. The option values converge by truncation and uniform integrability of $\beta$, which bounds the positive part.

The same margin would be nonpositive at a limiting quadruple, a contradiction. Hence all six comparisons hold on a relatively open neighborhood, even if new equilibria appear. Neither complete deterrence nor uniqueness need persist. At the example the mandatory open root exceeds $0.44>B_{\mathrm{C}}-h/(1+r)$. Strict positivity of the mandatory residual below the closed interval persists locally by compactness. Thus how the schedule is extended there does not affect the example.

**Part 4. Any finite discount rate.** Keep $B_{\mathrm{C}},h,c,Z$ and the margins as above. These markets vary with the rate, as the bound in A.2 requires.

*(4a) The closed share.* For each $r$ put $t=B_{\mathrm{C}}-n_{\mathrm{C}}^{\mathrm{all}}>0$, $B_{\mathrm{O}}=B_{\mathrm{C}}-0.6t$ and draw $\beta$ uniformly on $[T_{\mathrm{C}}(n_{\mathrm{C}}^{\mathrm{all}})+0.2t,T_{\mathrm{C}}(n_{\mathrm{C}}^{\mathrm{all}})+0.6t]$. If $0.49$ is feasible in $\mathrm{C}$, the mandatory residual there is positive at rate zero and increases with the rate. Otherwise even the lowest feasible share exceeds $0.49$. Thus $t<0.06$ and $B_{\mathrm{O}}>0.514$.

*(4b) Thresholds.* Both thresholds still fall since $c<2(0.514/2+h)^2$.

*(4c) Discretion and Washington.* Since $T_{\mathrm{O}}(B_{\mathrm{O}})-T_{\mathrm{C}}(n_{\mathrm{C}}^{\mathrm{all}})=t[0.8c/((0.54-0.3t)(0.54+0.5t))-0.4]\ge t[0.8c/(0.54\cdot0.57)-0.4]>0.6t$, the argument of part 1 gives unique discretionary shares $n_{\mathrm{C}}^{\mathrm{all}},B_{\mathrm{O}}$. Washington gains $(0.8-0.4\alpha_{\mathrm{C}})t>0$.

*(4d) Imposed rules.* Expected open alignment is positive under both imposed rules. Under the schedule a zero would require $n_{\mathrm{O}}^{\mathrm{S}}=B_{\mathrm{O}}>n_{\mathrm{C}}^{\mathrm{all}}$, where all demand. Compactness therefore gives a positive minimum across the imposed continuations.

*(4e) Payment.* Choose $K/v$ strictly below $\alpha_{\mathrm{C}}$ and above both zero and the largest reduction under either imposed rule. The openness argument of part 3 applies at this rate.
\eproof

**Why the two restrictions differ.** Change only $R$ to $0.0225$, so $K/v=0.09$. Forecasts are unchanged. Under the prior rule $2/3-\alpha_{\mathrm{O}}<0.09$, whereas under the closed schedule $2/3-0.92(0.61)>0.09$. Beijing then pays under the closed schedule as well as under discretion.

\bproof{Proof of Corollary \ref{cor:countries}}
With additive payoffs and unrestricted country decisions, optimization separates for every common election draw. Each partner faces only its local decisions and the forecasts are combinable across markets. For positive buyer weights summing to one (here $1/J$), guaranteed strict expansion given release is therefore equivalent to
$$
\sum_i\omega_i n_{\mathrm{O},i}^->\sum_i\omega_i n_{\mathrm{C},i}^+.
$$
Possibility reverses the superscripts, keeping the inequality direction. The extrema are simultaneously attainable. Guaranteed actual expansion additionally requires $v\sum_i R_{A,i}^->K$. Washington compares the sum of its national payoff changes to zero. For each rule $\sigma\in\{\mathrm{P},\mathrm{S},\mathrm{D}\}$, sum $b_i^\sigma$ across countries using the same closed vector throughout. Apply the financing tests to these sums, counting $K$ once. For reversal against both rules, take the larger of the two sums under the imposed rules.

Under Proposition \ref{prop:frequency} each fixed closed vector implies strictly lower prior shares in every market. A worldwide gain under discretion therefore requires a national sign reversal and a strict drop in demand frequency there, for any discretionary pair of vectors. This compares shares given release. Even without the ratio restriction, a positive weighted sum of $n_{\mathrm{O},i}^- - n_{\mathrm{C},i}^+$ requires at least one strictly positive term.

Without the ratio restriction, fix a closed vector and let $\lambda_i=\pi_{\mathrm{C},i}(n_{\mathrm{C},i})$. Since $n_{\mathrm{C},i}$ solves the constant-frequency problem at $\lambda_i$, A.2 puts the smallest open solution strictly below $n_{\mathrm{C},i}$. If it is unique in each country, all lose customers under the prior rule. A worldwide gain under discretion then reverses the sign somewhere. In any gaining country $n_{\mathrm{O},i}>n_{\mathrm{C},i}$ lies above the unique prior root. Continuity and the right endpoint sign imply $S_{\mathrm{O},i}^{\lambda_i}(n_{\mathrm{O},i})<0=S_{\mathrm{O},i}(n_{\mathrm{O},i})$. Since the residual weakly decreases in demand frequency, $\pi_{\mathrm{O},i}(n_{\mathrm{O},i})<\lambda_i$. With multiple prior roots, A.2's funded example can be repeated across countries to give a worldwide gain with no drop in frequency or change of rule.

For given continuations, the reversal from retention under the prior rule to payment under discretion and Washington's preference under discretion have the respective tests
$$
\begin{aligned}
v\sum_i(A_{\mathrm{C},i}-A_i^{\mathrm{P}})&\le K<v\sum_i(A_{\mathrm{C},i}-A_i^{\mathrm{D}}),\\
(m_1+m_2)\sum_i(n_{\mathrm{O},i}-n_{\mathrm{C},i})&>\sum_i(V_{\mathrm{C},i}-V_{\mathrm{O},i}).
\end{aligned}
$$
The first applies the bilateral payment rule to the sum of benefits. The second sums $U_{\mathrm{O},i}-U_{\mathrm{C},i}$ from A.3. Equal country masses give each national term the same weight.

For opposite national effects, add a second country to the construction in Proposition \ref{prop:reversal} with $\mu_2=0.02$ and the same election. There $\beta_2\le0.03$. Both thresholds decrease to minima above $0.03$, since $T_{\mathrm{C}}(B_{\mathrm{C}})=0.42375/0.54-0.55>0.03$ and $T_{\mathrm{O}}(B_{\mathrm{O}})>0.28$. Ordinary service prevails. The American share falls from $0.55$ to $0.52$ while it rises from $0.50$ to $0.52$ in the first country. The second contributes zero alignment under either policy, so Beijing still pays for release under discretion. For the family at any finite rate, keep $\mu_2=0.02$. The common shock has magnitude at most $0.2t<0.012$, so neither threshold is reached. The two share changes are $0.4t$ and $-0.6t$.

\eproof

**How much margin compression can the two governments tolerate?** Keep closed terms fixed. After release let US margins be $m_t-\kappa_t>0$ on dates $t=1,2$, with $\kappa_t\ge0$. Let $B$ denote the revised $B_{\mathrm{O}}$, common to both dates, with $h<B<B_{\mathrm{C}}$. Use the same terms under all three rules. For example, a price cut of $\kappa$ on each date at unchanged unit costs gives $\kappa_1=\kappa_2=\kappa$ and $B=B_{\mathrm{O}}+\kappa$.

Write $s=(\kappa_1,\kappa_2,B)$ and $s_0=(0,0,B_{\mathrm{O}})$. At each $s$, use $(m_2-\kappa_2)n$ for open exceptions and $B$ for the partner's loss and buyers' choices. Keep the continuity assumption on $p$. At fixed $n$, raising $B$ increases $\mathcal L_{\mathrm{O}}$ by $n$ times the increase in $B$. Together with A.2 this weakly raises $a_{\mathrm{O}}$ and weakly lowers $T_{\mathrm{O}}$. Since both $p$ and $a_{\mathrm{O}}$ can rise, $p(1-a_{\mathrm{O}})$ need not fall. Recompute all open roots, imposing only the demand decision under $\mathrm{P}$ and $\mathrm{S}$.

Let $L(s)=\max b^*$ and $H(s)=\min b^{\mathrm{D}}$ over the resulting quadruples. Beijing's strict reversal holds for all quadruples exactly when
$$
L(s)-L(s_0)<K-L(s_0),\qquad H(s_0)-H(s)<H(s_0)-K .
$$
Indeed these inequalities rearrange to $L(s)<K<H(s)$. The first bounds the increase in the largest benefit under either imposed rule. The second bounds the loss in the smallest benefit under discretion. At equality on the left Beijing still retains in the binding comparison but loses its strict preference.

For each discretionary pair, Washington loses $(\kappa_1+\kappa_2)n_{\mathrm{O}}$ relative to valuing the new customer base at the old margins, holding the new option value fixed. Subtracting $U_{\mathrm{C}}$ and dividing by $n_{\mathrm{O}}>0$ gives the exact condition for a strict preference across all pairs,
$$
\kappa_1+\kappa_2 <
\min_{n_{\mathrm{C}},n_{\mathrm{O}}}\frac{(m_1+m_2)(n_{\mathrm{O}}-n_{\mathrm{C}})+V_{\mathrm{O}}-V_{\mathrm{C}}}{n_{\mathrm{O}}}.
$$
Here $n_{\mathrm{O}}$ and $V_{\mathrm{O}}$ incorporate the new terms. For all of Proposition \ref{prop:reversal} also check $\min E_{\mathrm{O}}>\max E_{\mathrm{C}}$. Lower alignment follows from $H(s)>K$. For worldwide release sum benefits by rule before taking extrema and count $K$ once. For common cuts sum the numerator and denominator separately across countries before minimizing over vectors.

In the construction $A_{\mathrm{C}}-K/v=2/3-2/5=4/15$. Thus both imposed rules must keep expected alignment strictly above $4/15$ at every root and discretion must keep it strictly below. With only a first-period cost increase, roots and option values stay fixed, so Washington's ceiling is $(2/75)/0.52=2/39$. For the equal price cut $0\le \kappa<0.03$, $p=1$ still holds and $T_{\mathrm{O}}$ still decreases since its derivative is $(1-\kappa)[c/(2(B+h-n/2)^2)-1]<0$. Hence all administrations forgo demands at every open forecast exactly when
$$
(1-\kappa)\left[\frac{0.42375}{0.525+\kappa/2}-0.52-\kappa\right]\ge 0.28.
$$
Substitute $n=B$ in $T_{\mathrm{O}}$ and compare with $\max\beta$. This bound tests complete deterrence. The financing test allows demands as long as expected alignment stays below $4/15$ under discretion and above it under both imposed rules.

### A.5. Political stakes and the equilibrium shares

\bproof{Proof of Remark \ref{rem:order}}
Raising $\mu$ weakly increases $\pi_j$ at every forecast, so the residual weakly decreases. It is nonpositive at the old smallest root and remains nonnegative at the left endpoint. Thus the new smallest root is weakly lower. Above the old largest root the residual was already strictly negative and stays so. The largest root also weakly falls. At a unique interior root where $S$ is continuously differentiable nearby and $S_n\ne0$, the crossing implies $S_n<0$ and the local branch satisfies $dn/d\mu=-S_\mu/S_n$. Neither argument orders arbitrary roots.
\eproof

**Finding all shares.** Suppose for the rest of this subsection that there is a unique share $n_j^{\mathrm{all}}$ under mandatory demands under each policy, that $p>0$ and $0<a_j<1$ on $I_j$, and that $G$ is continuous and strictly increasing on its support $[-e,e]$, with $\mu\ge e>0$. Write $\alpha_j=a_j(n_j^{\mathrm{all}})$ for effort at that share. Assumption \ref{ass:ratio} suffices for uniqueness under mandatory demands. At a share $n\in[n_j^{\mathrm{all}},B_j]$, Washington's incentives produce the demand frequency $\pi_j(n;\mu)$. Define the frequency that buyers need in order to confirm $n$ and the corresponding mean valuation by
\begin{equation}\label{eq:required}
\pi_j^{\mathrm{req}}(n)=\frac{(2+r)(B_j-n)}{(h+B_j-n)Q_j(n)},\qquad
M_j(n)=T_j(n)-G^{-1}(1-\pi_j^{\mathrm{req}}(n)),
\end{equation}
using the support endpoints for the extreme quantiles.

\begin{appproposition}[All equilibrium shares]\label{prop:roots}
Under the assumptions of the preceding paragraph, let $\mu_j^{\mathrm{all}}=T_j(n_j^{\mathrm{all}})+e$ and $\mu_j^{\mathrm{none}}=T_j(B_j)-e$.
\begin{enumerate}
\item[(a)] The set $E_j(\mu)$ is the union of the qualifying rows of
\[
\begin{array}{ll}
n_j^{\mathrm{all}} & \text{if }\mu\ge \mu_j^{\mathrm{all}},\\
B_j & \text{if }\mu\le \mu_j^{\mathrm{none}},\\
n\in(n_j^{\mathrm{all}},B_j)&\text{whenever }M_j(n)=\mu .
\end{array}
\]
\item[(b)] At least one pair has $\pi_{\mathrm{C}}=1$ and $\pi_{\mathrm{O}}=0$ exactly when $\mu_{\mathrm{C}}^{\mathrm{all}}\le\mu\le \mu_{\mathrm{O}}^{\mathrm{none}}$. Every pair does so if and only if this condition holds and
\[
M_{\mathrm{C}}(n)<\mu\quad\text{on }(n_{\mathrm{C}}^{\mathrm{all}},B_{\mathrm{C}}],\qquad
M_{\mathrm{O}}(n)>\mu\quad\text{on }[n_{\mathrm{O}}^{\mathrm{all}},B_{\mathrm{O}}).
\]
Thus $\max M_{\mathrm{C}}<\mu<\min M_{\mathrm{O}}$ suffices. Equality at the maximum is allowed only if $n_{\mathrm{C}}^{\mathrm{all}}$ alone attains it, and at the minimum only if $B_{\mathrm{O}}$ alone attains it.
\end{enumerate}
\end{appproposition}

The labels *all* and *none* refer to how often Washington demands alignment at each endpoint, regardless of the order of the two means. Indifference at a support endpoint has probability zero.

\bproof{Proof of Proposition \ref{prop:roots}}

*Step 1, part (a).* 
Suppress $j$. Since $0<Q<1$ on $I$, the unique mandatory share satisfies $B-h/(1+r)<n^{\mathrm{all}}<B$. Below $n^{\mathrm{all}}$ the mandatory residual is positive, hence so is the discretionary residual. For $n\in[n^{\mathrm{all}},B]$ the risk required by buyers is $(2+r)(B-n)/(h+B-n)$. Divide by $Q(n)$ to obtain the required frequency in \eqref{eq:required},
$$
\pi^{\mathrm{req}}(n)=\frac{(2+r)(B-n)}{(h+B-n)Q(n)}.
$$
At $n^{\mathrm{all}}$, $\pi^{\mathrm{req}}=1$. Above $n^{\mathrm{all}}$ the mandatory residual is negative, so required risk is below $Q$. Thus $0<\pi^{\mathrm{req}}<1$ in the interior and $\pi^{\mathrm{req}}(B)=0$. In the interior $\pi=\pi^{\mathrm{req}}$ iff $\mu=M(n)=T(n)-G^{-1}(1-\pi^{\mathrm{req}}(n))$. Using the support endpoints for the extreme quantiles extends $M$ continuously to $\mu^{\mathrm{all}}=M(n^{\mathrm{all}})=T(n^{\mathrm{all}})+e$ and $\mu^{\mathrm{none}}=M(B)=T(B)-e$. At $n^{\mathrm{all}}$ every $\mu\ge \mu^{\mathrm{all}}$ gives the required probability one. At $B$ every $\mu\le \mu^{\mathrm{none}}$ gives zero. These conditions are necessary too, since $G$ increases strictly on its support.

Count the qualifying endpoints and all distinct interior intersections. If $M$ strictly increases there are two roots at $\mu^{\mathrm{all}},\mu^{\mathrm{none}}$, three between and one elsewhere. If it strictly decreases there is one root everywhere, interior for $\mu^{\mathrm{none}}<\mu<\mu^{\mathrm{all}}$. In the main market $\mu_{\mathrm{O}}^{\mathrm{all}}<\mu_{\mathrm{O}}^{\mathrm{none}}$. For any $\mu_1<\mu_2$ between them both $n_{\mathrm{O}}^{\mathrm{all}}$ and $B_{\mathrm{O}}$ solve at both means. Comparing $n_{\mathrm{O}}^{\mathrm{all}}$ at the lower mean with $B_{\mathrm{O}}$ at the higher gives the increase allowed by part (a).

*Step 2, part (b).* 
A pair with certain demands in $\mathrm{C}$ and none in $\mathrm{O}$ exists iff $\mu_{\mathrm{C}}^{\mathrm{all}}\le\mu\le \mu_{\mathrm{O}}^{\mathrm{none}}$. Only that pair survives throughout
$$
\max M_{\mathrm{C}}<\mu<\min M_{\mathrm{O}}.
$$
Unique complete deterrence requires the corresponding weak inequalities. Indeed $n_{\mathrm{C}}^{\mathrm{all}}$ alone requires $\mu\ge \mu_{\mathrm{C}}^{\mathrm{all}}$, $\mu>\mu_{\mathrm{C}}^{\mathrm{none}}$ and no interior intersection, so by continuity $M_{\mathrm{C}}(n)<\mu$ for all $n>n_{\mathrm{C}}^{\mathrm{all}}$ in its domain. Symmetrically $B_{\mathrm{O}}$ alone requires $\mu\le \mu_{\mathrm{O}}^{\mathrm{none}}$ and $M_{\mathrm{O}}(n)>\mu$ for all $n<B_{\mathrm{O}}$. At equality with the maximum only $n_{\mathrm{C}}^{\mathrm{all}}$ may attain it, and at equality with the minimum only $B_{\mathrm{O}}$ may attain it. These rules allow a singleton. Always intersect with $\mu\ge e$.
\eproof

**Influence under complete deterrence.** In such a pair $R_A=\alpha_{\mathrm{C}}=a_{\mathrm{C}}(n_{\mathrm{C}}^{\mathrm{all}})$, so for $\delta\in(0,1]$ the target is met iff $p(n_{\mathrm{C}}^{\mathrm{all}})\mathcal L_{\mathrm{C}}(n_{\mathrm{C}}^{\mathrm{all}})\ge c\delta$. It is realized if in addition $v\alpha_{\mathrm{C}}>K$. Washington has $V_{\mathrm{O}}=0$ and $V_{\mathrm{C}}=\alpha_{\mathrm{C}}[\mu-T_{\mathrm{C}}(n_{\mathrm{C}}^{\mathrm{all}})]$, so solving \eqref{eq:wash-pref} for $\mu$ shows that it prefers release below
$$
\mu^*=T_{\mathrm{C}}(n_{\mathrm{C}}^{\mathrm{all}})+(m_1+m_2)(B_{\mathrm{O}}-n_{\mathrm{C}}^{\mathrm{all}})/\alpha_{\mathrm{C}}
$$
and opposes it above for that pattern. The first margin affects preferences before the election but only the second enters enforcement.

At every closed root $A_{\mathrm{C}}=J_{\mathrm{C}}(n_{\mathrm{C}})$ with $J_{\mathrm{C}}(n)=\pi_{\mathrm{C}}^{\mathrm{req}}(n)a_{\mathrm{C}}(n)$ on $[n_{\mathrm{C}}^{\mathrm{all}},B_{\mathrm{C}}]$. If $J_{\mathrm{C}}$ is maximized at $n_{\mathrm{C}}^{\mathrm{all}}$, then $R_A\le\alpha_{\mathrm{C}}$ in all pairs. A sufficient condition is nonincreasing $p\mathcal L_{\mathrm{C}}$ there since $\pi_{\mathrm{C}}^{\mathrm{req}}\le1$. If there exists a complete deterrence pair at some admissible mean, this upper bound is attained. Over all means and pairs a realized reduction of at least $\delta>0$ is then possible iff $\alpha_{\mathrm{C}}\ge\delta$ and $v\alpha_{\mathrm{C}}>K$. This need not guarantee that loss at that mean.

In the main market $J_{\mathrm{C}}$ attains its maximum at $n_{\mathrm{C}}^{\mathrm{all}}$ (A.7). Washington can then lose at most $\alpha_{\mathrm{C}}$ units of alignment. Any pair with complete deterrence attains that bound, and other pairs need not.

**A test at one forecast under uniqueness.** With a unique open share, one can test for a gain at the original customer share. For any closed equilibrium $n_{\mathrm{C}}$, expansion is equivalent to
\begin{equation}\label{eq:local}
n_{\mathrm{C}}<B_{\mathrm{O}},\qquad q_{\mathrm{O}}(n_{\mathrm{C}})<\frac{(2+r)(B_{\mathrm{O}}-n_{\mathrm{C}})}{h+B_{\mathrm{O}}-n_{\mathrm{C}}}.
\end{equation}
The first condition asks whether perfectly secure access could win enough buyers. The second asks whether the risk at the original share is low enough to attract them. The test requires $\pi_{\mathrm{O}}(n_{\mathrm{C}})<\pi_{\mathrm{C}}(n_{\mathrm{C}})$ at a single share. Proposition \ref{prop:frequency} compares $\pi_{\mathrm{O}}(n_{\mathrm{O}})$ and $\pi_{\mathrm{C}}(n_{\mathrm{C}})$ at the two actual shares. With several open equilibria, the latter comparison can hold even when the former fails.

\bproof{Proof of the test in \eqref{eq:local}}
Fix any closed root $n=n_{\mathrm{C}}$. If $\mathrm{O}$ has a unique root, then $n_{\mathrm{O}}>n$ iff $n<B_{\mathrm{O}}$ and $S_{\mathrm{O}}(n)>0$, by the sign property on $I_{\mathrm{O}}$ and $n>B_{\mathrm{O}}-h/(1+r)$. Equivalently the second test is $q_{\mathrm{O}}(n)<(2+r)(B_{\mathrm{O}}-n)/(h+B_{\mathrm{O}}-n)$. For a gain of at least $z>0$, replace $n$ in these tests by $n+z$ and allow equality. Because $Q_{\mathrm{O}}(n)\ge Q_{\mathrm{C}}(n)$ on the overlap, the strict test requires $\pi_{\mathrm{O}}(n)<\pi_{\mathrm{C}}(n)$. Guaranteed expansion across all pairs also gives the strict test at every closed root by A.3, even with many open roots.
\eproof

**Electoral mass.** *Required risk reduction.* Fix $n=n_{\mathrm{C}}$ passing the strict local test. Write $k=2+r$, $q=q_{\mathrm{C}}$, $t=B_{\mathrm{C}}-n$ and suppress the common argument $n$ throughout. Since $n<B_{\mathrm{O}}$, $t>d$. Subtract the maximum risk compatible with keeping the original share from $q=kt/(h+t)$ to obtain
$$
q-q_{\mathrm{O}}>\frac{kt}{h+t}-\frac{k(t-d)}{h+t-d}
=\frac{khd}{(h+t)(h+t-d)}.
$$

*Administrations that switch.* Since $Q_{\mathrm{O}}\ge Q_{\mathrm{C}}>0$, the risk reduction is at most $Q_{\mathrm{C}}(\pi_{\mathrm{C}}-\pi_{\mathrm{O}})$. If the electoral density is bounded by $\rho>0$, then
$$
\frac{khd}{(h+t)(h+t-d)Q_{\mathrm{C}}}<\pi_{\mathrm{C}}-\pi_{\mathrm{O}}
\le \rho(T_{\mathrm{O}}-T_{\mathrm{C}}).
$$
The left side is a lower bound on the drop the cheaper Chinese offer requires. The right side caps the electoral probability between the thresholds.

*Necessary bound.* Write $\ell=\mathcal L_{\mathrm{C}}(n)/n=h+t+n/2$. Since $q>0$, $0<a_{\mathrm{O}}=a_{\mathrm{C}}(\ell-d)/\ell<a_{\mathrm{C}}<1$. Thus $T_{\mathrm{O}}-T_{\mathrm{C}}=Dd/[a_{\mathrm{C}}(\ell-d)]$. Substitute this difference and $Q_{\mathrm{C}}=p(1-a_{\mathrm{C}})$, cancel $d$ and use $h+t=kh/(k-q)$. Then
$$
pT_{\mathrm{C}}>\frac{kh(\ell-d)}{\rho(h+t)(h+t-d)}
\ge\frac{k-q}{\rho}\left(1+\frac{n(k-q)}{2kh}\right)
>\frac{(k-q)(3k-2q)}{2k\rho}.
$$
The weak inequality uses $(\ell-d)/(h+t-d)=1+n/[2(h+t-d)]$. The last step uses $B_{\mathrm{C}}>h$, hence $n/h>(k-2q)/(k-q)$. Multiplying by $A_{\mathrm{C}}>0$ and using $A_{\mathrm{C}} pT_{\mathrm{C}}=Dq$ gives
$$
D(n_{\mathrm{C}})q_{\mathrm{C}}>\frac{A_{\mathrm{C}}(k-q_{\mathrm{C}})(3k-2q_{\mathrm{C}})}{2k\rho}.
$$
Passing this test alone does not ensure enough administrations switch.

**The local test in the unchanged-decision market.** The strict local test fails at $0.80$, even though $0.83$ is an open equilibrium. With $\rho=10$, the two sides of the necessary density inequality are $0.048$ and $61/420\simeq0.14524$. The inequality fails too, despite the gain in this pair.

**Partial demands.** Under unique adoption in both policies, take brackets $[n_{\mathrm{lo}},n_{\mathrm{hi}}]\subseteq I_j$ with $S_j(n_{\mathrm{lo}})\ge0\ge S_j(n_{\mathrm{hi}})$. The root lies inside. Because $\mathcal L_j$ increases and $p$ decreases weakly, lower and upper bounds on $a_j$ are $\min(1,p(n_{\mathrm{hi}})\mathcal L_j(n_{\mathrm{lo}})/c)$ and $\min(1,p(n_{\mathrm{lo}})\mathcal L_j(n_{\mathrm{hi}})/c)$. For $p>0$ throughout the brackets multiply these by $1-G(\max T_j-\mu)$ and $1-G(\min T_j-\mu)$ respectively, taking extrema on the bracket. Subtract the opposite bounds across policies to bound $R_A$. Bisection retaining the signs converges to the roots and these bounds resolve every strict comparison by continuity. Tracking one sign change need not bound all solutions under multiplicity.

**Only intermediate stakes.** As a special case, under the assumptions of Proposition \ref{prop:roots}, if both $M_j$ increase strictly and $e<\mu_{\mathrm{C}}^{\mathrm{all}}<\mu_{\mathrm{C}}^{\mathrm{none}}<\mu_{\mathrm{O}}^{\mathrm{all}}<\mu_{\mathrm{O}}^{\mathrm{none}}$, the unique pairs outside the two closed bands are $(B_{\mathrm{C}},B_{\mathrm{O}}),(n_{\mathrm{C}}^{\mathrm{all}},B_{\mathrm{O}}),(n_{\mathrm{C}}^{\mathrm{all}},n_{\mathrm{O}}^{\mathrm{all}})$ in order. The respective reductions are $0,\alpha_{\mathrm{C}},\alpha_{\mathrm{C}}-\alpha_{\mathrm{O}}$ with $\alpha_j=a_j(n_j^{\mathrm{all}})>0$, so the middle reduction is strictly largest even without the bound on $J_{\mathrm{C}}$. The corresponding share changes are $-d,B_{\mathrm{O}}-n_{\mathrm{C}}^{\mathrm{all}},n_{\mathrm{O}}^{\mathrm{all}}-n_{\mathrm{C}}^{\mathrm{all}}$. The last is strictly negative by Lemma \ref{lem:common} with $\pi\equiv1$ and unique mandatory shares. The illustrations do not assume this ordering of bands.

For buyer fractions $\omega_L,\omega_M,\omega_H$ in those three ranges, the aggregate change is $-\omega_Ld+\omega_M(B_{\mathrm{O}}-n_{\mathrm{C}}^{\mathrm{all}})-\omega_H(n_{\mathrm{C}}^{\mathrm{all}}-n_{\mathrm{O}}^{\mathrm{all}})$. Hence worldwide expansion given release occurs iff $\omega_M(B_{\mathrm{O}}-n_{\mathrm{C}}^{\mathrm{all}})>\omega_Ld+\omega_H(n_{\mathrm{C}}^{\mathrm{all}}-n_{\mathrm{O}}^{\mathrm{all}})$. With only the first two patterns and $B_{\mathrm{O}}>n_{\mathrm{C}}^{\mathrm{all}}$, the change is positive iff $\omega_L<(B_{\mathrm{O}}-n_{\mathrm{C}}^{\mathrm{all}})/(B_{\mathrm{C}}-n_{\mathrm{C}}^{\mathrm{all}})$. The same averaging applies to any given pair of countries displaying just these two patterns.

### A.6. Individual offers

**The offer at fixed coverage.** At a common discount rate $r$ and risk $q$, give the treatment group the improved Chinese option for both dates and the control group access to the improvement only after the second decision. Fix the fraction offered early help and randomize the offer independently of permanent type. In each group the population distribution of $x$ remains uniform on $[0,1]$. An individual firm's assignment leaves the aggregate environment unchanged.

**The private contrast.** Perfect delivery, common $h$ and unchanged American prices shift the first US purchase threshold by exactly $-d$. To see this, apply A.1 with $B_{\mathrm{O}}$ to early recipients and $B_{\mathrm{C}}$ to late recipients. The latter cannot use the improvement on either date. The thresholds are interior because $0\le f_r(q)\le 1/(1+r)$ and $0<h<B_{\mathrm{O}}<B_{\mathrm{C}}<1$. For either threshold $x^*$ the share buying American service is $\Pr(x<x^*)=x^*$. Thus
$$
\begin{aligned}
&\Pr(\text{US first}\mid\text{early})-\Pr(\text{US first}\mid\text{late})\\
&\qquad=(B_{\mathrm{O}}-h f_r(q))-(B_{\mathrm{C}}-h f_r(q))=-d .
\end{aligned}
$$
The risk adjustment cancels because the two groups anticipate the same risk at the same discount rate and earn the same return to experience. An intervention changing experience, prices of US service or individual beliefs differently would not isolate that private channel.

**The policy contrast.** Under universal release the risks need not agree. Subtracting the two policy shares in A.2 instead gives $-d+h[f_r(q_{\mathrm{C}})-f_r(q_{\mathrm{O}})]$. Since $d>0$, this reverses the sign of the individual contrast exactly when $h[f_r(q_{\mathrm{C}})-f_r(q_{\mathrm{O}})]>d$. An individual offer experiment at one coverage cannot by itself identify the political effect of coverage.

The distinction persists across markets. For country $i$ at a given share $n$, the demand indicator under discretion is $\mathbf 1\{\varepsilon>T_j(n)-\mu_i\}$. Its expectation over elections is $1-G(T_j(n)-\mu_i)$. In a single election all markets share the same draw of $\varepsilon$. Variation across those markets therefore compares decisions conditional on that draw. The two policies supply no decision rule for intermediate coverage rates.

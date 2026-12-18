# The need for a political response across all equilibrium pairs

## Proposition 1. A necessary change in policy

Maintain the two-date model with permanent types uniform on $[0,1]$, free and immediate switching, common experience $0<h<B_O<B_F<1$ and $c>0$. Let the second-period margin be $m_2=1$ and the political cost of an exception $Z$ be uniform on $[0,1]$, independent of the election and buyer types. The election distribution need not be uniform. For the auxiliary rule, require certification with a constant probability $\lambda\in[0,1]$ independent of the forecast, the types and $Z$. The partner and Washington still optimize alignment and exceptions.

For every $B\in(h,1)$ and $\lambda$, the auxiliary game has a unique initial share $N(B,\lambda)$. It increases strictly with $B$ and decreases weakly with $\lambda$. In particular, keeping the closed equilibrium's certification decision for each electoral outcome strictly reduces US adoption upon release.

For **any** closed and open continuation equilibria under discretion, write $\pi_F$ and $\pi_O$ for their demand probabilities evaluated at their respective shares. Then
$$
\pi_O\ge\pi_F\quad\Longrightarrow\quad n_O<n_F.
$$
Even preserving the initial share, and hence also expanding it, requires a strict fall in the frequency of demands. The fall alone does not suffice for expansion.

**Intuition.** To sustain a larger customer base, firms must expect safer access. Dividing the required probability of uninterrupted service by the share preserves this increase. With a fixed demand frequency the actual probability per unit of market share moves weakly down. A larger base makes enforcement more expensive for Washington, but each additional customer adds less to the partner's loss. Under uniform exception costs the gain in reliability cannot keep up with what buyers require.

## Proof

Fix $B,\lambda$ and $n\in I_B=[B-h,B]\subset(0,1)$. Under the continuation strategies of A.1, the alignment choice under certification and the risk of a cutoff are
$$
a_B(n)=\min\{1,(1-n)n(B+h-n/2)/c\},\qquad
q=\lambda(1-n)[1-a_B(n)].
$$
The continuous map $B-hq/(2-q)$ takes $I_B$ into itself. A fixed point exists. Inverting the adoption equation gives $q=2(B-n)/(B+h-n)$. Equating the required and actual probabilities of continued service, each divided by $n$, gives
$$
\begin{aligned}
L_B(n)&=\frac{1-(B-h)/n}{B+h-n},\\
R_{B,\lambda}(n)&=\frac{1-\lambda(1-n)[1-a_B(n)]}{n}\\
&=\min\left\{\frac1n,\frac{1-\lambda}{n}+\lambda+
\frac{\lambda(1-n)^2(B+h-n/2)}{c}\right\}.
\end{aligned}
$$
The fixed point is equivalent to $L_B(n)=R_{B,\lambda}(n)$ since $n>0$ and $B+h-n\ge h>0$. The minimum follows by substituting the capped response. If the cap binds, $q=0$ and the right side is $1/n$. No restriction on the number of saturation intervals is needed.

The numerator of $L_B$ is nonnegative and strictly increasing in $n$ and its denominator is positive and strictly decreasing. Thus $L_B$ increases strictly. Both entries of the minimum defining $R_{B,\lambda}$ are nonincreasing. In the second entry $(1-n)^2$ and $B+h-n/2$ are positive and decreasing, and all coefficients are nonnegative. This includes $\lambda=0$ and $\lambda=1$. Consequently $L_B-R_{B,\lambda}$ is strictly increasing, giving uniqueness even at endpoint solutions.

Fix $\lambda$ and let $B_2>B_1$. If $N(B_1,\lambda)<B_2-h$, the second share is strictly larger. Otherwise the old root belongs to both intervals since it is at most $B_1<B_2$. At this fixed share $L_B$ falls strictly with $B$ and $R_{B,\lambda}$ rises weakly. The new difference is strictly negative there, so its zero is strictly higher. At fixed $B,n$, $R_{B,\lambda}$ is weakly decreasing in $\lambda$, including at saturation. The difference then rises weakly and its unique zero moves weakly left.

Now take any closed continuation and any open continuation. In each, atomistic buyers take the share as given. Conditional alignment and enforcement depend on that share and the regime, so replacing the endogenous demand decision by its equilibrium frequency preserves the adoption equation at that point. Thus $n_j=N(B_j,\pi_j)$ even if another share solves the discretionary game at a different frequency. When $\pi_O\ge\pi_F$,
$$
n_O=N(B_O,\pi_O)\le N(B_O,\pi_F)<N(B_F,\pi_F)=n_F.
$$
At $\mu=0.62$ in Table 1, demand frequency falls from 0.81194 to zero yet the share falls from 0.22015 to 0.21 (calculations in A.7). This verifies insufficiency. $\square$

## Scope and aggregation

Freezing closed decisions draw by draw for a specified closed continuation gives the constant frequency $\lambda=\pi_F$ at every open forecast. A common nonconstant rule $\pi(n)$ can give different frequencies at different shares. The proof neither establishes uniqueness for that rule nor rules out multiplicity under discretion. It gives uniqueness of the forced share at $\lambda=1$, but does not remove the other conditions for inversion, such as $0<a<1$. The proof uses $p(n)=1-n$. The separate common-share test for general continuous $p$ retains its own uniqueness hypotheses.

For any fixed vector of closed continuation equilibria, holding their demand decisions fixed by electoral outcome gives a unique open share strictly below the closed share in every country. For any vector of discretionary open continuations compared with that same closed vector, a rise in the buyer-weighted worldwide share therefore requires some country to reverse sign and to have $\pi_{Oi}<\pi_{Fi}$. This is conditional on publication. It follows by summing the bilateral comparison with positive weights. It gives no rule for selecting among continuations or for financing release.

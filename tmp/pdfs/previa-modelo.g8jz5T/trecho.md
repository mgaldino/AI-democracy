## The model

Consider again the Brazilian firm choosing between an American and a Chinese AI model. Suppose it has to perform the same set of tasks twice, once before and once after a US presidential election. If Washington cuts off access to the American model after the election, the firm can switch immediately to the Chinese model at no cost. Why, then, should the prospect of a cutoff affect its choice today?

The firm learns how to use a model by putting it to work on its own tasks. Had it chosen the Chinese model from the outset, it could draw on that experience after a cutoff. Suppose, for instance, that using the same model twice saves a firm an additional 16 cents the second time. To isolate the choice of supplier, suppose for now that two firms take a cutoff after the election as certain. One would save 20 cents today by choosing the American model over the Chinese one. The other would save only 10 cents. The first firm still comes out 4 cents ahead by choosing the American model. The second is 6 cents better off choosing the Chinese model from the outset.

**China’s decision.** Both models have already been trained. Before firms choose a supplier, Beijing can offer a Chinese developer a payment $\tau$ to release its model weights. The developer can accept or refuse, and release is verifiable. If the weights remain closed ($j=F$), Brazilian firms can still buy access to the Chinese model as a hosted service, even after a US cutoff. If the developer releases the weights ($j=O$), firms can also run the model locally at a lower cost, independently of American infrastructure. The Chinese option is available in both periods.

I hold the capabilities of both models and the terms offered by the American provider fixed. What matters for the argument is how much it costs a Brazilian firm to carry out its tasks if it loses access to American AI. A Chinese provider that could offer an equally cheap hosted service independent of American infrastructure would have the same effect.

**The first purchase.** I normalize the mass of firms in the third country, Brazil, to one. To see why some firms have more to gain than others from using American AI, suppose both models can perform eight units of work and only the American model can perform a ninth. In each period, firm $x$ needs all eight units and a fraction $1-x$ of the ninth. Each unit of work the model performs saves the firm one unit of income. Types are uniformly distributed on $[0,1]$. Each firm privately knows its type, which remains the same in both periods.

After accounting for operating costs, the American model costs $1-B_j$ more per period than the cheapest Chinese option. The firm’s current gain from choosing the American model is therefore
$$
g=(1-x)-(1-B_j)=B_j-x.
$$
If access were secure, all firms with $x<B_j$ would choose the American provider. Its market share would be $B_j$.

Firms have tested both models before making their first purchase. Those costs are sunk. A firm that stays with either supplier earns an additional $h$ in the second period from what it learned in production. Firms can switch in either direction immediately and at no charge, but their experience does not transfer. The two periods carry equal weight. I assume
$$
0<h<B_O<B_F<1,\qquad d=B_F-B_O.
$$
Opening the weights reduces the cost of the Chinese option by $d$. Since $h<B_O$, some firms still gain enough in the first period alone to choose American AI even if a cutoff is certain.

Firms observe whether the weights are open and choose their suppliers simultaneously. The suppliers deliver the first period’s services, and the American share $n$ becomes public. Only the second purchase is at risk.

**The US election and the demand for alignment.** The election publicly reveals how much the incoming administration values an additional unit of Brazilian foreign policy alignment. I denote this value by $\beta=\mu+\varepsilon\geq 0$, where $\varepsilon$ has mean zero and continuous distribution function $G$. Washington can allow service to continue on ordinary terms or publicly require Brazil to obtain certification of its alignment. Making the demand entails no upfront cost.

Brazil then chooses how far to realign its foreign policy. Additional alignment $a\in[0,1]$ costs Brazil $ca^2/2$, where $c>0$. Brazil values the sum of its firms’ net earnings less this cost. If Washington requires certification, Brazil passes with probability $a$. Washington receives $\beta a$ even if Brazil fails. Tighter inspections at a Brazilian port, for instance, can impede a rival’s shipments even if an audit uncovers violations.

**Suspension and the second purchase.** If Brazil fails, Washington can suspend service or grant an exception. By publicly requiring certification, Washington has given domestic advocates of containing China grounds to object if it continues to supply Brazil after a failed audit. Only after failure does Washington learn the domestic political cost $Z\geq 0$ of granting an exception. Ordinary service entails no such cost. The shocks $\varepsilon$ and $Z$ are independent of each other and of firms’ types. Conditional on $a$, the certification draw is independent of these shocks and types.

Firms observe whether American service is available and simultaneously choose again. Washington values both alignment and American profits. Its payoff is $\beta a$ plus the American provider’s margin $m_t>0$ on each customer served in period $t=1,2$, less the political cost of any exception. American prices and unit costs are set before Beijing moves.

Each additional unit of Brazilian alignment with Washington costs Beijing $v\geq 0$. Releasing the weights costs the Chinese developer $R>0$ in foreign earnings from exclusivity. The payment $\tau$ is a transfer within China, but raising the funds costs Beijing $\phi\tau$, where $\phi\geq 0$. I abstract from other changes in Chinese hosting profits.

**Equilibrium.** All players maximize expected payoffs and choose optimally after every public history. Each firm takes aggregate adoption as given and correctly anticipates it. The payment reveals no private information and, for a given regime, leaves the terms firms face unchanged. I require the same forecast of American adoption whenever the weights remain closed, whether Beijing makes no offer or the developer turns one down. Likewise, the size of an accepted payment cannot coordinate firms on different forecasts under open weights.

When indifferent, the developer accepts, Washington continues ordinary service or grants an exception, and Beijing leaves the weights closed. Among equally attractive offers that the developer would accept, Beijing chooses the smallest. I compare all equilibrium forecasts without selecting among them or assigning probabilities to them.

**How much risk will a firm accept?** Let $q$ be the probability of a cutoff as assessed at the time of the first purchase. The marginal firm gains $g$ today by choosing American AI. If access continues, it gains $g$ again tomorrow, since staying with either supplier earns the same return to experience. If access ends, it loses the $h$ it would have earned by using the Chinese model twice. The firm is indifferent when
$$
g+(1-q)g-qh=0.
$$
Since $g=B_j-x$ and types are uniform, the initial American market share is
$$
n=B_j-h f(q),\qquad f(q)=\frac{q}{2-q}.
$$
With no learning, or if experience carried over fully from one supplier to the other, the American share would be $B_j$ regardless of the risk of suspension. Appendix A.1 derives these choices for all firms.

**How much will Brazil concede?** With continued access, firms stay with their original suppliers. A cutoff costs each American customer its current advantage $B_j-x$ and the return $h$ to its experience. Summing over those customers gives Brazil’s loss,
$$
\mathcal L_j(n)=\int_0^n(B_j-x+h)\,dx=n(B_j+h)-n^2/2.
$$
At a given American share, opening the weights reduces Brazil’s loss by $nd$. If the American share rises, however, more firms stand to lose access.

If Brazil fails certification, the American provider has already earned its first-period margin. Washington grants an exception if $Z\leq m_2n$. The probability of suspension after failure and the expected cost of failure to Washington are therefore
$$
p(n)=\Pr(Z>m_2n),\qquad D(n)=\mathbb E[\min\{Z,m_2n\}].
$$
I assume $p$ is continuous on the feasible intervals of American adoption. Under ordinary service, Brazil chooses no additional alignment. Under certification, it minimizes $ca^2/2+(1-a)p(n)\mathcal L_j(n)$ and chooses
$$
a_j(n)=\min\{1,p(n)\mathcal L_j(n)/c\}.
$$
An increase in American sales gives Brazil more to lose from a cutoff. It also makes Washington more reluctant to carry one out.

**Which administrations will demand alignment?** Washington requires certification if the value of Brazil’s concession, $\beta a_j$, exceeds the expected cost of making the demand, $(1-a_j)D$. At a given share $n$, define
$$
T_j=\frac{(1-a_j)D}{a_j},\qquad
\pi_j=1-G(T_j-\mu),\qquad Q_j=p(1-a_j).
$$
Set $T_j=\infty$ if $a_j=0$. An administration demands alignment if $\beta>T_j$. Before the election, the probability of such a demand is $\pi_j$. If Washington were to make the demand, the probability of a cutoff would be $Q_j$, even in a market where no administration would make it. Expected additional alignment is $A_j=\pi_j a_j$. The risk firms face when they choose a supplier is $q_j=\pi_j Q_j$. If exceptions were always free, $p=D=a_j=0$. Washington would never demand alignment, and Beijing would have no reason to pay for release.

**Which forecasts are consistent with firms’ choices?** Suppose firms expect a share $n$ of Brazilian buyers to choose American AI. That share determines the risk $q_j(n)$ of a cutoff. For the forecast to be correct, the share of firms willing to accept that risk must be $n$. Thus
$$
S_j(n)=B_j-h f(q_j(n))-n=0,\qquad n\in I_j=[B_j-h,B_j].
$$
Let $E_j(\mu)$ denote the set of solutions in $I_j$. This set is nonempty and compact (Appendix A.1). Each pair $(n_F,n_O)\in E_F\times E_O$ tells Beijing how many firms would choose American AI if the weights remained closed and how many would do so if it paid for release. Beijing can choose its best response to each pair (Appendices A.1 and A.3). Unless I specify a market share, I evaluate each quantity at the equilibrium share for its own regime.

## What do American sales reveal about political demands?

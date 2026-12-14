You are asked to derive closed-form results for a small formal model, from the primitives below. Show each derivation step by step. Do not assume results. Where something is ill-defined, or needs a tie-breaking or equilibrium-selection assumption, say so explicitly. Work only from this prompt: do not read any files and do not run any commands.

# Primitives

## Economy
- Unit mass of workers, each with one unit of labor, supplied inelastically. One owner of an AI technology. The owner has measure zero among voters and does not receive the transfer defined below, but receives the profit.
- Two goods. Services: one unit of labor produces one unit; perfect competition; the services wage is the numeraire, w_S = p_S = 1.
- Good A: each unit requires a continuum of complementary tasks (all are needed). AI performs a fraction a in [0,1) of the tasks at zero marginal cost; the remaining tasks require (1 - a) units of labor per unit of output. A traditional, public technology produces A with one unit of labor per unit of output (competitive fringe). The owner sells at the limit price p_A = 1.
- All agents have identical Cobb-Douglas preferences: spending on A equals alpha * Y and spending on services equals (1 - alpha) * Y, where Y is total income (wages plus profit), alpha in (0,1). Full employment: L_A + s = 1, where L_A is employment in A and s is employment in services.

## Bargaining
- A-workers bargain collectively with the owner over the surplus Sigma = (revenue of A) - L_A * 1, i.e. revenue minus the opportunity cost of labor. Symmetric Nash bargaining. Disagreement point (a strike lasting the whole period): the owner keeps theta * Sigma, with theta in [0,1); workers earn the services wage (zero rent).
- Define w_A (wage per A-worker), Pi (owner's profit), and d_A = the owner's loss per A-worker if all A-workers stop for the whole period = (Pi - theta * Sigma) / L_A. Service workers impose no loss on the owner: d_S = 0.

## Elections and tax
- Under competitive elections, the majority group among workers (A-workers if L_A > 1/2, service workers otherwise) chooses a proportional tax tau in [0,1] on all income (wages and profit), with a uniform transfer per worker T = (tau - tau^2 / 2) * Y. Under restricted competition, tau = 0.
- The stake of a group-j worker in elections is V_j(tau) = T - tau * y_j, with y_A = w_A and y_S = 1. The owner's gain from restriction is G = tau * Pi.

## Political game (one period)
1. The median voter chooses tau, anticipating the rest of the game.
2. The owner, who is also the incumbent, keeps the rules or proposes restricting competition.
3. If there is a proposal, each worker group j in {A, S} simultaneously chooses an effort per worker e_j in [0,1], at group cost (1/2) * L_j * c * e_j^2, with c > 0. Opposition is Z = sum_j L_j * d_j * e_j.
4. The owner implements the restriction if and only if G > Z, and withdraws the proposal if Z >= G.
- There are no transfers between groups and no payments from the owner to groups. Each group acts as a single player that maximizes the sum of its members' payoffs. If deterrence is feasible and worthwhile for the group, assume it occurs.

# Tasks
1. Y, L_A, s and Sigma as functions of (a, alpha).
2. w_A, Pi and d_A as functions of (a, alpha, theta).
3. The ideal tax of a voter with income y. The value a_m of a at which A-workers stop being the majority.
4. The set of tax rates tau that group A is both willing and able to defend, i.e. such that the owner is deterred. Express it as a closed-form upper bound tau_bar(a).
5. The same if, instead, a single federation maximized the sum of all workers' stakes, with the same capacity (only A-workers' effort creates opposition, and the federation bears the A-workers' effort cost): upper bound tau_bar_U(a).
6. The value a_0 of a at which w_A = Y. Conditions under which a_0 lies in (0,1). The relation between a_0 and a_m when theta = 0.
7. The equilibrium tax tau*(a), given that the median anticipates the game. Describe its shape in a. With alpha = 3/4 and c = 1, evaluate numerically at a in {0.3, 0.5, 0.7, 0.85, 0.9}, for theta = 0 and theta = 1/2, both for the three-group version (task 4) and the federation version (task 5). Also report the median's ideal tax at each point.
8. Side payments. Suppose the owner can pay group A not to oppose. Determine whether the owner's saving tau * Pi always exceeds group A's total stake L_A * V_A(tau). Compute tau * Pi - (L_A * V_A + s * V_S). What follows if service workers can also pay group A?
9. Monotonicity in a of M_A = L_A * d_A^2 / c, and its limit as a -> 1.
10. List every assumption in the setup that is doing real work or is questionable (for example: limit pricing together with bargained wages; symmetric effort under complementary tasks; equilibrium selection at step 3; the cap e <= 1; the one-period horizon), and any internal inconsistency you find in the setup.

# Output
Write in Brazilian Portuguese, in Markdown with LaTeX math. Start with a table of the final formulas for tasks 1 to 6, then give the derivations, then the numerical table of task 7, then tasks 8 to 10.

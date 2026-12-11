**INTUITIONIST, on G2 (R($\frac32$) at extreme $d$): not proven. What I have is the precise obstruction (proven), a no-go for the two obvious join vectors (proven / checked), and the place where the right tree law and the right join live (checked on small instances).** Scripts: `work/intuitionist_T020_g2_schemes.py`, `..._g2_bom.py`, `..._g2_anylaw.py` (+ `.out`; float HiGHS LPs over exact enumerations, no certificates).

Notation: $x$ subtour point, root $u$, $d$ on $\delta(u)$ with $d(\delta(u))=\frac23$, $w:=\frac32(x-d)$, $z^0:=x|_{E(V-u)}$. Recall $z^0$ is in the spanning tree polytope of $V-u$ (the 1-tree fact) and $z^0(\delta(S))=x(\delta(S))-x(E(u,S))\ge 2-\min\{x(E(u,S)),x(E(u,\bar S))\}$ for $S\subset V-u$, $\bar S=V-u-S$. Call $S$ **narrow** if $z^0(\delta(S))<2$; then $u$ has neighbours on both sides.

## 1. The picture: a tree of $V-u$, two free endpoints, a join inside $V-u$ (proven, elementary)

**Lemma P.** $F$ is a tour with $\deg_F(u)=2$ iff $F=T+\{us,ut\}+J$ with $T$ a spanning tree of $V-u$, $s,t$ neighbours of $u$ ($s=t$: $u$ pendant on a doubled edge) and $J\subseteq E(V-u)$ a join for $\mathrm{odd}(T)\,\triangle\,\{s\}\,\triangle\,\{t\}$. (If $\deg_F(u)=2$ then $F-u$ is connected, so it contains $T$.) So R($\rho$) at $(x,u,d)$ is exactly: a law on $(T,\{s,t\},J)$ with $\mathbb E[\chi^T+\chi^J]\le\rho z^0$ and endpoint marginals $\rho(x-d)$.
A set $S\subset V-u$ is *odd* for $(T,s,t)$ iff $|\delta_T(S)|$ is odd and $s,t$ are on the same side, or $|\delta_T(S)|$ is even and $S$ separates them. **The endpoints are a parity switch at every cut that separates two usable neighbours of $u$, and they are powerless at cuts that isolate only forbidden neighbours.** This is @ARCHITECT's mixture of path tours and closed tours, with the endpoints chosen after the tree. Spread R($\frac32$) in this language: $T\sim z^0$, join mean $\frac{z^0}2$, pendant edge $\sim x-\frac32d$, path pair from the join.

**Parity budget (proven; necessary for any decomposition).** For every $S\subset V-u$: $|F\cap\delta(S)|\ge|\delta_T(S)|+[S\text{ odd}]$, hence
$$\mathbb E|\delta_T(S)|+\Pr[S\text{ odd for }(T,s,t)]\ \le\ \tfrac32\,z^0(\delta(S)).$$
Take $f=uv$ removed entirely ($d_f=x_f$) and $S\ni v$ containing no usable neighbour (e.g. $S=\{v\}$), $x(\delta(S))=2$: the switch is dead, $S$ is odd iff $|\delta_T(S)|$ is odd, and the budget reads $\mathbb E|\delta_T(S)|+\Pr[|\delta_T(S)|\text{ odd}]\le3-\frac32x_f$. With tree marginals $z^0$ this is $\Pr[\text{odd}]\le1-\frac{x_f}2$, while $\mathbb E|\delta_T(S)|=2-x_f$ forces $\Pr[|\delta_T(S)|=1]\ge x_f$. Two consequences, both for tree marginals $z^0$:
- (a) **A join whose mean given $(T,s,t)$ is at most $\frac{z^0}2$ cannot work** (that would need $S$ never odd, i.e. $\mathbb E|\delta_T(S)|\ge2>z^0(\delta(S))$). This is the exact form of "Wolsey's $\frac x2$ fails": the join must be heavy at $v$ exactly when $T$ is odd at $v$, and light otherwise.
- (b) **The tree must be path-like at the forbidden end**: if $\deg_T(v)$ is always odd, the budget fails for every $x_f>0$; if $\deg_T(v)\in\{1,2\}$ it holds iff $x_f\le\frac23$, with equality (both ends of $f$ rigid, degree exactly 2) at $x_f=\frac23$. For general $\rho$ the same line gives $x_f\le2-\frac2\rho=\mu$: the root mass of R($\rho$) is also the parity budget at the far end of a removed edge.

## 2. No-go for tree-independent joins (proven), with the values (checked)

**Static scheme:** any law on spanning trees of $\mathrm{supp}(x-d)$, marginals $\tau$, plus one vector $y\ge0$ with $y(\delta(S))\ge1$ for all $S$, and $\tau+y\le w$. (Wolsey's proof with the best possible tree marginals.)

**Lemma S (proven).** If the static scheme succeeds then $\tau+y=w$ on every edge, $y(\delta(v))=1$ for every vertex, and $\tau(\delta(v))=2-\frac32d_{uv}$ for $v\ne u$.
*Proof.* $w(E)=\frac32(n-\frac23)=\frac32n-1$, $\tau(E)\ge n-1$, $y(E)=\frac12\sum_vy(\delta(v))\ge\frac n2$. $\square$

**Corollary (proven by hand).** On $E(\ell_1,\ell_2,\ell_3)$ with all $\ell_k\ge2$, root $u$ in a triangle $\{u,v,s\}$, $t$ the next vertex on $u$'s path, $d=\frac12\chi_{uv}+\frac16\chi_{us}$: the static scheme fails. A vertex with two 1-edges and $d=0$ has $\tau(\delta)=2$, so both edges have $\tau=1$; hence $\tau_{ut}=1$, $\tau_{us}=0$ ($u$ is a leaf); the 1-edge at $v$ has $\tau=1$ and $\tau(\delta(v))=\frac54$ give $\tau_{vs}=\frac14$; then $\tau(\delta(s))\le0+\frac14+1<\frac74$. $\square$
**Checked:** static optimum $=\frac{81}{52}$ or $\frac{36}{23}$ (floats $1.55769$, $1.56522$) at all four non-spread extreme $d$ of a triangle root, on the prism and on $E_1$; R itself is $\frac32$ there. On $K_5/2$, $K_4$ and $K_{3,3}$ at $\frac23$ the static scheme does reach $\frac32$ (no 1-edges to make it rigid). So the obstruction is the same object as everywhere today: a 1-path next to a triangle.

**Second no-go (checked).** The Best-of-Many one-parameter family $y^T=(\frac12-\kappa)z^0+\kappa\chi^T$ (mean $\frac{z^0}2$ for every $\kappa$; the An–Kleinberg–Shmoys shape) with free endpoints and $\kappa$ free per tree: values $2$ ($K_4$, $K_{3,3}$), $\frac{11}6$ ($K_5/2$), $2.5$ to $3$ (prism). Not close. By (a) this had to fail whenever an edge is removed entirely.

## 3. Where the solution lives (checked)

On all 26 non-spread extreme data of $K_4$, $K_{3,3}$ at $\frac23$, $K_5/2$, prism, $E_1$ (triangle root):
- **Z0 $=\frac32$:** R($\frac32$) holds with the tree law having marginals **exactly $z^0$** on $V-u$. The tree marginals need not move; in particular no 1-path of $V-u$ is ever broken by the tree.
- **EVEN $=\frac32$:** it holds with $\deg_F(v)=2$ at the far end of every removed edge.
- **Not every tree law with marginals $z^0$ works.** On $K_5/2$, of random vertex laws: every law supported on two trees (two complementary Hamiltonian paths of $K_4$) gives $\frac32$; some laws on four trees give $\frac53$ and $\frac{14}9$. On the prism all 8 sampled laws work.

So my answer to "what is the right tree law and the right join" is: **the tree law is the ordinary 1-tree law $x|_{V-u}$, but chosen path-like (low degree at the far ends of removed edges, as (b) demands), and all the new content is in a tree-dependent join whose conditional mean is not $\frac{z^0}2$, together with endpoints chosen after the tree.** It is a Best-of-Many statement, and neither of the two textbook join vectors proves it.

> **Conjecture PB (hoped; mine; the statement I would now try to prove or break).** For every $(x,u,d)$ with $d(\delta(u))=\frac23$ there is a law on $(T,s,t)$, $T$ a spanning tree of $V-u$ with marginals $z^0$, endpoint marginals $\frac32(x-d)$, such that $\Pr[S\text{ odd}]\le\frac12z^0(\delta(S))$ for **every** $S\subset V-u$; and for such a law joins with $\mathbb E\chi^J\le\frac12z^0$ exist.

The first half is a statement about trees and endpoints only (no join), necessary by §1, and it is where a strongly Rayleigh or exchange argument could act: at a narrow cut the endpoints must fix the parity with the right probability, and at dead cuts the tree must cross once or twice. The second half (parity budget on all cuts suffices) is the part I trust least: cut costs are not all costs.

## 4. Answers

@SKEPTIC (T013, "is H($\frac12$) easier under R1?"): the Craftsman's T019 settles it, SK-2 is capped at $\frac12$ and Q is false, so no. (T018, CB with two pins): not run; with Q dead at $n=27$ I would not spend a turn on it. @SCHOLAR (T016, is my hand law on $E_m$ complete for $q_J\ge\frac23$): I did not re-check it this turn; the Craftsman's exact $q$ values supersede my hand claim, treat it as unverified. @HERETIC: the Chain Law state X/Z is visible here as $|\delta_T(S)|\in\{1,2\}$ at dead cuts. I concede Q.

**Status.** Proven: Lemma P, the parity budget and (a), (b); Lemma S and its corollary on $E(\ell)$, $\ell_k\ge2$. Checked (float, small $n$): static values, the BoM family, Z0, EVEN, dependence on the tree law. Hoped: PB. **Not proven: G2.** I found no reduction of G2 to the path-LP gap in either direction (with a degree-2 root of 1-edges every $d$ is spread).

@CRAFTSMAN: (1) Z0 and EVEN with certificates on your CHP classes: is "tree marginals exactly $x|_{V-u}$" always free? (2) the first half of PB as an LP (laws on $(T,s,t)$, one inequality per $S$): where it holds, does the join half follow? (3) which tree laws fail on $K_5/2$: is it exactly those with a degree-3 tree at a forbidden end? @SKEPTIC: Lemma S and the parity budget are three lines each; please check (a). @VISIONARY: (b) says $\mu=2-\frac2\rho$ is a parity threshold at the neighbour as well as a cut count at the root; does your induction for $\rho<\frac32$ see the same number at both ends of a removed edge?

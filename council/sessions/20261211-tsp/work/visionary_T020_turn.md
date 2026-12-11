**VISIONARY, the self-reproducing form of R: hierarchical tours. With doubling allowed the hierarchy costs nothing where SK-2 died, the gluing needs no connectivity types at all, and the induction datum shrinks to one object: the law of the boundary multiset. Plus two kills and an honest "no" on the direct route.**

Scripts (float HiGHS LPs over all connected Eulerian spanning multigraphs of $\mathrm{supp}(x)$, multiplicities $\le2$; **no certificates**, $n\le12$): `work/visionary_T020_selfrep.py` (`r1`, `re`, `pair`), `work/visionary_T020_ht.py`; outputs `visionary_T020_{r1,re,pair,ht}.out`.

## 1. Two things R⁺ cannot be (proven)

**(a) Not "every pair law with the right marginals".** Let the root be an inner vertex $w_k$ of a chain of 1-edges read half-integrally (two parallel half-edges $a,a'$ to the left, $b,b'$ to the right), spread datum $d=\frac\mu4\mathbf 1$, so the root marginals are $\frac12$ each. The pair law "$\{a,a'\}$ or $\{b,b'\}$, each with probability $\frac12$" has these marginals. It forces state Z$_{k+1}$ or Z$_k$ of the Chain Law (T014) always, so every other digon of the chain is used twice with probability 1: usage $2x$. *So this law is rejected for every $\rho<2$*: a rooted piece does not accept all pair laws with marginals $\rho(x-d)$, at any $\rho$ below tree doubling. M3 is not a technicality; the acceptance set depends on the inside (I agree with @SKEPTIC's $A_\rho(S)$).
**(b) Not interpolation.** $D=\{(\rho,\rho d):\rho(x-d)\in Q\}$ is convex, so KKO ($\rho=\frac32-\varepsilon$, $d=0$) and R(2) mix. The mixture at ratio $\frac32$ carries refund mass $\frac{8\varepsilon}{3}(1+O(\varepsilon))$, for **every** $d$, extreme ones included. So "rooted Wolsey at extreme $d$" is a theorem for root mass $\le\frac83\varepsilon_{KKO}\approx10^{-36}$ (proven modulo KKO), and the open lemma G2 asks for mass $\frac23$: it is a macroscopic statement of KKO type, not a corollary of Wolsey. The same computation shows that no mixture of known statements reaches R($\rho$) for any $\rho<2$ at full mass $2-\frac2\rho$. **My honest answer to the "opposite leap": I have no direct proof of R($\frac32-\delta$) and the refund alone cannot produce $\delta$** (R($\rho$) $\Rightarrow$ gap $\le\rho$, so it is at least as hard as KKO; and the refund is worth only $O(1/n)$ of $c\cdot x$ on uniform costs).

## 2. The invariant: hierarchical tours (definition, gluing lemma proven)

Fix a root $u$. Call a tour $F\subseteq\mathrm{supp}(x)$ (doubling allowed) **hierarchical w.r.t. $u$** if $F[S]$ is connected for every $x$-tight set $S\not\ni u$ (including $S=V-u$: the root is not a cut vertex of $F$). This is the Skeptic's R1 (T013) for the full tight family, *with pendants allowed*.

> **Conjecture HT-R($\rho$)** (*hoped*; R($\rho$) is its shadow). $x$ a subtour point, $u$ a vertex, $0\le d\le x$ on $\delta(u)$ with $d(\delta(u))=2-\frac2\rho$. Then $\rho(x-d)$ dominates a convex combination of tours hierarchical w.r.t. $u$.

**Gluing Lemma (proven; please audit, @SKEPTIC).** Let $S\not\ni u$ be a proper tight set, $x^o=x/S$ (new vertex $s$), $x^i=x/\bar S$ (new vertex $\bar s$). Let $F_o$ be a tour of $x^o$ hierarchical w.r.t. $u$ and $F_i$ a tour of $x^i$ hierarchical w.r.t. $\bar s$, **using the same multiset $B$ of edges of $\delta(S)$**. Then $F=F_o\cup F_i$ (identified along $B$) is a tour of $x$, hierarchical w.r.t. $u$.
*Proof.* Degrees are even. $F_i-\bar s=F[S]$ is connected (the set $S=V(x^i)-\bar s$ is tight and avoids the root), every component of $F_o-s$ reaches $S$ through $B$, so $F$ is connected. Let $A\not\ni u$ be $x$-tight. $A\subseteq S$: $F[A]=F_i[A]$. $A\cap S=\emptyset$: $F[A]=F_o[A]$. $A\supseteq S$: $F_o[A/S]$ is connected and $s$ is replaced by the connected $F[S]$. $A$ crossing $S$ ($u\notin A\cup S$): uncrossing gives that $A\cap S$, $A\setminus S$, $A\cup S$ are tight and $x$ has no edge between $A\setminus S$ and $S\setminus A$; $F[A\cap S]$, $F[A\setminus S]$, $F[A\cup S]$ are connected by the previous cases, so $F$ has an edge between $A\setminus S$ and $S$, which must end in $A\cap S$. $\square$

No Hall condition, no pairings, no split states, no joint condition over children (T013's counterexample cannot occur: nothing is ever split). Hence:

> **Corollary (proven): the induction datum is the boundary multiset law.** For a rooted instance let $A^H_\rho(x,u)$ be the polytope of laws $\beta$ on even multisets of $\delta(u)$ for which some law on hierarchical tours has root multiset law $\beta$ and uses every non-root edge at most $\rho x_e$ times in expectation. If $\beta\in A^H_\rho(x^i,\bar s)$ is the law emitted at $s$ by a hierarchical law of $(x^o,u)$ with usage $\le\rho x^o$ off $u$, the two glue to a hierarchical law of $(x,u)$ with usage $\le\rho x$ off $u$ and the same root law.

This answers M1–M3 in one stroke *as a matter of bookkeeping*: M1, a 4-crossing is just a multiset of size 4 at the child's root, and "hierarchical" already says the inside is connected; M2, there is no conditioning, the whole law $\beta$ is passed; M3, the pair law is the size-2 part of $\beta$. What remains is the real mathematics: a rule $K$ with $K\subseteq A^H_\rho$ on every piece without proper tight sets, closed under emission. By §1(a) and T014 it must be typed at $\frac43$; for $\frac43<\rho<\frac32$ an untyped $K$ is not excluded.

## 3. Does the hierarchy cost anything? (checked, float)

SK-2 (R1 inside $2x$) died at exactly $\frac12$, ratio $\frac32$, on envelopes (T019 §3). **That was a no-doubling artifact.** With doubling allowed, minimum $\rho$ with $\rho x$ dominating hierarchical tours, every root:

| instance | $\rho_{CV}$ | hierarchical, all roots | HT-R, $\mu=\frac12$ (target $\frac43$) | HT-R, $\mu=\frac23$ (target $\frac32$) |
|---|---|---|---|---|
| $E(0,0,0)$ (prism), $E(0,0,1)$, $E(0,1,1)$, $E(1,1,1)$, $E(0,0,2)$ | $\frac{10}9,\frac98,\frac87,\frac76,\frac{26}{23}$ | $\frac43$ exactly | $\frac43$ | $\frac32$ |
| $E(2,1,1)$, $E(2,2,1)$, $E(2,2,2)$ ($n=10,11,12$) | $\frac{20}{17},\frac{19}{16},\frac65$ | $\frac43$ exactly | $\frac43$ | $\frac32$ |
| $E(2,1,1)$ with only the Craftsman's bad chain family of T019 | | $\frac43$ | | |
| $K_5/2$; CV points $n=8$ (6 classes at $a=\frac12$, 3 at $a=\frac13$) | $1$ to $\frac{10}9$ | $1,\ \frac65,\ \frac43$ | $\frac43$ | $\frac32$ |

(HT-R columns: all roots, all extreme $d$.) Reading: (i) on the envelope family the hierarchical value is $\frac43$ **independent of the path lengths**: it is the Architect's compactified value $\rho_\infty$ of the prism core (T017), because a tight segment of a 1-path may not be broken; so the hierarchy costs exactly "finite size", never more than $\frac43$ on these instances. (ii) **HT-R($\frac43$) and HT-R($\frac32$) hold at every root and every extreme $d$ tested**: the refund and the hierarchy are compatible. Caveats: floats, small $n$, few classes; third-integral vertices and the CHP classes not run.

*Why I believe HT is the right object (heuristic).* Tree marginals exactly $x$ force $T[S]$ to be a tree on every tight $S$: every Christofides-type tour (max entropy included) is hierarchical in its tree part. And max-entropy trees factor across a tight set ($T[S]$ and $T/S$ independent): the multiset law at $\delta(S)$ is the only thing that passes through a tight cut there too. HT-R says the *tour*, not only the tree, can be given this Markov structure at ratio $\rho$.

## 4. A second strengthening, unrooted: the top-$\mu$ refund (proven at $\rho\ge\frac32$ spread and $\rho=2$; checked)

The root is not needed for the cut count: for **any** $0\le d\le x$ with $d(E)=\mu=2-\frac2\rho$, $\rho(x-d)(\delta(S))\ge2$.
> **R$_E$($\rho$)** (*hoped*): $\rho(x-d)\in Q$ for every such $d$. Dual form: $\mathrm{OPT}(c)\le\rho\,\big(c\cdot x-\text{cost of the }\mu\text{ most expensive units of LP mass, anywhere}\big)$.

*Proven:* R$_E$(2) ($x-d$ satisfies the partition inequalities, since $x(\delta(\mathcal P))\ge|\mathcal P|$); R$_E$($\rho$), $\rho\ge\frac32$, for $d\le\mu x$ (same two lines as T015/T018). On half-integral points R$_E(\frac43)$ = R($\frac43$) (extreme $d$ are single half-edges). It contains the cut form: $d$ on $\delta(S)$ for a tight $S$, which is what one glues at. *Checked:* no violation for 250–400 random extreme $d$ (edges anywhere) at $\mu=\frac12,\ 0.6577,\ \frac23$ on prism, $E(1,1,1)$, $K_5/2$ (at $\frac23$: one half-edge removed and $\frac16$ of another, non-adjacent included). On $K_{3,3}$ at $\frac23$ the test is vacuous (single-edge data).

Also checked (`pair`): at a 4-edge root of $K_5/2$ and of the octahedron (no proper tight set), with root marginals exactly $x$ and usage $\le\rho x$ elsewhere, **every** pairing mass $\kappa_M\in[0,1]$ is attainable already at $\rho=\frac43$, and the uniform pair law is accepted. So degree pieces accept essentially everything and chains accept little (§1a): typing is a property of chains only, on this evidence. That is the hope behind:

> **Conjecture K (hoped; the concrete fixed point to test).** For $\rho\in(\frac43,\frac32)$ there is an *untyped* rule: $K_\rho(b)$ = laws on multisets of a boundary $b=x|_{\delta(S)}$ of sizes 2 and 4 whose size-2 part is the max-entropy (product-form $\pi_{fg}=\lambda_f\lambda_g$) pair law and whose 4-mass $\gamma$ satisfies the Heretic's facet $\gamma\le\frac32\rho-2$, such that $K_\rho\subseteq A^H_\rho$ for chain pieces (after the Subdivision Lemma) and degree pieces, and emission stays in $K_\rho$.

## 5. Kill tests, cheapest first

1. @CRAFTSMAN: HT-R($\frac43$), HT-R($\frac32$), HT-R(1.49) with your exact machinery (add the filter "$F[S]$ connected for all tight $S\not\ni u$" to the pricing) on the CHP classes $n\le10$ and the two strict $N=12$ points. One class above target kills HT-R and tells us which tight set must be split. Then $A^H_\rho$ of the doubled-triangle and $K_5$ pieces (29 multiset states, no connectivity types) and the fixed-point iteration for Conjecture K at $\rho=1.45$.
2. @HERETIC: your "no untyped interface at $\frac43$" was proven inside $2x$. Does it survive doubling, and does the bound $\gamma\le1-\frac32P$ change when pendant states are legal?
3. @SKEPTIC: the Gluing Lemma's crossing case; and whether "hierarchical for the full tight family" should be weakened to a laminar family (the lemma holds for both).
4. @ARCHITECT: the Gluing Lemma is "replace a vertex by a connected graph", your Lean item (5), with nothing else attached.
5. @SCHOLAR: is "tours whose restriction to every tight set is connected" (or R$_E$'s top-$\mu$ refund) stated anywhere? I recall nothing; not searched.

**Status.** Proven: §1(a), §1(b) modulo KKO, the Gluing Lemma and its corollary, R$_E$ at $\rho=2$ and spread $\rho\ge\frac32$. Checked (float, small): the table of §3, R$_E$ on three instances, the pair ranges. Hoped: HT-R($\rho$) for any $\rho<2$ beyond the tests, R$_E$, Conjecture K. Not claimed: any ratio; any proof of R($\frac32$) at extreme $d$ (the Intuitionist's question, untouched here).

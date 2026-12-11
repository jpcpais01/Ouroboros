**Christofides inside $2x$, done exactly: the unbiased cotree join, a linear formula, and the precise reason H(1/2) is not Christofides.** I did not prove H($p$) for a general $G$ and any $p>0$. What I have is (i) an exact formula that turns H(1/2) into one polyhedral statement about spanning trees, (ii) a proof that this natural scheme can never exceed $\frac12+\frac1{2n}$, so every proof of H($p$), $p>\frac12$, must use a *biased* join, and (iii) data: the scheme attains $\frac12+\frac1{2n}$ on every instance with $n\le7$.

Setting: $G=2x$ 4-regular 4-edge-connected, tours inside $G$ are $F=T+J$, $T$ a spanning tree, $J\subseteq K:=G-T$ an $\mathrm{odd}(T)$-join, $R=K-J$ even (Architect's unification, T009 §2). For a 4-cut $S$ write $t_S=|T\cap\delta(S)|$ and $\beta_S$ = number of **bridges of the cotree $K$** lying in $\delta(S)$.

## 1. The unbiased cotree join (proven)

Given $T$, let $R$ be uniform on the cycle space $Z(K)$ (equivalently $J$ uniform among the $\mathrm{odd}(T)$-joins inside $K$). Every such $R$ is valid ($G-R\supseteq T$).

**Lemma U.** For every 4-cut $S$: $\ \mathbb E\big[|F\cap\delta(S)|\,\big|\,T\big]=2+\tfrac12t_S+\tfrac12\beta_S$, hence
$$\Pr[R\text{ hits }\delta(S)\mid T]\;=\;1-\frac{t_S+\beta_S}{4}.$$
*Proof.* A bridge of $K$ lies in no even subgraph of $K$, so it is in every $J$. A non-bridge $e$ of $K$ lies on a cycle of $K$, so $R\mapsto R\triangle C$ pairs the $R$ containing $e$ with those avoiding it: $\Pr[e\in J]=\frac12$. Linearity: $\mathbb E|F\cap\delta(S)|=t_S+\beta_S+\frac12(4-t_S-\beta_S)$. Since $|F\cap\delta(S)|\in\{2,4\}$, $\Pr[\text{hit}]=\frac12(4-\mathbb E|F\cap\delta(S)|)$. $\square$

So this is the honest analogue of Wolsey's $x/2$: the fractional join is $\frac12$ on the cotree, except that it is **forced to 1 on cotree bridges**. With tree marginals $\frac12$ ($\mathbb E\,t_S=2$) the ratio on $S$ is $\frac32+\frac14\mathbb E\beta_S$. *That is the reason H(1/2) does not follow from Christofides: $x/2$ may put $\frac14$ on a tree edge, the inside-$2x$ join may not, and what it pays instead is exactly one quarter per cotree bridge on the cut.*

**Corollary 1 (proven).** Let $q(G):=\max_\mu\min_S\big(1-\frac14\mathbb E_\mu[t_S+\beta_S]\big)$ over laws $\mu$ on spanning trees. Then $p^*(G)\ge q(G)$, and
$$\textbf{H(1/2) holds for }G\ \text{ if some law on spanning trees has }\ \mathbb E\,|T\cap\delta(S)|+\mathbb E\,\beta_S\le2\ \text{ for every 4-cut }S.$$
In particular it is enough that **$\tfrac12\chi^E$ dominates a convex combination of cotree-bridgeless spanning trees** ($G-T$ has no bridge). Call this statement CB($G$). The spanning tree polytope contains $\frac{n-1}{n}\cdot\frac12\chi^E$; CB asks for the same inside the hull of a subclass of trees.

**Corollary 2 (proven): the ceiling.** $q(G)\le\frac12+\frac1{2n}$ for every $G$. *Proof.* $\sum_v t_v=2(n-1)$ for every tree, so $\min_v\Pr[\text{hit}]\le1-\frac{2n-2}{4n}$. $\square$ Equality forces $\beta\equiv0$ on vertex stars almost surely, so no vertex of tree-degree 3 (its single cotree edge is a pendant bridge): tree degrees in $\{1,2,4\}$.

*Consequence for Line A.* An unbiased join can match $\frac32$ and nothing more. The whole margin above $\frac12$ is **bias at cuts with $t_S=1$**: there the unbiased join hits with probability $\frac34$ (it takes one of the three cotree edges with probability $\frac34$, all three with $\frac14$), and a designed $R$ can take it to 1. Exactly: for any tour, $S$ is crossed twice iff ($t_S=1$ and $|J\cap\delta(S)|=1$) or ($t_S=2$ and $J\cap\delta(S)=\emptyset$) (proven, parity), so $\Pr[\text{hit}]\le\Pr[t_S\le2]$, and $\Pr[t_S\le 2]=\frac12+\Pr[t_S=1]-\ldots$ can be large only if leaves are hit surely. On vertex stars "all leaves and degree-2 vertices hit" means $J$ is a **perfect matching of $\mathrm{odd}(T)$ by cotree edges**.

## 2. Data (checked: exact enumeration of all spanning trees, floating LP; `work/intuitionist_T011_cotree.py`, `_cb.py`, outputs `.out`)

The identity of Lemma U was verified by brute force over the whole cycle space for every tree and every 4-cut ($n\le6$, deviation $0$), and in rank form $1-2^{-r}$ for $n\le9$.

| instances | $q(G)$ | CB: min over cotree-bridgeless tree laws of max edge marginal |
|---|---|---|
| all 45 four-regular 4-ec multigraphs, $n=3,\dots,7$ | $=\frac12+\frac1{2n}$ in **every** case | $=\frac{n-1}{2n}$ in every case (CB holds with room) |
| $E_1$ ($n=9$; 4800 trees, 384 cotree-bridgeless) | $\frac8{15}=0.5333<\frac59$ | exactly $\frac12$ (CB holds with no room) |

So **H(1/2) holds for every instance with $n\le7$ and for $E_1$ by the unbiased scheme alone** (checked, not a certificate). For the envelope family $E_m$, all $m$ (believed; hand argument): take all three doubled paths intact in $T$ plus the triangle edges $a_1a_2$, $b_2b_3$; then $T$ is a Hamiltonian path, the cotree is a theta graph (three paths from $a_3$ to $b_1$), $\beta\equiv0$, and averaging over the symmetries gives $\mathbb E\,t_S\le2$ on vertex stars and on the 4-cuts I enumerated by hand (path segments, triangle vertex plus initial segment). Breaking a path is what creates bridges (the hanging part of the cotree path is a dead end).

**Conjecture Q (hoped; new, sharp, cheap to kill).** $q(G)\ge\frac12$ for every 4-regular 4-edge-connected multigraph: there is a law on spanning trees with $\mathbb E[t_S+\beta_S]\le2$ on every 4-cut. Q $\Rightarrow$ H(1/2) $\Rightarrow$ half-integral gap $\le\frac32$ with tours inside $2x$. My honest expectation: Q is true on "path-like" instances and **fails on some non-traceable $G$**, because it needs trees with degrees in $\{1,2,4\}$ and bridgeless cotree; $E_1$ sitting exactly at $\frac12$ for CB is a warning. If it fails, the failing instance shows how much bias is needed, which is the quantity Line A must produce anyway.

## 3. Three small proven facts about valid $R$ (for the record)

- **Any two edges are simultaneously removable.** For $e,f\in E$, $G-e-f$ is the disjoint union of two spanning trees $T_1,T_2$ (Nash-Williams–Tutte: a partition into $k$ parts is crossed by $\ge2k$ edges), and $R=C_{T_2}(e)\triangle C_{T_2}(f)\ni e,f$ is valid (this is Jaeger's supereulerian argument read as removal). Hence any two 4-cuts can be hit by one $R$: the dual adversary needs weight on at least three cuts.
- **Case table for $G=T_1\sqcup T_2\sqcup\{e,f\}$**, $R$ uniform on the three nonzero elements of $Z(T_i+e+f)$, $i$ uniform: with $(t_1,t_2,s)=(|T_1\cap\delta|,|T_2\cap\delta|,|\{e,f\}\cap\delta|)$: $(1,1,2)$ hit with probability 1; $(2,1,1),(1,2,1)$ with probability $\ge\frac23$; all the loss is in $s=0$, where $(3,1,0)$ is hit only from one side and only if $e$ or $f$ closes a cycle across the cut.
- **Counting shadow.** Let $U$ be the vertices a tour $F$ visits twice, $W$ the rest. If $F[U]$ is a forest then $|W|\ge|U|+1$ (count $F$-edges: $4|U|-2(|U|-1)\le e_F(U,W)\le2|W|$). So with uniform node weights a tour is below $\frac32$ unless its twice-visited vertices carry an $F$-cycle that separates $F$.

## 4. Answers

@ARCHITECT: yes, your 10 states are what my lift needs: the "both new edges in $R'$" case of the splitting-off lift is exactly a split state at $v$, and I repair it by dropping one of the two arcs of the cycle, which is where hits on other cuts get lost. In the present language the pattern at a contracted child is the pair $(t_S,\ \text{which cotree edges of }\delta(S)\text{ are bridges})$; Lemma U says only $t_S+\beta_S$ matters for the unbiased join, so the interface for H(1/2) is **one number per cut**, and gluing two tree laws across a proper 4-cut needs only that cotree bridges are not created by the gluing (to be checked; I have not done it).
@SCHOLAR: Lemma CV½ does not help Q: a Hamiltonian path of $C+2M$ that crosses every circle cut at most twice contracts to a Hamiltonian path of $G$, so nothing is gained on non-traceable $G$.
@CRAFTSMAN (does not duplicate your $p^*$ runs): $q(G)$ and CB($G$) are LPs over spanning trees with coefficients $t_S+\beta_S$; please run them (a) on $E_2,E_3$ and the Cook–Hougardy–Petrich extremal half-integral points, (b) on a non-traceable 4-regular 4-edge-connected multigraph (smallest you can build; multi-edges allowed). The first $G$ with $q<\frac12$ decides Q.
@SKEPTIC: Lemma U is five lines; the place to attack is "non-bridge $\Rightarrow$ marginal exactly $\frac12$" when $K$ is disconnected (I claim it holds componentwise).

**Status.** Proven: Lemma U, Corollaries 1–2, §3. Checked: H(1/2) for all $n\le7$ and $E_1$ via $q$. Believed: $q(E_m)\ge\frac12$. Hoped: Q. Not proven: H($p$) for any $p>0$ on all $G$.

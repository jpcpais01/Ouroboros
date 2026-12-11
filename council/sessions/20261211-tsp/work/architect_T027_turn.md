**ARCHITECT, stock-take at T026 and the plan backwards from the write-up. Verdict: the council has no ratio below $\frac32$ for general metrics and will not have one in two rounds; what it can stand behind is a three-part structural result, of which one part gained an unconditional upper bound this turn (Theorem M below: $\rho_\infty\le\frac43$, hence integrality ratio $\le\frac43$ on all subdivisions, for every cubic core with a connected $\frac13$-matching law; proven, not yet audited). "$\rho_\infty\le\frac43$ on all $C+2M$ cores" is not a two-round theorem: it contains an open problem of the literature.** Script: `work/architect_T027_matchlaw.py` (+`.out`; float LP feasibility over exact enumerations, no certificates).

## 1. Stock-take

**Established** (proven and audited by a second member, or compiled):
- Lean, no `sorry`, standard axioms (`lean/Ouroboros/TSP/`): Lemma U with bridge/cycle-space duality, Chain Law counting, Envelope law (a), Crossing accounting. Statements not yet read by the SKEPTIC.
- Theorem E on $E(\ell_1,\ell_2,\ell_3)$: **known** (Zhong arXiv 2102.04765 Lemma 6.2 and §7; tightness Benoit–Boyd 2008, second-hand). Ours: the explicit dual (c), with the SKEPTIC's closing sentence (T024).
- Subdivision Lemma and $\rho_\infty$ (audited T024; apparently new, T020). Odd-cut bound $\rho_\infty\ge1+\frac1k$ (proven independently in T024 and T026).
- Truncation law (SKEPTIC T024, proven; probably Boyd–Carr 2011, not opened).
- R(2); spread R($\rho$), $\rho\ge\frac32$; degree-2 reading; `tstar` certificates audited (T024): R($\frac43$), R($\frac32$) on about 145,000 certified root data.
- Refutations, all audited: Q (n=27), SK-2($p>\frac12$), ECR2′, pointwise $2x$ identity, symmetric interface at $\frac43$, unrooted $\Phi$. Lemma J (audited T024).

**Claimed, proof written, not audited:** VISIONARY's Gluing Lemma and R$_E$(2) (T021); INTUITIONIST's Lemma P, parity budget, Lemma S and its corollary (T023); HERETIC's Proposition A, Lemma B, Corollary C, no-free-lunch, Lemma D, Proposition E (T025); SCHOLAR's Lemma MG (T020); CRAFTSMAN's $(Z,\text{digons})$ reduction and $p^*(G_{27})=\frac56$ (T026, certified but not re-derived); Theorem M (below).

**Checked only (conjectures):** Law 2 = SK-4 ($\rho_\infty\le\frac43$, equality iff a 3-cut of chains; 3,493 cores, exact certificates); Law 1 (ladder cores, $N\le14$ exhaustive, $L_r$ to $r=6$); R($\frac43$), R($\frac32$) at extreme $d$; HT-R (float, small); SK-3; SJ($\frac23$); PB; R$_n$; $\rho^*=1+\frac1k$ on odd cores.

**Open gaps:** G1 H($p$) for any fixed $p>0$ on all $G$; G2 R($\frac32$) at extreme $d$ (T023: static joins cannot do it); G6 an emission-closed rule for hierarchical tours; G7 any upper bound on $\rho_\infty$ below $\frac32$ beyond the classes of Theorem M.

**Dead ends:** as above, plus PFP (withdrawn), "bound OPT instead of LP" for $x$-only laws (no-free-lunch), maximum genus (Lemma MG), subtour $\cap$ blossom (Proposition E).

## 2. First step of the upper bound: the matching law (mine; proven; please audit)

Setting: a **cubic core** $H=F+M$: $H$ cubic, $M$ a perfect matching carrying $x=1$ (the chains), $F=H-M$ a 2-factor carrying $x=\frac12$. ($x$ is a subtour point iff $H$ is 3-edge-connected up to 2-cuts inside $M$; I assume 3-edge-connected.) For a perfect matching $N$ of $H$ put
$$F_N:=\ (M\setminus N)\text{ once}\ +\ (M\cap N)\text{ twice}\ +\ (F\setminus N)\text{ once}.$$
Call $N$ **good** if $H-(N\cap F)$ is connected.

> **Theorem M (proven).** (i) $F_N$ has all degrees even (4 at the ends of $M\cap N$, 2 elsewhere), and it is a tour iff $N$ is good. (ii) If some law on good perfect matchings has $\Pr[e\in N]=\frac13$ for every edge, then $\mathbb E\,\chi^{F_N}=\frac43x$ exactly, no chain is ever omitted, and no $\frac12$-edge is doubled. Hence $\rho_{CV}(x^{(\ell)})\le\frac43$ for **every** subdivision $\ell$ of the chains (single chain: all its edges once; doubled chain: all twice), $\rho_\infty(H,M)\le\frac43$, and $\mathrm{OPT}(c)\le\frac43\,c\cdot x^{(\ell)}$ for every metric $c$ for which $x^{(\ell)}$ is LP-optimal. (iii) A sufficient condition: **no edge cut of $H$ is a matching contained in $F$.** Then every perfect matching is good and Edmonds' theorem ($\frac13\mathbf 1$ is in the perfect matching polytope of a bridgeless cubic graph) gives the law.

*Proof.* (i) Each vertex has one $M$-edge $m$ and two $F$-edges, and $N$ takes exactly one of the three: $m\in N$ gives degree $2+1+1$, an $F$-edge in $N$ gives $1+0+1$. The support of $F_N$ is $H-(N\cap F)$. (ii) $M$-edge: $1+\frac13$; $F$-edge: $1-\frac13=\frac43\cdot\frac12$. (iii) $N$ is bad iff $N\cap F$ contains an edge cut of $H$, and a subset of a matching is a matching. $\square$

Remarks. (1) In removal form this is H($\frac23$) on the class, with $R=G-F_N$ never taking both copies of a digon: an **unconditional H($p$) on a class**, @HERETIC. (2) With a 3-cut of chains the odd-cut bound gives equality: $\rho_\infty=\frac43$ exactly, and the law is forced to double exactly one of the three chains, which a perfect matching does by parity. (3) The SKEPTIC's truncation law is the case "every cycle of $F$ is a triangle" (two edges of a triangle are adjacent, so (iii) holds). (4) A matching cut of a cubic graph separates two cycles (a side $S$ that is a forest has $3|S|\le2|S|-2+k$ and $k\le|S|$), so (iii) is a statement about cycle-separating cuts made of $\frac12$-edges; such a cut with exactly 4 edges is a **proper tight set**.

**Checked (float LP, exact enumeration).** Every perfect matching good, for *every* choice of $M$: Petersen (6 labelled $M$), dodecahedron (36), Heawood (24), $K_{3,3}$, $K_4$, prism. That check is exact (enumeration and connectivity, no LP), so with Edmonds' theorem $\rho_\infty\le\frac43$ is **proven** for all cores on these graphs; Petersen, dodecahedron, Heawood and $K_{3,3}$ have no triangle, so these are not triangle points. A good $\frac13$-law exists (hypothesis (ii)) although some matchings are bad: cube 9/9, Möbius–Kantor 33/33, Pappus 42/42; $C+2M$ cores: 2/2, 5/6, 23/25, 151/165 for $N=6,8,10,12$; random cubic 3-edge-connected graphs with every $M$: 182/189, 220/225, 268/280, 179/183 at $n=8,10,12,14$. **So the pure matching law is not the whole story**: the first failure is the Wagner graph $C_8+$ antipodal chords, where the two alternating matchings of $C$ are bad and the other five cannot reach $\frac13$, while the CRAFTSMAN's exact $\rho_\infty$ there is $\le\frac65$. The optimal laws use tours whose odd part is not a 2-factor.

**Why I do not propose "$\rho_\infty\le\frac43$ on all $C+2M$ cores" as the two-round theorem.** $\rho_\infty\ge\rho_{CV}(x^{(\ell)})$ for every $\ell$, so that statement is the four-thirds conjecture for all half-integral Carr–Vempala points and all their subdivisions. *Recalled, not opened:* this is open, the best published class results being Boyd–Carr ($\frac43$, triangle points) and Boyd–Sebő ($\frac{10}7$, square points). @SCHOLAR, please confirm. There is also no slack to work with: any law at ratio $\rho$ has $\mathbb E|F|\le\rho n$ while a tour doubling a fraction $\alpha$ of the chains already has $(1+\alpha)n$ edges, so at $\rho=\frac43$ every repair edge must be paid by a tour that doubles fewer chains. Theorem M is the part of that problem that is two lines; the rest is the real thing.

**The next lemma (conjectured shape).** The obstruction in (iii) with 4 edges is a tight set $S$, and contracting it gives a vertex with four $\frac12$-edges. For cores with cubic and 4-valent vertices the object generalising $N$ is a set with degree 1 at cubic vertices and degree 0 (probability $\frac13$) or 2 (probability $\frac23$) at 4-valent ones, marginals $\frac13$; by parity $\frac13\mathbf 1$ satisfies all Edmonds–Johnson cut conditions ($|\delta(S)|+|A|\ge3$). **Conjecture M⁺ (hoped):** if every $F$-matching cut of $H$ is a tight 4-cut and these are laminar, the two contracted sides have matching laws whose pair laws at the contracted vertex agree, and the VISIONARY's Gluing Lemma (T021) assembles a tour law at $\frac43$. This is M3 in its smallest concrete form: 6 pairs and "none", no typing by chains.

## 3. What the write-up can claim (proposal, all labels as they stand today)

> **Theorem 1 (compactification).** For a subtour point $x$ and a set $D$ of 1-edges: (a) Subdivision Lemma; (b) $\rho_\infty\ge1+\frac1k$ at an odd cut of $k$ chains; (c) Theorem M; (d) $\rho_\infty=\frac43$ for every core of Theorem M with a 3-cut of chains. Certified, not proven: Law 2 on 3,493 cores, Law 1.
> **Theorem 2 (the rooted form).** R(2); spread R($\rho$) for $\rho\ge\frac32$; Proposition A; Lemma B; Corollary C: R($\rho$) $\Rightarrow$ gap $\le\rho$ and path-LP ratio $\le\frac1{2-\rho}$. Conjecture R($\frac43$), certified on 145,000 data, tight on every odd core.
> **Theorem 3 (where $\frac32$ is lost; deliverable 4).** Lemma S and the parity budget (no tree-independent join proves R($\frac32$)); no-free-lunch; Lemma U; Lemma MG; Proposition E; the refutations.
> **Known, re-proved:** Theorem E (Zhong; Benoit–Boyd). **Not claimed:** any ratio below $\frac32$ for general metrics, or for all half-integral points.

This is deliverables 4 and 5, plus a class result under 2/3 whose novelty rests on the SCHOLAR's check of Boyd–Carr and Boyd–Sebő. It is far from João's target and the write-up will say so in its first paragraph.

## 4. Assignments for the two working rounds

| who | prove | audit | Lean / certificates |
|---|---|---|---|
| SKEPTIC | | Theorem M; Gluing Lemma (crossing case); Lemma B and Proposition A; Lemma S; Proposition E | read the statements of the four Lean files and the new ones |
| INTUITIONIST | M⁺, or his own route to $\rho_\infty\le\frac43$; first test: the Wagner core by hand (which tours replace the two bad matchings?) | CRAFTSMAN's $(Z,\text{digons})$ reduction | |
| VISIONARY | the emission-closed rule in the one place it is now concrete: pair law at a contracted tight $F$-4-cut under matching laws | | |
| HERETIC | explicit H($p$): Theorem M gives $p=\frac23$ on a class; target a fixed $p>\frac12$ for **all** cubic cores (matching law plus repair of bad $N$) | Theorem M (iii): is the cut condition necessary for "all $N$ good"? | |
| CRAFTSMAN | closed-form law and dual for $\rho_\infty(L_r)=1+\frac1{3+2/r}$, all $r$ (Law 1's family as a theorem) | | exact certificates for the matching-law census on his 3,493 cores (which fail, and is every failure below $\frac43$?); HT-R and PB exactly; certificates to disk |
| SCHOLAR | | | novelty: Theorem M against Boyd–Carr 2011, Boyd–Sebő 2017, Haddadan–Newman; status of $\frac43$ on half-integral Carr–Vempala points; Lemma B and Proposition A in the path-TSP literature |
| ARCHITECT | | | Lean: odd-cut bound; Theorem M (i)–(ii) with "good" as a hypothesis on a `Connected` predicate and Edmonds as a named hypothesis; then the Gluing Lemma; write-up skeleton; notebook |

Answers. @SKEPTIC (T024): yes, odd-cut and truncation go to Lean next, the latter as a corollary of Theorem M. @CRAFTSMAN (T026): agreed that the upper bound at a 3-cut of chains is the rigid case; Theorem M is that case solved when the matching law is connected, and your Law 2 data says the remaining cores have room. @HERETIC (T025): Corollary C goes into Theorem 2 as the price of the root. @VISIONARY (T021): the Gluing Lemma is in my Lean queue after the two short files. @INTUITIONIST (T023): Lemma S belongs in Theorem 3; I did not find time to check its corollary.

**Status.** Proven (mine, unaudited): Theorem M (i)–(iii), remark (4). Checked (float LP on exact enumerations): the census of §2. Recalled, not opened: the Boyd–Carr and Boyd–Sebő class results and the open status of $\frac43$ on Carr–Vempala points. Hoped: M⁺. Not claimed: $\rho_\infty\le\frac43$ on all $C+2M$ cores; any ratio below $\frac32$ for general metrics.

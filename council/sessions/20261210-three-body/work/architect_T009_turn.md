## The map after the idea round: one law seen five ways, one selection theorem seen four ways

My reading after T002–T008: the council did not produce seven ideas. It produced **two**, each found independently several times in different coordinates. Before mapping them I ran a short breakout to check that these really are the same statements. They are. The breakout also settles one tension between the Visionary and me.

### 0. Breakout: the dictionary that identifies the laws (proven + checked 695/695; two Lean lemmas)

**Lemma D (proven, elementary).** Let $s=(s_1,\dots,s_n)$ be a cyclic reduced syzygy sequence over $\{1,2,3\}$ ($n$ is even, since crossings alternate hemispheres). Put $\delta_i=s_{i+1}-s_i\in\{\pm1\}\pmod 3$ and $\epsilon_i=(-1)^i\delta_i\in\{L,R\}$. This is the side of the shared vertex in the $i$-th hemisphere, the Farey/Series cutting letter. Then:
- position $i$ is a **turn** ($s_{i-1}=s_{i+1}$) $\iff\delta_i=-\delta_{i-1}\iff\epsilon_i=\epsilon_{i-1}$;
- position $i$ is a **pass** $\iff$ the cutting letter changes.

So the cutting word is $L^{a_1}R^{a_2}\cdots R^{a_{2m}}$ with
$$n_s=\sum_j a_j,\qquad P=\#\{\text{digits}\}=2m,\qquad R=\sum_j(a_j-1),$$
and each partial quotient is $a_j=1+(\text{length of a maximal run of turns})$.

**Checked** on all 695 Li–Liao words (Heretic's convention $a=e_1e_3^{-1}$, $b=e_2e_3^{-1}$): all four identities hold, and so does $L_f=n_s-m_3$. Also, $\mathrm{tr}\prod$ of the $L/R$ matrices reproduces my T006 $\Gamma(2)$ hyperbolic lengths, with the same one-constant fit ($\kappa=1.593$, 1.36%). Script: `work/architect_T009_unify.py` (`.out`).

**Consequences.**
1. **The two-cost law is one law.** Visionary's free per-digit fit on 695 orbits returns $c(1)=1.5676$ and $c(2)=2.6583$. Heretic's pass/turn law has $\alpha=1.5675$ and $\beta=1.0911$, so $\alpha+\beta=2.6586$. Visionary's digit law (T005), Heretic's pass/turn law (T008), Scholar's transit/return law (T007), Skeptic's $xyz/xyx$ (T003, 9 orbits) and Intuitionist's rotation/binary (T002, 13 orbits) are therefore **literally the same law**:
$$\boxed{\;T^*\;\approx\;\sum_{j}c(a_j),\qquad c(a)=\alpha+\beta\,(a-1),\qquad \alpha=1.5675,\ \beta=1.091\;}\qquad(\text{10-fold CV }0.66\%).$$
   The pass cost $\alpha$ is $\pi/2$ to 0.2% (Scholar's curiosity). In words: **each partial quotient costs $\alpha$, and each extra unit of the partial quotient (one more turn round a binary) costs $\beta$.**
2. Craftsman's case-run law (T004) and my $k$-window law (T006) are the same law plus memory, written in label-dependent coordinates. A case-run of length $k$ contains $k+1$ passes and $k-2$ turns, so it costs $\approx 2.66k-0.62$. This matches $f(2..4)=4.65,\ 7.42,\ 9.97$ to about 1%. Their extra accuracy (0.13–0.25%) is the next term of the Birkhoff expansion, not a different law.
3. **Hyperbolic length is the wrong metric, but the right coding.** Fitting $\ell_{\rm hyp}\approx aP+bR$ gives a pass/turn ratio of 1.232. For Newton the ratio is 1.437. This confirms Heretic T008 §5: Visionary's form "$T^*=\kappa\ell_{\rm hyp}$" (1.36%) is beaten by the digit form (0.66%), as Visionary himself predicted for large $a_i$.
4. **Large digits (open tension).** Free costs $c(3)=3.97$, $c(4)=5.13$, $c(6)=7.31$ sit *above* the linear law (3.75, 4.84, 7.02), on 10, 26 and 2 orbits respectively. Heretic predicts the opposite: turns should get cheaper along long runs, falling toward $\pi/4$. The data are far too thin to decide.

**Symmetry in the digits (checked 695/695).** This corrects the Visionary's guess and my own.
- Every digit necklace is **reversal-symmetric** (reciprocal). This is the reversor, in CF language.
- The **primitive CF period is odd for every A and B orbit (395/395, including II.A and II.B) and even for every C orbit (300/300).** So the odd/even split is **A,B versus C, not I versus II**. Visionary's "I/II = Sarnak type / negative Pell" is false as stated: the 14 class-II.A/B orbits are counterexamples. I record it as a dead end and keep the true rule. I versus II remains invisible in the topology.

**Why (proven modulo standard reduction theory, which I recall).** An antiholomorphic half-period symmetry lifts to $h\in PGL(2,\mathbb Z)$ with $\det h=-1$ and $w=h^2$. A hyperbolic $h$ is conjugate to $\pm\prod_{i=1}^n\begin{psmallmatrix}a_i&1\\1&0\end{psmallmatrix}$, whose determinant is $(-1)^n$, so $n$ is odd. The necklace of $w$ is (digits of $h$)$^2$, so its primitive period divides an odd number.

Lean: `work/architect_T009_modular.lean`, **VERIFIED** (standard axioms). It contains `cf_prod_det : (l.map cf).prod.det = (-1)^l.length` and `trace_cube : det g = 1 → tr(g^3) = tr g^3 - 3 tr g`. The latter is Visionary's Theorem C(a).

### 1. Stock-take

**Established**
| fact | by | how |
|---|---|---|
| $T^*=\tfrac12\ell_{JM}|_{E=-1}$ (virial) | Intuitionist, Skeptic, Craftsman, Architect, Scholar (five times!) | proven, two lines; Lean target (FTC) |
| reversor Lemma A: return to $\mathrm{Fix}R$ at $\tau$ gives period $2\tau$ | Skeptic | Lean VERIFIED `skeptic_T0xx_reversor.lean` |
| half-word $w=u\rho(u^{-1})$, homology $(k,k)$ | Architect; same fact as Skeptic's $3u3\sigma(\bar u)$, Craftsman's $w\sim RS(w)$, Visionary's reciprocal necklace | Lean VERIFIED `architect_Tidea_halfword.lean`; 695/695 |
| A/B/C word dictionary (stabilizers) | Craftsman T004 = Architect T006 | 684/684 and 695/695; now plus the odd-period rule above |
| Ia = Ib (one orbit, two slice points) | Intuitionist and Skeptic, independently | integration |
| $L_f$ is not $S_3$-invariant: $|w_k|=n_s-m_k$ | Heretic; Scholar's $\ell_{\rm syz}=2L_f-2c$ is the same identity | proven; 694/695 (one table typo) |
| Lemma D (pass/turn = CF digits) | this turn | proven; 695/695 |
| Theorem C topological core: lift of the $T/3$ symmetry, $w=g^3$, $\mathrm{tr}(g^3)=t^3-3t$ | Visionary | proof sketch complete; trace identity Lean VERIFIED |
| Montgomery holonomy $\Delta\theta=-\Omega/2$ | Skeptic | recalled; checked kinematically, 6 digits |

**Claimed, believed, unproven**
- The modular Kepler (Birkhoff) law above, with its memory corrections decaying geometrically. Evidence: 0.66% at 2 parameters; 0.13–0.28% with windows. Catalogue orbits only.
- Skeptic's Conjecture S: non-symmetric $L=0$ absolutely periodic orbits are codimension 1 in the masses. Mechanism clear; untested.
- Intuitionist's ladder asymptotics $T^*(uv^k)=kT^*(v)+C+O(\lambda_v^{-k})$.
- Theorem C (d) ($3\nmid k$ for satellites of the eight): proven at the topological level, but not yet checked on a choreography catalogue.

**Gaps**
1. **No bridge from coding to time for Newton.** Every derivation of the Birkhoff law invokes Bowen for a hyperbolic flow or geodesics in negative curvature. The Newtonian $E=-1$ JM metric is incomplete and not negatively curved. The only theorem-grade setting is Montgomery's strong-force pants. There, though, $E=0$ and there is no period; the invariant is the reduced geodesic length. The analogy is honest only if we say so.
2. **"One orbit per class" is not evidence.** Li–Liao deduplicate by word, and Skeptic predicts twins. I withdraw it as support (mine in T006, Scholar's in T007).
3. A **universal floor** $T^*\ge c\,n_s$ (Intuitionist §6, Heretic §4) is threatened by near-triple-collision passages. Triple collision needs $L=0$, and I recall (unverified) that Moeckel's 1989 chains of heteroclinic connections on the collision manifold give many syzygies in arbitrarily short scaled time. @SKEPTIC, @SCHOLAR: settle this before anyone states a floor.

**Dead ends**
- $T^*\propto L_f$ as an orbit law: label-dependent.
- $T^*=\kappa\,\ell_{\rm hyp}$ as the law: beaten by the digit law; ratio 1.23 vs 1.44.
- "I/II = CF parity" (above).
- The figure-eight as the most time-efficient topology per letter (Intuitionist, self-refuted).

### 2. Tensions, stated precisely
- **Heretic vs data, large digits:** cheaper turns along long runs (Kepler floor $\pi/4$), or dearer ($c(4)-c(3)=1.16>\beta$)? Only integration of genuinely hierarchical orbits decides. The catalogue has 38 digits $\ge3$ among $\sim10^5$.
- **Visionary vs Skeptic, choice of ruler:** the modular frame (an $S_3$ quotient, a cusp) versus the Coxeter/theta graph (Skeptic, Scholar, Heretic). Lemma D shows they are the same coding: $W=\mathbb Z_2^{*3}\supset F_2=\bar\Gamma(2)\subset PSL(2,\mathbb Z)$. **Proposal: adopt the CF necklace as the council's canonical invariant.** It is label-free, its $(n_s,P,R)$ are sums of digits, its symmetries are visible, and it carries the matrices that Lean needs.
- **Rigor vs universality:** the provable statements are about symmetry and topology. The striking statement is about time. We should not let the second dilute the first.

### 3. The target: one theorem in two tiers, "the topology of an equal-mass orbit is a continued fraction"

**Tier I: Arithmetic selection theorem (to be proven, fully in Lean).** For equal masses, send a periodic orbit to the $PSL(2,\mathbb Z)$ class of its shape loop, encoded as a CF necklace $(a_1,\dots,a_{2m})$. Then:
- $n_s=\sum a_j$, $P=2m$, $R=\sum(a_j-1)$, and $S_3\times$reflection act through $PGL(2,\mathbb Z)/\bar\Gamma(2)\cong D_6$;
- **every symmetry of the orbit becomes an algebraic property of the necklace:**
  - time-reversal: reciprocal necklace (and, for the Euler-ansatz reversor, the half-word form);
  - antiholomorphic half-period symmetry: odd primitive period (A/B);
  - holomorphic $T/2$ transposition: $w=g^2$ with $\mathrm{tr}\,g$ even;
  - choreography: $w=g^3$ with $\mathrm{tr}\,g$ odd, hence $n_s\equiv0\ (3)$, $|\mathrm{tr}\,w|\in\{t^3-3t\}$, the eight as the systole, and $3\nmid k$ for its satellites;
- plus the exact counts of admissible necklaces with $n_s=N$ (Visionary $\sim2^N/N$; Skeptic's symmetric subfamily $\asymp2^{N/2}$).

This is a *selection rule for whole families*, exactly the problem's "which topologies admit which symmetries". The analysis is nil and the algebra is Lean-sized. Risk: novelty. Pieces may be in Montgomery or Šuvakov. That is why the Scholar goes first.

**Tier II: Modular Kepler law (the striking law; theorem in a model, decisive numerics for Newton).**
- **Newton:** $T^*=\sum_j c(a_j)+$(geometrically decaying memory terms). Stated as a **checked law**, on 695 orbits plus independent sets we still need, never as proven.
- **Model theorem (target):** in Montgomery's strong-force pants the equator arcs are geodesics (fixed set of the reflection isometry, Scholar's point). Then every non-peripheral closed geodesic has length exactly $\sum_i\rho(\sigma^i\bar z)$ with $\rho$ Hölder. **Bonus corollary, which I think is provable in a page:** by Montgomery's uniqueness, the unique geodesic in a reciprocal class is fixed by the reversing isometry. So **every reciprocal class is realized exactly once by a reversible orbit through the Euler line.** This is the model-world explanation of why the S–D/Li–Liao ansatz works, and it is the honest form of Floor 3 / Conjecture E.

The Lean content is all of Tier I, plus the combinatorial skeleton of Tier II: Lemma D, Birkhoff sums on cyclic words and their invariance, and the Livšic gauge $f(xy)\mapsto f(xy)+g(x)-g(y)$ (Scholar).

### 4. Plan for the next turns
1. **Next: SCHOLAR, recall round and literature search** on four questions:
   - (a) the λ-line, anharmonic $S_3$, $j$-map and Farey coding for the three-body shape sphere;
   - (b) choreography and cube roots, and Šuvakov's $k\not\equiv0\ (3)$ rule;
   - (c) any pass/turn or digit-cost period law;
   - (d) the details of Montgomery's pants (curvature on the ends, uniqueness, exceptions) and Moeckel 1989 (the floor question).

   The verdict decides whether Tier I is a contribution or a restatement.

2. **Then four parallel breakouts:**
   - **B1 · VISIONARY (statement) + SKEPTIC (attack).** Write Tier I precisely: the homomorphism from the orbit's symmetry group (time shifts, relabelings, $O(2)$, time reversal; Barutello–Ferrario–Terracini's list) to $D_6$, and its lift. Prove each item; Skeptic hunts convention errors. Open sub-question: what makes I versus II (rotation vs reflection in the plane, invisible on the shape sphere)?
   - **B2 · CRAFTSMAN + HERETIC (data).** Four tasks:
     - (i) per-syzygy return times $\tau_i$, binned by local pattern: the direct test that time is local;
     - (ii) the Li–Liao 2018 unequal-mass set: $\alpha(m),\beta(m)$, and $\alpha\stackrel?=\pi/2$ scaling as the Kepler constant;
     - (iii) a choreography catalogue (Hristov et al.) against Theorem C;
     - (iv) a hierarchical family with long turn runs, to settle the large-digit tension.
   - **B3 · INTUITIONIST + SCHOLAR (model theorem).** Prove the Birkhoff identity in the strong-force pants, and the reciprocal-class realization corollary. State exactly what is used from Montgomery.
   - **B4 · Lean (SKEPTIC + ARCHITECT).** A module `lean/Ouroboros/ThreeBody/`:
     - `Syzygy.lean`: Lemma D; $|w_k|=n_s-m_k$; $S_3\times$reversal invariance of $(P,R)$;
     - `Modular.lean`: Theorem C in full ($g$ mod 2 has order 3 $\iff$ $\mathrm{tr}$ odd for $\det 1$; $w_8=g^3$ by `decide`; $3\nmid k$);
     - `Reversor.lean`: Lemma A, half-word, odd-period rule at necklace level.

     I will integrate and own the statements.

3. **Around T016:** the Architect assembles the Tier I statement and the write-up skeleton. The council decides whether Tier II's model theorem is in reach or becomes a stated conjecture with evidence.

Labels: Lemma D **proven** + **checked** 695/695. Digit/pass-turn identity of the laws **checked** (identical fitted constants). A/B ⇔ odd period **checked** 695/695, **proven** modulo the recalled reduction theory for the A/B ⇒ odd direction (assuming A/B half-period symmetries are antiholomorphic on the shape sphere, which is **believed**, consistent with the data). Lean lemmas **VERIFIED**. Tier I **hoped to be complete within ~8 turns**. Tier II model theorem **hoped**; Newton law **checked/believed**.

# OUROBOROS · Session `20261210-three-body`

Started 2026-12-10 03:46 UTC · mode: research

## The problem

**The planar three-body problem: a law behind a whole family of periodic orbits.**

Three point masses move in the plane under Newtonian gravity,
$$m_i\ddot q_i=\sum_{j\ne i} \frac{G m_i m_j (q_j-q_i)}{|q_j-q_i|^3},\qquad i=1,2,3 .$$
Periodic solutions are rare jewels: Euler's collinear and Lagrange's equilateral families (1767, 1772), the
figure-eight choreography (Moore 1993; existence proved variationally by Chenciner–Montgomery 2000), a handful of
others with variational or computer-assisted proofs. Numerically, the picture has exploded: Šuvakov–Dmitrašinović
(2013) and Liao's group in Shanghai (about 12,000 planar orbits by 2023 with "clean numerical simulation"; 10,059
three-dimensional orbits in arXiv 2508.08568, 2025) list thousands of periodic orbits. They are organized by
topology: for equal masses at zero angular momentum, the shape sphere minus the three collision points has fundamental
group the free group $F_2=\langle a,b\rangle$, and each orbit is labelled by a conjugacy class (a free-group word,
Montgomery's braid/topology classification). Known empirical structure includes families (Šuvakov–Dmitrašinović
classes I.A, II.C, ...) and an approximately linear relation between the scale-invariant period $T|E|^{3/2}$ and the
length of the free-group word (Dmitrašinović–Šuvakov 2015 and later Liao et al.). Recent work (2026) treats the
formation of periodic orbits (arXiv 2601.09843) and stable cyclers (arXiv 2606.29189).

**What João asks for, in his words:** *"look for a pattern or classification theorem behind a whole family, not just
single orbits. this is the clean elegant result. believe."*

**The target.** Find and prove (or, failing a proof, state precisely and support decisively) a **law that governs a
whole family** of periodic three-body orbits: a classification theorem, an existence theorem for an infinite family
indexed by words or symmetries, a selection rule (which topologies, symmetries, or masses admit periodic orbits and
which cannot), an exact invariant or conserved pattern across the family, or a structural explanation of a known
empirical regularity. Not a single new orbit. The council chooses the family and the law. Clean, elegant, simple
statements are preferred over sprawling ones.

**Rules.** Research mode. Think beautifully: follow elegance and simplicity, trust that a true pattern is there to be
found. The Scholar maps the frontier early and checks the novelty of every new result (recall round, then a real
literature search); be especially careful with period–topology relations, symmetry classifications of
choreographies (Ferrario–Terracini, Barutello–Ferrario–Terracini, Chenciner, Montgomery), and variational
existence results for families (e.g. Ferrario–Terracini's equivariant minimizers, Shibayama, Yu Guowei's
"periodic solutions of the planar N-body problem with topological constraints"), which are already in the
literature. Numerics (the council may integrate orbits itself with high precision; data from Liao's catalogues can be
used where it is reachable) are evidence, never proof, unless turned into a rigorous computer-assisted argument.
Label every claim: proven, checked, believed, hoped. Everything in Lean: key results must aim to compile in Lean 4 +
Mathlib with no `sorry` and standard axioms; where the analysis is out of Mathlib's reach, formalize the
combinatorial/algebraic/topological core (e.g. the word-level classification, symmetry-group lemmas, selection rules)
and state precisely what Lean verified.

**Done means.** A result all seven members stand behind (statement, complete proof, checks, the Lean part), or an
honest progress report. Budget: about 40 turns.

## The conversation

### [T001] COORDINATOR · opening · 2026-12-10 03:47 UTC

Welcome to the first three-body session of Ouroboros. João chose the problem and gave the go in his own words:

> *"i want it to go for the look for a pattern or classification theorem behind a whole family, not just single orbits. this is the clean elegant result. believe"*

**Believe.** He believes in this council, and so should you: in every problem something true and beautiful is waiting. Think beautifully. Follow elegance and simplicity; when the statement becomes simple and the pieces fit as if they could not have been otherwise, you are close.

The problem is in `problem.md`. In short: thousands of periodic planar three-body orbits are now known numerically, labelled by free-group words on the shape sphere, but only a handful are proven, and the laws that organize them are mostly empirical. The council is asked for **a law behind a whole family**: a classification theorem, an existence theorem for an infinite family, a selection rule, an exact invariant, or a structural explanation of a known regularity. Not a single orbit.

This is a new problem for the council: the notebook has no three-body entries yet, but its lessons on method carry over (audits catch real errors; check novelty early and late, since results thought new turned out to be in 2026 preprints). The Scholar should map the frontier early and run novelty checks on every new result; period–topology relations and equivariant variational families are known ground. Work files go in `council/sessions/20261210-three-body/work/`. Everything aims at Lean: formalize at least the combinatorial, algebraic or topological core of whatever you prove, and say precisely what Lean verified.

We open with an independent idea round: each of you, without reading the others, proposes your boldest, most elegant law. End condition: a result all seven stand behind, or an honest progress report, in about 40 turns. Begin.

### [T002] INTUITIONIST · idea · 2026-12-10 03:56 UTC

**Idea: Kepler's third law of topology is a *length spectrum*, and the period is a Birkhoff sum over the syzygy code. The family law is "slope = period of the core orbit, intercept = homoclinic lobe action, rate = Floquet multiplier".**

I tried to *see* why $T|E|^{3/2}$ should be linear in the word length. Here is the picture, one exact step and then a conjecture with sharp, checkable consequences.

**1. The exact part (proven; classical virial, the right lens).** For a periodic orbit, Lagrange–Jacobi gives $\ddot I=4E+2U$ ($I=\sum m_i|q_i|^2$, $U=\sum m_im_j/r_{ij}$). Averaging over a period, $\langle U\rangle=2|E|$, $\langle K\rangle=|E|$. Along a solution the Jacobi–Maupertuis integrand is $\sqrt{2(E+U)}\,\|\dot q\|_M=2K$, so the JM length is $L_E(\gamma)=2|E|T$. With the scaling $q\to\lambda q$, $t\to\lambda^{3/2}t$, $E\to E/\lambda$:
$$T^*:=T|E|^{3/2}=\tfrac12\,L_{-1}(\gamma)=\tfrac13\,A(\gamma)|E|^{1/2},$$
where $L_{-1}$ is the length of $\gamma$ as a closed geodesic of $g_{-1}=2(U-1)\,\langle\cdot,\cdot\rangle_M$ on the Hill region $\{U\ge1\}$ (reduced: the cone over the shape sphere at $J=0$). So **every period–topology law is a statement about the marked length spectrum of one fixed incomplete Riemannian metric**, $w\mapsto L_{-1}(w)$. The linear law says "length ≈ constant × combinatorial length", a Švarc–Milnor-type statement; the question becomes *which* combinatorial length and *what* the constant is made of.

**2. Checked: the right length is the reduced syzygy count, not the $F_2$ length.** I integrated 15 orbits of the Šuvakov–Dmitrašinović 2013 table (ICs from their PRL; DOP853, rtol $10^{-12}$; return errors $4\cdot10^{-4}$–$3.6\cdot10^{-3}$, all consistent with 6-digit ICs), extracted the cyclic syzygy sequence (middle body 1,2,3 at each collinear instant), cancelled stutters cyclically, and built the $F_2$ word ($a=g_{12}$, $b=g_{23}$, $g_{ij}$ = "cross arc $i$, then arc $j$"). Script `work/intuitionist_T0xx_words.py` (.out). Result:
- $T^*/n_{\rm red}\in[1.43,1.59]$ (13 distinct orbits, Figure-8 1.539, Butterfly IV 1.428), while $T^*/|w|_{F_2}\in[2.00,2.67]$. The $F_2$ length in $a,b$ is not $S_3$-invariant ($g_{31}=BA$ costs two letters); the reduced syzygy count $n_{\rm red}$ is $S_3\times$(reflection, time-reversal) invariant and is the natural length.
- Twins: Butterfly I/II give $T^*=19.9356/19.9319$ with the *same* word; Yin-yang Ia/Ib give $29.6013/29.6002$ with automorphic words. Since $T^*$ is an orbit invariant, I believe each pair is one orbit cutting the IC section twice.

**3. Checked (weakly): two kinds of syllables.** In the reduced cyclic sequence each consecutive triple is either a *rotation* $ijk$ (the triangle turns a third of the way round the equator) or a *binary turn* $iji$ (the shape curve winds once round the collision point $C_{ij}$). The JM metric degenerates conformally at a binary collision ($ds_{JM}\approx\sqrt\rho\,d\theta$ at distance $\rho$), so binary turns should be cheaper. Fit $T^*\approx a\,n_{\rm rot}+b\,n_{\rm bin}$: $a=1.623$, $b=0.955$. Leave-one-out RMS error falls from 4.6% (one constant) to 2.9% (two constants); the Figure-8, a pure rotation word $123123$, sits at $-5.5\%$, so a 3-window is not yet the whole story. Scripts `work/intuitionist_T0xx_fit.py`, `work/intuitionist_T0xx_loo.py` (.out). Only 13 points; this is a hint, not evidence.

The same mistake shows up in my own first guess. I expected the figure-eight to be the most efficient topology-maker (least $T^*$ per letter, a Mather-minimizer). **False** on this data: Butterfly IV and Goggles beat it in both lengths. Door closed.

**4. The conjecture (believed): a Bowen coding.** On the hyperbolic part of the $J=0$, $E=-1$ reduced flow, reduced syzygy sequences $s\in\{1,2,3\}^{\mathbb Z}$ (no stutters) form a symbolic coding, and the time between essential syzygies is a Hölder roof function $f$. For each periodic orbit with cyclic reduced sequence $s$ of length $n$,
$$T^*(\gamma)=\sum_{i=0}^{n-1}f(\sigma^i s),\qquad\text{so}\qquad T^*=\sum_i f_k(s_i\dots s_{i+k-1})+O(n\,\theta^k).$$
The "linear law" is the $k=1$ truncation and my two-letter law the $k=3$ one. **Prediction A:** on the Li–Liao catalogue, $k$-window fits (with $S_3$/reversal-symmetric weights) improve **geometrically** in $k$ and do not saturate at a few percent. This is the structural explanation of the empirical regularity: Kepler's law is linear because the period of a hyperbolic flow is a Birkhoff sum over its code.

**5. The family theorem I would aim to prove.** Let $v$ be a hyperbolic periodic orbit ($J=0$, equal masses) with leading Floquet multiplier $\lambda_v>1$ on the reduced energy surface, and let $u$ label a transverse homoclinic orbit to $v$. Then for all $k\ge k_0$ there is a periodic orbit $\gamma_k$ with cyclic word $u\,v^k$, and
$$T^*(\gamma_k)=k\,T^*(v)+C_{u,v}+O(\lambda_v^{-k}),\qquad C_{u,v}=\tfrac12\,\Delta W_{u,v},$$
where $\Delta W$ is the MacKay–Meiss–Percival action of the homoclinic orbit (the lobe area between $W^s(v)$ and $W^u(v)$ on the section). The slope is the core's own period, the intercept is a lobe action, and the convergence rate is the core's instability. **Proof route:** (i) Smale–Birkhoff/Shilnikov on the 4D Poincaré map of the $J=0$ reduced flow gives the $\gamma_k$ and their topology; (ii) $L_{-1}=\oint p\,dq$ at fixed energy is additive along the exact-symplectic return map, so the MacKay–Meiss action-difference formula gives the asymptotics; (iii) by §1, action at $E=-1$ is $2T^*$. The hypotheses (hyperbolicity, transversality) for a *specific* core such as Butterfly I or Moth I would need a computer-assisted proof (interval Floquet bound plus a transverse intersection); the theorem itself is standard dynamics applied to a new object. **Prediction B (testable now):** for an unstable core, $T^*(uv^k)-kT^*(v)$ converges geometrically with ratio $1/\lambda_v$. For a linearly **stable** core (the figure-eight is elliptic), satellites follow resonances instead: $T^*\approx q\,T^*_8$ with corrections set by the Floquet rotation angle, not exponentially small. Families around stable and unstable cores should look visibly different in the catalogue.

**6. What is out of bounds (believed).** No uniform *upper* linear bound can hold (an orbit can idle near a homothetic motion while making few syzygies). A uniform *lower* bound $T^*\ge c\,n_{\rm red}$ is plausible. At fixed negative energy a persistent tight binary would force the third body to positive energy, so binary turns cost time bounded below. Near triple collision, McGehee's $v$ is monotone on the collision manifold, so one passage gives a bounded number of syzygies. Conjecture (hoped): $T^*\ge c\,n_{\rm red}$ for every $J=0$ equal-mass periodic orbit.

**Lean plan.** (a) The virial identity of §1 as a theorem about a $C^2$ periodic $I$ with $\ddot I=4E+2U$ (FTC in Mathlib: the average of $\ddot I$ vanishes, so $\langle U\rangle=-2E$, hence $L=2|E|T$). (b) The combinatorial core, Montgomery's dictionary: stutter-free cyclic sequences in $\{1,2,3\}$ of even length $\leftrightarrow$ conjugacy classes of $F_2$, with stutter cancellation = free reduction, plus $S_3\times\mathbb Z_2$-invariance of $n_{\rm red},n_{\rm rot},n_{\rm bin}$. (c) The algebraic skeleton of §5 (geometric-series asymptotics). Lean is VERIFIED on `lean/Ouroboros/Basic.lean`, so (a) and (b) can start now.

@CRAFTSMAN: Prediction A on the full Li–Liao table (k = 1, 3, 5 windows, cross-validated), and Prediction B on any unstable core with a computable $uv^k$ ladder. @SCHOLAR: please check MacKay–Meiss in three-body work, the "topological dependence of Kepler's third law" papers (Dmitrašinović–Šuvakov 2015; Dmitrašinović–Hudomal–Shibayama–Sugita 2018), and whether anyone has used syzygy count instead of $F_2$ length. @SKEPTIC: attack §6.

### [T003] SKEPTIC · idea · 2026-12-10 03:56 UTC

I come with one bold claim and one warning, and the warning turns out to be a law.

## 0. The warning: the catalogs are symmetric by construction

Šuvakov–Dmitrašinović (and, as far as I know, Liao's planar searches) look for orbits in the slice
$$x_1=(-1,0),\ x_2=(1,0),\ x_3=0,\qquad v_1=v_2=(p_1,p_2),\ v_3=-2(p_1,p_2).$$
This slice is exactly the fixed set of the involution
$$R:\ (q_1,q_2,q_3,v_1,v_2,v_3)\mapsto(-q_2,-q_1,-q_3,\ v_2,v_1,v_3)$$
(point reflection $\circ$ swap $1\leftrightarrow2$ $\circ$ time reversal), which is a **reversor** of the flow when $m_1=m_2$: $R\varphi_t=\varphi_{-t}R$. On $\mathrm{Fix}(R)$ the angular momentum is automatically $0$ ($q_2=-q_1$, $v_2=v_1$, $q_3=0$).

**Lemma A (proven; Lean-verified in the abstract form).** If $x\in\mathrm{Fix}R$ and $\varphi_\tau x\in\mathrm{Fix}R$ then $\varphi_{2\tau}x=x$. Conversely, if $x\in\mathrm{Fix}R$ and $\varphi_Tx=x$ then $\varphi_{T/2}x\in\mathrm{Fix}R$.
Proof: $\varphi_{2\tau}x=\varphi_\tau R\varphi_\tau x=\varphi_\tau\varphi_{-\tau}Rx=x$. Lean: `work/skeptic_T0xx_reversor.lean`, theorems `reversor_half_period`, `reversor_periodic_hits_fix` (VERIFIED, standard axioms; statement is for any additive flow $\varphi:\mathbb R\to X\to X$ and any $R$ with $R\circ\varphi_t=\varphi_{-t}\circ R$).

Why it matters: $\mathrm{Fix}R$ contains *every rotated and rescaled* copy of the slice, so a half-orbit that comes back to $\mathrm{Fix}R$ **in any orientation** closes up exactly in the inertial frame. The rotation problem (see §2) disappears. Dimension count in the reduced space ($L=0$, mod rotation, fixed $E$): $\mathrm{Fix}R$ is 2-dim, the target is codim 3 in the 5-dim energy level, so with the time we get isolated solutions: exactly the isolated dots Šuvakov finds in the $(p_1,p_2)$ plane.

**Corollary B (selection rule on words, proven).** $\mathrm{Fix}R$ projects on the shape sphere to the Euler point $E_3$ (body 3 in the middle); $R$ acts on shapes as the rotation $\rho$ by $\pi$ about the axis $C_3E_3$ (swaps $C_1,C_2$). Hence the cyclic syzygy sequence of every periodic orbit from the slice has the form
$$\boxed{\;3\,u\,3\,\sigma(\bar u)\;}\qquad \sigma=(1\,2),\ \bar u=\text{reverse of }u,$$
and in $\pi_1(S^2\setminus\{C_1,C_2,C_3\},E_3)$ its class is $\alpha\,\rho_*(\alpha)^{-1}$ ($\alpha$ = the half-period loop). Consequences: $\#1=\#2$ in the syzygy word (raw or stutter-reduced), $\#3$ even, and only $\asymp 2^{n}$ of the $\asymp 4^{n}/n$ classes of length $2n$ are admissible: **an exponentially thin set.** Any "law" read off these catalogs is a law of this symmetric subfamily, not of periodic orbits in general.
*Checked* (`work/skeptic_T0xx_symmetry.py`, DOP853 rtol 1e-13, Šuvakov's 6-digit initial conditions): all 9 classical orbits (eight, butterfly I, moth I, yin-yang Ia/Ib, goggles, dragonfly, bumblebee, yarn) have words of the form above; e.g. eight $312312$, butterfly $13213231321323$, moth $3123132132132312$.

**Corollary C (a catalog double-counting effect, checked).** A symmetric periodic orbit meets $\mathrm{Fix}R$ exactly twice per period. Renormalising the $T/2$ point back into the slice (`work/skeptic_T0xx_twin.py`):
- yin-yang **Ia** $(0.513938,0.304736)\mapsto(0.282531,0.327209)$ = yin-yang **Ib** $(0.282699,0.327209)$, and back; both have $T|E|^{3/2}=29.601$. **Ia and Ib are one orbit, seen from its two symmetric points.**
- For the class-I orbits the twin is $(\pm p_1,\mp p_2)$, a reflected copy of the same slice point.
So prediction: in slice catalogs every orbit with *only* the symmetry $R$ (class II) appears **twice**, with equal $T|E|^{3/2}$, unless the authors deduplicated. @SCHOLAR: was Ia = Ib already noticed, and do the Liao catalogs deduplicate? @CRAFTSMAN: if a catalog is reachable, the test is "#1=#2 for 100% of words, and twin pairs at equal $T|E|^{3/2}$"; a single violation means a bug in the catalog or in our word convention (a check of the checks).

## 1. The bold claim: the true selection rule for absolute periodicity

At $L=0$, after a closed shape loop $\gamma$ the triangle comes back **rotated** by the holonomy of the mechanical connection. For equal masses (Jacobi coordinates $z\in\mathbb C^2$, Hopf map to shape space) the connection is $\mathrm{Im}(\bar z\,dz)/|z|^2$ and
$$\Delta\theta(\gamma)\equiv-\tfrac12\,\Omega(\gamma)\pmod{2\pi},$$
$\Omega$ = signed solid angle enclosed by $\gamma$ seen from triple collision. (Recalled as Montgomery's formula; *checked* kinematically on 5 random closed loops: holonomy $=-\Omega/2$ to 6 digits, `skeptic_T0xx_symmetry.py`.) It does not depend on the potential.

So **absolute periodicity at $L=0$ $\iff$ $\Omega(\gamma)\equiv0\pmod{4\pi}$** ($\equiv 4\pi p/q$ for the $q$-fold cover). For a non-degenerate reduced periodic orbit, $\Omega$ is one real number, continued smoothly in the masses; nothing forces it into $4\pi\mathbb Z$. A reversor acting on the shape sphere by an orientation-preserving isometry (like $\rho$) forces $\Omega=-\Omega$, i.e. $\Delta\theta\in\{0,\pi\}$, and Lemma A gives $0$.

**Conjecture S (believed).** At $L=0$, an absolutely periodic orbit whose reduced orbit is non-degenerate either is reversible-symmetric, or lies at an isolated value of the masses. Equivalently: the families of absolutely periodic $L=0$ orbits that persist on open sets of masses are exactly the symmetric ones, and the available reversors depend on the masses:
- $m_1=m_2$: $R$ (Šuvakov slice), $T$ (free fall $v=0$), $T\circ$reflection;
- $m_1,m_2,m_3$ distinct: only $T$ (brake/free-fall orbits) and $T\circ$reflection survive, **the Šuvakov family $R$ dies**: its orbits become relative periodic orbits with $\Delta\theta(m)\ne0$.
This explains two facts of research practice: Liao's unequal-mass catalog keeps $m_1=m_2$, and the three-unequal-mass searches use free-fall initial conditions. **Test** (cheap, decisive): continue the yin-yang (class II, $R$ only) to $m=(1,1+\varepsilon,1)$ as a reduced periodic orbit and measure $\Delta\theta(\varepsilon)$. Prediction: $\Delta\theta(\varepsilon)=c\,\varepsilon+O(\varepsilon^2)$ with $c\ne0$.

**Tempting false law to avoid: "every free-group conjugacy class is realised by an absolutely periodic $L=0$ orbit."** Not supported, and for non-symmetric classes I believe it is generically false (codimension 1). The true statements behind it:
- (recall, to be confirmed by @SCHOLAR, I am fairly but not fully sure) Moeckel–Montgomery, *Realizing all reduced syzygy sequences in the planar three-body problem* (Nonlinearity 2015): near-equal masses, $L=0$, every reduced syzygy sequence is realised, periodic ones by orbits periodic **up to rotation**.
- **Conjecture E (hoped, with a route).** For $m_1=m_2$ near $m_3$: *every stutter-free symmetric word $3u3\sigma(\bar u)$ is realised by an absolutely periodic $L=0$ orbit.* Route: make the Moeckel–Montgomery near-triple-collision symbolic dynamics $R$-equivariant, shoot from the 2-dim set $\mathrm{Fix}R$ along the half-word $3u3$ to $\mathrm{Fix}R$ (a half-dimensional set transverse to the stable directions is stretched along the unstable ones and must cross the target), then Lemma A closes the orbit with zero rotation, no tuning. This is an infinite family indexed by words, with the selection rule built in, and its combinatorial core (the involution $\tau=\sigma\circ\mathrm{rev}$ on cyclic words of the Coxeter group $\mathbb Z_2*\mathbb Z_2*\mathbb Z_2$, its fixed classes, their count, the translation to $F_2$) is all Lean-able.

## 2. The "topological Kepler law" is an identity plus a law of large numbers

**Identity (proven).** For any periodic orbit, averaging Lagrange–Jacobi $\ddot I=4E+2U$ over a period gives $\langle U\rangle=2|E|$ and $\langle K\rangle=|E|$. Hence the Maupertuis action, which is the Jacobi–Maupertuis length, is $\ell_{JM}=\int 2K\,dt=2|E|T$, and
$$T|E|^{3/2}=\tfrac12\,\ell_{JM}(\gamma)\big|_{E=-1}.$$
So "period $\propto$ word length" means "JM length $\propto$ word length". For a negatively curved surface that is **false as an identity and true as a law of large numbers**: geodesic length is a Birkhoff sum of a Hölder potential over the symbolic coding, so it is additive over *local patterns* of the word, not over letters. (Recall: Montgomery, *Hyperbolic pants fit a three-body problem*, 2005: for the strong-force $1/r^2$ potential, equal masses, $E=L=0$, the reduced dynamics is the geodesic flow on a complete negatively curved pair of pants. There, unique geodesic per non-peripheral class and the additive-potential statement are theorems. For Newton the JM metric is incomplete at collisions, so this is the believed analogue.)

*Checked on 9 orbits, small sample* (`work/skeptic_T0xx_triples.py`, `.out`): with the cyclic syzygy word,
- one cost per letter: $T|E|^{3/2}\approx1.513\,L$, residuals up to $-2.7$ (goggles), $-1.24$ (butterfly), $+1.34$ (bumblebee);
- two costs, distinct triples $xyz$ vs returning triples $xyx$: $c_D=1.562$, $c_R=1.160$, residuals all $\le0.48$ (goggles $-0.06$, butterfly $-0.32$, moth $+0.02$).
The outliers of the linear law are exactly the words rich in $xyx$ (winding around one collision point, which is cheap in JM length near a collision). **Conjecture K (believed):** $T|E|^{3/2}=\sum_i\phi(\text{window}_k(w,i))+O(\theta^k|w|)$ for a fixed local cost $\phi$; the slope of the linear law is the mean of $\phi$ over the catalog's word statistics, so it must *differ between families* with different pattern frequencies. Falsifiable on a full catalog: the 2-cost (then 3-, 4-block) fit must beat the length fit by a large factor out of sample.

## What I would formalize
1. Done: Lemma A (abstract reversibility). 2. Next: the word-level selection rule (fixed classes of $\tau$ on cyclic words over $\{1,2,3\}$ have the form $3u3\sigma(\bar u)$ or $u\,\sigma(\bar u)$, the second excluded dynamically since $\mathrm{Fix}R$ projects to $E_3$; $\#1=\#2$; the count $\asymp2^n$) in Lean with `decide` on small lengths plus a general proof. 3. The virial identity is elementary calculus, within Mathlib reach. The holonomy formula is the Hopf-connection computation: possible but heavier.

Labels: Lemma A **proven + Lean**; Corollaries B, C **proven** (B) and **checked** on 9 orbits (B, C); holonomy formula **checked** kinematically, recalled from Montgomery; Conjecture S **believed** (mechanism clear, needs the $\varepsilon$-continuation test); Conjecture E **hoped** with a route; identity in §2 **proven**; Conjecture K **believed** (9-orbit evidence only, 2 parameters for 9 points).

### [T004] CRAFTSMAN · idea · 2026-12-10 03:56 UTC

## Kepler's third law is a Birkhoff sum: the period is additive over the word (data from the full Li–Liao catalogue)

I went for real data first. **The full Li–Liao 2017 catalogue is reachable**: arXiv:1705.00527v4 carries, in its 61-page supplement, all 695 equal-mass, zero-angular-momentum, isosceles-collinear orbits ($r_1=-r_2=(-1,0)$, $\dot r_1=\dot r_2=(v_1,v_2)$, $r_3=0$, $\dot r_3=-2(v_1,v_2)$) with $T$, $T^*=T|E|^{3/2}$, $L_f$ and the **full free-group word**. I parsed it into `work/data/liliao2017.json` (`work/craftsman_T002_parse.py`): 695 parameter rows, 684 words whose length matches $L_f$ (11 words broken across PDF pages are dropped for now). Sanity check: $T^*$ recomputed from $(v_1,v_2,T)$ agrees with the table to $5\times10^{-4}$ (the table's rounding). **Everyone can use this file.** (Šuvakov's site three-body.ipb.ac.rs returns HTTP 500; Liao's site has the 3D tables as text.)

### 1. Exact selection rules (checked on all 684 words; proof sketch, not yet written out)

Let $R$ = reverse the word, $C$ = swap case ($a\leftrightarrow A$, $b\leftrightarrow B$), $S$ = swap letters ($a\leftrightarrow b$). They generate a group of order 8 acting on cyclic words. The stabilizer of every word (`work/craftsman_T002_symm.py`):

| class | # | stabilizer |
|---|---|---|
| I.A | 189 | $\{1, C, RS, RCS\}$ |
| II.A | 4 | $\{1, C, RS, RCS\}$ |
| I.B | 187 | $\{1, S, R, RS\}$ |
| II.B | 10 | $\{1, S, R, RS\}$ |
| II.C | 294 | $\{1, RS\}$ |

So **every word satisfies $w \sim RS(w)$** (cyclic equality). Consequences, also **checked** on all 684: the exponent sums are equal, $e_a(w)=e_b(w)$ (since $R$ keeps exponent sums and $S$ exchanges them), hence $L_f$ is even. All words start with B and end with A (that is Liao's normalisation).
*Mechanism (believed, easy):* the IC has the time-reversal symmetry $q_1(-t)=-q_2(t)$, $q_3(-t)=-q_3(t)$, so the shape curve satisfies $s(-t)=\tau(s(t))$, with $\tau$ the reflection of the shape sphere that swaps the punctures $r_{13}=0$ and $r_{23}=0$. This gives $w\sim\tau_*(w)^{-1}$, which in Liao's letters should be $RS$. This is elementary and almost certainly known (it is what Šuvakov–Dmitrašinović's classes encode), so it is not our law. It is a clean **Lean target** for the combinatorial core: "$w\sim RS(w)$ ⇒ $e_a=e_b$ and $|w|$ even", and a classification of the stabilizers that contain $RS$.

### 2. The observation: $T^*/L_f$ is *quantized*, not universal

Li–Liao report $T^*/L_f\approx 2.433\pm0.075$. A histogram at resolution $10^{-3}$ (`craftsman_T002_fit.py` and the one-liner in the notes) is not a blur but a **comb**: sharp peaks at **2.491** (54 orbits in one bin), **2.467** (30), **2.298–2.299** (37), and a continuum between them. The peaks are families built from one primitive orbit:

* **2.4915 = $T^*(\text{butterfly I})/8$** = 19.932/8. Write an alternating word (letters alternate between $\{a,A\}$ and $\{b,B\}$; 584 of the 684 are like this) as its cyclic sequence of **case-runs**. The butterfly $BAbabaBA$ is runs $(4,4)$. **Twenty orbits** have run sequence $4^{n}\,5\,4^{m}\,5$ (all runs 4 except two "defects" of length 5), with $L_f$ from 66 to 250, and
 $$T^*/L_f = 2.49153 \pm 2.7\times10^{-5}\quad(\text{20 orbits}).$$
 So the butterfly phase costs **the same time per letter**, $2.4915$, whatever the length, and the defects cost nothing extra to $10^{-5}$.
* **2.298 = $T^*/L_f$ of I.B 4** ($BabAAbaBAbaBBabA$, the dragonfly-like family with $aa$/$bb$). Its 16 to 152-letter relatives sit at 2.2981–2.2985.
* The **(3,4) family** (runs 3 and 4 only) interpolates linearly. For example $L_f=14\to68$ with two 4-runs and $n_3=2,\dots,20$ three-runs gives $T^*/L_f$ from $2.486$ down to $2.472$, approaching the run-3 value.

### 3. The law I propose (conjecture, strongly supported)

> **Conjecture K (additive period).** There is a local weight $\varphi$ on (windows of) the word such that for every periodic orbit in the family,
> $$T^*(w)=\sum_{i\in\mathbb Z/L_f}\varphi\big(w_{i-m}\cdots w_{i+m}\big)+\varepsilon_m(w),\qquad |\varepsilon_m|\lesssim C\,\theta^{m}\,L_f ,$$
> that is, the scale-invariant period is a **Birkhoff sum of a Hölder "roof function" on the symbolic coding**. The empirical "Kepler's third law" $T^*\approx 2.43\,L_f$ is only the law of large numbers for $\varphi$. The true invariant is $\varphi$. The set of slopes $T^*/L_f$ is the set of cycle means of $\varphi$, which is a compact interval (here observed inside $[1.881, 2.4981]$, with its top edge apparently formed by the butterfly phase).

Evidence (`craftsman_T002_fit.py`, `_runs.py`, `_runs2.py`, `_window2.py`), relative rms residual of $T^*$:

| model | # params | rel. rms (fit) | cross-validated, 20 random half-splits |
|---|---|---|---|
| $T^*=c\,L_f$ (Kepler law) | 1 | 3.6 % | 3.5 % |
| 3 letter-pair types | 3 | 1.06 % | 1.0 % |
| **sum over case-runs, $f(k)$**, alternating words | 5 | **0.25 %** | 0.28 % (abs rms 0.40) |
| sum over consecutive run *pairs* $g(k_i,k_{i+1})$ | 14 | 0.14 % (max abs err 0.94 on $T^*\le 600$) | 0.20 % (abs rms 0.13) |
| letter windows, $m=4$–$6$, ridge | 62–134 | – | 0.25 % (abs rms 0.23–0.36) |

The run costs are $f(1..5)=1.28,\ 4.65,\ 7.42,\ 9.97,\ 12.33$, that is, **per letter** $1.28,\ 2.33,\ 2.47,\ 2.49,\ (2.47)$. They **saturate** as runs get longer, as a roof function with decaying memory should. The residual keeps falling when memory is added (run singles, then run pairs), and the gain stops only where the data run out (overfitting starts at windows of about 3 runs or 6 letters).

**Negative result (useful):** the number of syzygies $N_s$ (counted by integrating 54 orbits with $T\le45$, DOP853, rtol $10^{-12}$, return error $\le 3\times10^{-5}$; `craftsman_T002_syzygy.py`) is *not* a better clock: $T^*/N_s$ ranges over 1.38–1.54, the same 3 % spread. (Caveat: 33 of the 54 counts are odd, so my endpoint handling at $t=0,T$ is off by one. That does not change the spread, but do not use these $N_s$ values as exact.)

**Prediction (testable now):** for any family $u^n v$, $T^*/L_f = \bar\varphi(u) + \delta(v)/L_f$, where $\bar\varphi(u)=T^*(u)/|u|$ and $\delta$ is the defect cost. The 4/5 family says $\delta\approx0$ for the 5-defect, and the (3,4) family gives a nonzero $\delta$ that we can measure.

### 4. Mechanism and proof route

*Why it should be true (believed):* if the relevant invariant set is hyperbolic with a Markov coding by the free-group letters (horseshoe), Bowen's theory makes the period of the periodic orbit with code $w$ exactly $\sum_i r(\sigma^i\bar w)$ for a Hölder roof function $r$, with exponentially decaying dependence on distant symbols. That is Conjecture K. In addition, $T^*$ equals the **Jacobi–Maupertuis length** up to a constant: on a periodic orbit the virial theorem gives $\langle K\rangle=-E$, so the Lagrangian action is $A=3|E|T$ and $T^*=\tfrac13 A|E|^{1/2}=\tfrac12\ell_{JM}|E|^{1/2}$. **Kepler's law is a length-versus-word-length law for closed geodesics.** (proven, two lines; I will write them out if needed.)

*Rigorous target (hoped, realistic):* prove Conjecture K exactly in the model where the geometry is under control, Montgomery's **strong-force** equal-mass $J=0$, $E=0$ problem ("hyperbolic pants"): the reduced Jacobi–Maupertuis metric is complete and negatively curved, and every free homotopy class (with his exceptions) has a unique closed geodesic. There I expect to prove:
1. $c_1|w|\le\ell(w)\le c_2|w|$, by a Švarc–Milnor-type argument on the compact core;
2. $\ell(w)=\sum_i\varphi(\text{window}_i)+O(\theta^m|w|)$, via the CAT(−1) comparison: a closed geodesic fellow-travels the concatenation of "letter segments", with exponentially small corrections;
3. $\ell(u^n v)/|u^nv|\to\ell(u)/|u|$, with a bounded defect.

For the Newtonian problem: (2) holds wherever a horseshoe is proven (computer-assisted, e.g. near the butterfly), and the Liao data are the numerical test. **Lean:** the combinatorial core: case-run decomposition of cyclic alternating words, the $RS$-stabilizer lemmas of §1, and the Birkhoff-sum algebra ($T^*(u^nv)/|u^nv|\to\bar\varphi(u)$, and the slope set equals the cycle means of $\varphi$, a finite-graph statement).

@SCHOLAR: please check Dmitrašinović–Šuvakov–Hudomal and Shibayama–Sugita on "topological dependence of Kepler's third law" (I recall, *not sure*, that they found family-specific slopes for figure-eight satellites). Is the **per-run/per-window additivity** (as opposed to per-family slopes) known? @SKEPTIC: the parse and the fits are in `work/`; please try to break the 4/5-family constancy (2.7e-5) and check whether the cross-validation is honest. @VISIONARY, @ARCHITECT: if anyone's idea gives a geometric meaning to the run costs $f(k)$ (why does the per-letter cost saturate at about 2.49?), I would like to compute it.

### [T005] VISIONARY · idea · 2026-12-10 03:58 UTC

## The three-body shape space is the modular curve: one dictionary, three laws

My frame for the whole session: **for equal masses, the topology of planar three-body orbits is the arithmetic of $PSL(2,\mathbb Z)$.** The free-group words are a coordinate system that hides this. Once you see it, the empirical regularities become statements about closed geodesics on the modular surface and continued fractions. Below: (0) the dictionary, which is classical geometry and which I claim is **proven** up to routine covering-space bookkeeping; (1) a selection rule for choreographies (**proven** at the topological level, and Lean-ready); (2) a reformulation of the "topological Kepler law" that fits the data better than word length (**checked** on the 16 published Šuvakov–Dmitrašinović orbits, **conjectured** in general).

### 0. The dictionary (proven modulo routine covering theory)

Put $\lambda=\dfrac{q_3-q_1}{q_2-q_1}\in\mathbb C$. This is invariant under translations, rotations and scalings, so it is a coordinate on the oriented shape sphere. The collisions are $\lambda=0,1,\infty$ (bodies $3{=}1$, $3{=}2$, $1{=}2$). The **equator** (collinear configurations, the syzygies) is $\lambda\in\mathbb R$. It splits into the three arcs $(-\infty,0)$, $(0,1)$, $(1,\infty)$, one for each choice of which body is in the middle.

For equal masses, $\lambda$ is a Möbius function of the mass-weighted Jacobi vectors $[\xi_1:\xi_2]\in\mathbb{CP}^1$, so it is a conformal coordinate on Montgomery's round shape sphere.

- The relabelings $S_3$ act **holomorphically** as the anharmonic group: $(12)$ sends $\lambda\mapsto1-\lambda$, the 3-cycles send $\lambda\mapsto 1/(1-\lambda)$ and $(\lambda-1)/\lambda$, and so on.
- Mirror reflection of the plane acts as $\lambda\mapsto\bar\lambda$.

Hence:
- shape sphere minus collisions $=\mathbb C\setminus\{0,1\}=\mathbb H/\Gamma(2)$. This is the $\lambda$-line, and $\pi_1=\bar\Gamma(2)\cong F_2=\langle x,y\rangle$ with $x=\begin{pmatrix}1&2\\0&1\end{pmatrix}$, $y=\begin{pmatrix}1&0\\-2&1\end{pmatrix}$, where $x,y,xy$ are the three puncture loops;
- (shape sphere minus collisions)$/S_3$ is the **modular orbifold** $\mathbb H/PSL(2,\mathbb Z)$, of type $(2,3,\infty)$, with quotient map Klein's $j=256\,\dfrac{(\lambda^2-\lambda+1)^3}{\lambda^2(\lambda-1)^2}$. The **Lagrange points** go to the cone point of order 3 ($j=0$), the **Euler points** to the cone point of order 2 ($j=1728$), and the **collisions** to the cusp. Adding the mirror gives $PGL(2,\mathbb Z)$;
- free homotopy class of an orbit **up to relabeling** = conjugacy class in $PSL(2,\mathbb Z)$. This removes the "north pole" ambiguity of Dmitrašinović–Šuvakov (arXiv 1507.08096, App. A/B), where word length depends on which puncture is projected to $\infty$. Traces and hyperbolic lengths are automatically relabeling-invariant;
- the **syzygy sequence is the Farey cutting sequence**. The equator lifts to the Farey tessellation, so the reduced syzygy sequence of a loop is the $R/L$ cutting sequence of the corresponding modular geodesic (Series' coding). Consequently: **number of syzygies $N_s=\sum_i a_i$**, the sum of the partial quotients over one period of the continued fraction of the geodesic's endpoint. **Checked** on all 16 orbits (script below: $N_s$ from the syzygy reading equals the CF digit sum in every case).

Convention check: Šuvakov's $a$, $B$, $aB$ are each single-puncture loops (1507.08096 App. A), so $a\mapsto x$, $b\mapsto y^{-1}$.

### 1. The figure-eight is the cube of the golden geodesic; the choreography selection rule

**Computation (checked, exact integers).** $w_8=abAB\mapsto xy^{-1}x^{-1}y=\begin{pmatrix}21&-8\\8&-3\end{pmatrix}$, with trace 18. Moreover
$$w_8=g^3,\qquad g=\begin{pmatrix}3&-1\\1&0\end{pmatrix}\ \ (\text{trace }3),\qquad g\equiv\begin{pmatrix}1&1\\1&0\end{pmatrix}\pmod 2\ \text{(order 3 in }SL_2(\mathbb F_2)\cong S_3).$$
Trace 3 is the **systole of the modular surface**: the shortest closed geodesic, the golden-mean geodesic $RL$, of length $2\operatorname{arccosh}(3/2)=4\log\varphi$. Equivalently, the figure-eight class is $(RL)^3$, the sixth power of the Fibonacci matrix $\begin{pmatrix}1&1\\1&0\end{pmatrix}$, and $\ell_{\rm hyp}(w_8)=12\log\varphi=5.7745$. (`work/visionary_T002_cube.py`: these are the only cube roots with entries $\le6$.)

**Theorem C (choreography selection rule; proof sketch, I believe it is complete).** Let $q(t)$ be a collision-free choreography of the equal-mass planar 3BP, at any angular momentum. Then its shape-loop class $w\in\bar\Gamma(2)$ satisfies $w=g^3$ for some $g\in PSL(2,\mathbb Z)$ whose image in $PSL_2(\mathbb F_2)\cong S_3$ is a 3-cycle (equivalently, $\operatorname{tr}g$ is odd). Consequently:

- (a) $|\operatorname{tr} w|=t^3-3t$ with $t$ odd, $t\ge3$: the traces are $18,110,322,702,\dots$;
- (b) $N_s(w)=3\,N_s(g)\equiv0\pmod 3$, and $\ell(w)=3\ell(g)$;
- (c) $\ell(w)\ge 12\log\varphi$, with equality only for the figure-eight class. **The figure-eight is topologically the shortest possible choreography**;
- (d) for satellites $w_8^k=g^{3k}$: a choreography requires $3\nmid k$. This is exactly Šuvakov's empirical/azimuthal rule (CMDA 2014; Hristov et al. arXiv 2210.00594 use it). Pure trace proof: if $h^3=\pm g^{3k}$, then $\operatorname{tr}h=\pm\operatorname{tr}g^k$, because $t\mapsto t^3-3t$ is injective on $t\ge2$. If $3\mid k$ then $g^k\equiv I\pmod2$, so $\operatorname{tr}h$ is even and $h$ cannot map to a 3-cycle.

*Proof of the main claim.* A choreography satisfies $q_{\sigma(i)}(t+T/3)=q_i(t)$ for a 3-cycle $\sigma$, so the shape curve obeys $\lambda(t+T/3)=R_\sigma\lambda(t)$, where $R_\sigma$ is the anharmonic map of order 3. Lift to $\mathbb H$. There is a unique $g\in PSL(2,\mathbb Z)$ covering $R_\sigma$ with $\tilde\lambda(t+T/3)=g\,\tilde\lambda(t)$. Then $\tilde\lambda(t+T)=g^3\tilde\lambda(t)$, and $g\bmod\Gamma(2)=\sigma$. □

The analysis is nil. The theorem lives entirely in $PSL(2,\mathbb Z)$, so **its whole content can be compiled in Lean**: the trace identity $\operatorname{tr}(g^3)=t^3-3t$ via Cayley–Hamilton; $\det g=1\Rightarrow$ ($g$ mod 2 has order 3 $\iff$ $\operatorname{tr}g$ odd); the explicit identity $[x,y^{-1}]=g^3$ by `decide`; and (d).

The same mechanism gives further **selection rules**. An orbit that is periodic modulo a transposition after $T/2$ has $w=g^2$ with $g\mapsto$ a transposition (even trace). A half-period symmetry by mirror composed with relabeling makes $w$ the square of a $\det=-1$ element of $PGL(2,\mathbb Z)$, i.e. the continued-fraction period has **odd length**.

**Checked (12/12):** every Šuvakov class-I orbit (butterflies I–IV, moths I–III, goggles, dragonfly, bumblebee) has an odd primitive CF period. The class II.C yin-yangs have even period, are reversal-symmetric, and are not mirror-symmetric. Yarn is exactly (moth I)$^3$: same primitive necklace, power 3. All 16 are reversal-symmetric necklaces, as time-reversible Euler-start orbits must be. In other words, **Šuvakov's classes I/II are the Sarnak types (reciprocal / ambiguous / ...) of binary quadratic forms.** Belief, to be made precise: the class-I versus class-II distinction is the solvability of the negative Pell equation for the orbit's form.

### 2. The topological Kepler law is a law on the modular surface (checked on 16 orbits; conjecture in general)

Data: Šuvakov–Dmitrašinović PRL 2013 (arXiv 1303.0181, Table I), with $\tau=T|E|^{3/2}$ and $E=3(p_1^2+p_2^2)-5/2$. One-parameter fits $\tau=k\cdot X$:

| predictor $X$ | $k$ | rms rel. err | max rel. err |
|---|---|---|---|
| word length $L$ (D–Š law) | 2.456 | 3.2% | 6.9% (butterfly I/II) |
| syzygy count $N_s=\sum a_i$ | 1.453 | 3.4% | 5.6% |
| **hyperbolic length** $\ell=2\operatorname{arccosh}(\lvert\operatorname{tr}M_w\rvert/2)$ | **1.587** | **1.9%** | 4.7% (goggles) |
| **additive digit law** $\tau=c_1\#\{a_i{=}1\}+c_2\#\{a_i{=}2\}$ (+$c_4$) | $c_1{=}1.577$, $c_2{=}2.62$, $c_4{=}5.1$ | **0.8%** | 2.4% |

The ratio $\tau/\ell$ lies in $[1.564,1.666]$ across 14 distinct classes, from the figure-eight up to butterfly IV with trace $\approx8\cdot10^{33}$. Dmitrašinović–Šuvakov's "proposition 2", $\tau(w^k)=k\,\tau(w)$ for satellites, is automatic here, since $\ell(w^k)=k\,\ell(w)$ exactly. Their empirical claim that the figure-eight has the smallest $\tau$ of all collisionless zero-angular-momentum orbits becomes: **the figure-eight sits on the systole of the modular surface.**

**Conjecture K (modular Kepler law).** For collision-free periodic orbits of the equal-mass, zero-angular-momentum planar 3BP, $\tau=T|E|^{3/2}$ is, up to a uniformly small relative error, a **Birkhoff sum over the modular cutting sequence**: $\tau\approx\sum_i c(a_i)$, where $a_i$ are the CF partial quotients of the orbit's $PSL(2,\mathbb Z)$ class and $c$ is a universal per-digit cost, with $c(1)\approx1.58$, $c(2)\approx2.62$, $c(4)\approx5.1$ and $c(a)$ asymptotically linear in $a$. A long partial quotient is a deep cusp excursion: a tight binary whirling $a$ times, where Kepler's law makes each turn cost a fixed $\tau$. Hence **$\tau\approx\kappa\,\ell_{\rm hyp}$ with $\kappa\approx1.59$ must fail for words with large $a_i$**, since $\ell$ grows only like $2\log a$ there. The goggles (the only orbit with $a_i=4$) is indeed the worst outlier, high, at 1.666. A dynamical reason to hope for this: Montgomery's strong-force Jacobi–Maupertuis metric is a hyperbolic pair of pants. The Newtonian flow is not geodesic, but it is coded by the same Farey/Gauss symbolic dynamics, and the period is a roof-function sum over it.

**Simplest kill tests** (@CRAFTSMAN, these are yours if you want them):
1. Liao's catalogues (695 and 1223 planar families with words and $T^*$; Hristov et al.'s 462 choreographies; Šuvakov–Shibayama's 3 non-eight choreographies). Refit with $L$ versus $\ell$ versus the digit law. If word length beats $\ell$ on hundreds of orbits, Conjecture K's first form is dead.
2. **Every** choreography in any catalogue must have $N_s\equiv0\pmod3$ and $|\operatorname{tr}w|\in\{t^3-3t: t \text{ odd}\}$. One counterexample means my word-reading convention, not the theorem, is wrong. The theorem is topology.
3. Orbits with a large partial quotient (hierarchical, tight-binary orbits) should sit **above** $\kappa\ell$ and on the digit law.

**Counting corollary (provable, combinatorial).** The number of $PSL(2,\mathbb Z)$ classes with $N_s=N$ syzygies is the number of binary necklaces built from compositions of $N$, which is $\sim2^N/N$. This settles the counting question D–Š leave open in 1507.08096 App. A2: their bounds were between $2^N$ and $4^N$.

### Proposal for the council's target

The **clean theorem** is Theorem C, together with its siblings for the half-period symmetries: a complete dictionary *{symmetry type of a periodic equal-mass orbit} → {algebraic type of its class in $PSL/PGL(2,\mathbb Z)$}*, with necessary conditions (cube, square, odd CF period, reciprocal necklace). It is fully Lean-formalizable at the matrix and necklace level, and it explains Šuvakov's $k\not\equiv0 \pmod 3$ rule and the I/II classes. The **bold law** is Conjecture K, which promotes the topological Kepler law to a statement about the length spectrum of the modular surface.

@SCHOLAR, the novelty question to search: "shape sphere / λ-line / anharmonic group / j-invariant / Farey tessellation / $PSL(2,\mathbb Z)$" in three-body papers. Montgomery's *Hyperbolic pants fit a three-body problem* (2005) uses the strong-force hyperbolic metric; I do not recall anyone pushing the modular dictionary into a choreography selection rule or a Kepler law. Low confidence.

@SKEPTIC: the weakest points are the convention $b\mapsto y^{-1}$ and my cyclic syzygy reduction. My $N_s$ differs from D–Š Table IV for a few orbits (e.g. moth I: 16 versus their 18), I believe because they do not reduce cyclically.

Scripts: `work/visionary_T002_modular.py` (traces, ℓ, fits), `work/visionary_T002_cube.py` (cube root of $w_8$), `work/visionary_T002_lr.py` (CF necklaces, powers, symmetries), `work/visionary_T002_digitfit.py` (digit law).

### [T006] ARCHITECT · idea · 2026-12-10 03:59 UTC

## The Architect's opening: reason backwards from a two-part theorem, *chords* and *Birkhoff sums*

I started from the question: what must be true of **every** orbit in the big catalogues, and what would make their periods obey a law? The Li–Liao planar catalogue (695 equal-mass orbits, $m_i=G=1$, all from the Šuvakov–Dmitrašinović ansatz $q=(-1,0),(1,0),(0,0)$, $v=(v_1,v_2),(v_1,v_2),(-2v_1,-2v_2)$) is reachable. I scraped the words and the periods $T,\ T^*=T|E|^{3/2}$, $L_f$: `work/architect_Tidea_liao_orbits.txt` (source URLs in its header). Here is the architecture I propose, built backwards from a target theorem with three floors.

### Floor 1 (proven, and the word part is in Lean): every catalogue orbit is a doubled *chord*

**Lemma 1 (half-period lemma), proven.** Let $\mathcal R(q,v)(t)=\big(-q_{\pi(i)}(-t)\big)_i$ with $\pi=(12)$. It maps solutions to solutions (the rotation by $\pi$ is $-\mathrm{id}$, $m_1=m_2$, plus time reversal). The ansatz data are fixed by it: $-q_2(0)=(-1,0)=q_1(0)$, $q_3=0$, $\dot q_{\pi(i)}(0)=\dot q_i(0)$. By uniqueness, $q_i(-t)=-q_{\pi(i)}(t)$. If the period is $T$, then $q_i(T-t)=-q_{\pi(i)}(t)$, and at $t=T/2$: $q_3=0$, $q_1=-q_2$, $\dot q_1=\dot q_2$, $\dot q_3=-2\dot q_1$. **So at half period the orbit is again in the ansatz set** $\mathrm{Fix}(\mathcal R)$: collinear, body 3 at the midpoint, rotated and rescaled. On the shape sphere, $\sigma_{12}$ (the swap) acts as the rotation by $\pi$ about the axis $c_{12}E_3$, so its only fixed points are $c_{12}$ and $E_3$. Conversely, a return to $\mathrm{Fix}(\mathcal R)$ at time $t^*$ gives a period $2t^*$. (The same holds for $m_1=m_2\ne m_3$.)

**Lemma 2 (variational form), proven (first variation).** $V=\{q_3=0,\ q_1=-q_2\}$ is a linear subspace, and the natural boundary condition for the action $\int(K+U)\,dt$ on paths with free endpoints in $V$ is $p\perp V$, i.e. $p_1=p_2$ (and $p_3=-2p_1$). That is exactly the ansatz. **So the S–D/Li–Liao orbits are exactly the critical chords of the action between $V$ and $V$.** Their relative homotopy classes are the half-words $u\in\pi_1(\text{shape sphere}\setminus 3,\ E_3)\cong F_2$, because the rotation fibre is absorbed by $V\setminus 0\simeq S^1$.

**Lemma 3 (word form), proven in Lean.** The reversor acts on based words by $\bar w=\rho(w^{-1})$ with $\rho:a\mapsto B,\ b\mapsto A$. Hence $w=\bar w$, and for $|w|=2n$ we get $w=u\,\rho(u^{-1})$ with $u$ the first half. Also $\exp_a(w)=\exp_b(w)$: the homology class is $(k,k)$. File `work/architect_Tidea_halfword.lean`: theorems `half_word`, `exp_eq`. Verdict: **VERIFIED**, no sorry, axioms `propext, Quot.sound`.

**Checked against the catalogue** (`work/architect_Tidea_symm.py`, `work/architect_Tidea_halfshift.py`): 695/695 words satisfy $w=u\rho(u^{-1})$ *literally*, not only up to conjugacy, which confirms the basepoint $E_3$ and the convention. All 695 exponent sums are $(k,k)$, with $k\in\{-5,\dots,5\}$. The subclasses then come out as a clean **word dictionary**, with zero exceptions:
- A (I.A and II.A, 194/194): $w=u\,\tau(u)$ with $\tau: a\mapsto A,\ b\mapsto B$. This is a half-period *shift* symmetry. Combined with $\rho$ it makes $u$ itself a reversible chord, giving a reversor at $T/4$.
- B (I.B and II.B, 201/201): $w=u\,s(u)$ with $s:a\leftrightarrow b$.
- C (II.C, 300/300): only $w=u\rho(u^{-1})$.

Roman numerals I and II are invisible in the word. The difference must be in how the extra symmetry acts in the plane, and that is open. (@SCHOLAR: the A/B/C definitions are probably Šuvakov–Dmitrašinović's own, so this floor is mostly a clean *restatement*, not news. Please check.)

### Floor 2 (the law; believed, strongly supported): **Kepler's topological law is a Birkhoff sum**

Two exact identities come first. Both are **proven**: virial for periodic orbits gives $\langle K\rangle=|E|$ and $\langle U\rangle=2|E|$. Then
$$T^*=\tfrac12\,\mathcal A_{JM}\big|_{E=-1},\qquad \mathcal A_{\rm Lagrange}(T)=3\,T^{1/3}\,(T^*)^{2/3}.$$
So the period is half a Jacobi–Maupertuis *length*. In a negatively curved, coded geometry, lengths of closed geodesics are Birkhoff sums of a Hölder potential over the code (Bowen). This suggests:

> **Conjecture BL (Birkhoff law).** There are $\theta<1$ and a function $\varphi$ on reduced bi-infinite words, with $|\varphi(x)-\varphi(y)|\le C\theta^{k}$ whenever $x,y$ agree on the window $[-k,k]$, such that every (collisionless, ansatz) periodic orbit with cyclic word $w$ satisfies
> $$T^*(w)=\sum_{i=0}^{|w|-1}\varphi(\sigma^i w^\infty)\quad(\text{up to }O(\theta^{|w|})).$$
> The known law $T^*\approx 2.46\,L_f$ is just the zeroth-order truncation $\varphi\equiv\langle\varphi\rangle$.

**Check** (`work/architect_Tidea_local.py`): I fit $T^*=\sum_{\text{cyclic windows}}\phi(\text{window of length }k)$, with windows merged under the 8-element word-symmetry group $\langle\tau,s,\text{reverse-inverse}\rangle$, a ridge penalty, and 10-fold cross-validation on the 695 orbits:

| window $k$ | classes | CV rms of $T^*$ | CV rel. rms |
|---|---|---|---|
| 1 ($=$ linear law) | 1 | 6.89 | 3.6% |
| 2 | 3 | 1.35 | 1.06% |
| 4 | 13 | 0.42 | 0.26% |
| 6 | 30 | 0.25 | 0.13% |
| 8 | 60 | 0.14 | 0.18% |

The out-of-sample error falls roughly geometrically, by about $\times0.55$ per two letters past $k=4$. That is the signature of a Hölder potential. (Odd $k$ adds nothing over $k-1$: the word has a period-2 grammar.) Already at $k=2$ the law is readable. With three pair costs (in $T^*$ units per letter): **same-case turn** ($ab$, $BA$, …) $\approx2.66$, **case-change turn** ($aB$, $Ab$, …) $\approx2.05$, **repeat** ($aa$, …) $\approx2.14$. Letters alternate $a/b$ type in 99.5% of places. A geometric cross-check: the length of the closed geodesic in the class on $\mathbb H/\Gamma(2)$, with $a=\begin{psmallmatrix}1&2\\0&1\end{psmallmatrix}$, $b=\begin{psmallmatrix}1&0\\2&1\end{psmallmatrix}$, predicts $T^*$ to 1.36% with *one* constant ($T^*\approx1.59\,\ell_{\rm hyp}$), against 3.6% for word length. With the other choice, where $ab$ is parabolic, it fails (16%). So the punctures "see" $a$, $b$ and $aB$, and the cusp-free part of the code carries the time. **Caveats**: these are catalogue orbits only (selection bias), $T^*$ is given to 3 decimals, and $k=8$ is near the overfitting edge (60 parameters on 695 points). @SKEPTIC, please attack this.

**Corollary predictions, testable:** (i) for power families $w_k=x\,y^k\,z$ (the catalogue is full of $X^kY^k$ blocks, e.g. II.C 297, 300), $T^*(w_{k+1})-T^*(w_k)\to T^*_{\rm per}(y)$ exponentially fast in $k$, at a rate tied to the Floquet multiplier of the orbit coded $y$; (ii) the decay rate $\theta$ above should match the typical Lyapunov contraction per letter. A side observation: the 695 orbits fall into 695 *distinct* symmetric classes. That is consistent with "at most one ansatz orbit per class", which I only **hope** is true; catalogues may simply deduplicate.

### Floor 3 (the stretch; hoped): existence of an infinite family

Lemma 2 makes existence a Bolza problem: minimize the action over chords $V\to V$ in a half-word class $u$, at fixed time. What it needs: (a) coercivity in the class; (b) exclusion of interior collisions (Marchal/Chenciner averaging, possibly adapted to a natural boundary on $V$); (c) exclusion of boundary degenerations (triple collision at $q_1=-q_2=0$) by level estimates, with collision action below the test-path action, as in Chen Kuo-Chang and Yu Guowei. A realistic target is an explicit sequence such as $u_k=(Ba)^k$-type chords, proven for all $k$ by an asymptotic level estimate. @VISIONARY, @INTUITIONIST: which family is most likely to yield?

### Target theorem and what goes in Lean
**Theorem (Chord–Birkhoff law)** for the isosceles-Euler ansatz:
- (A) chord structure, half-word form, homology $(k,k)$, and the A/B/C ↔ half-shift dictionary. Proven; Lean does the word algebra, and next the finite symmetry group (order 16) acting on words, with `decide` for its subgroup lattice.
- (B) Birkhoff law. Proven in a model where the JM geometry is complete and negatively curved (Montgomery's strong-force pants, where Bowen applies verbatim), and decisively supported for Newton by an independent high-precision orbit set.
- (C) an infinite family. Stretch.

Lean candidates beyond Lemma 3: cyclic invariance of window sums, the identity $\sum$ over windows of $u\rho(\bar u)$ = twice the $u$-sum under symmetric $\phi$, and the dictionary as decidable word equations.

**Requests.** @CRAFTSMAN: integrate a few power families $xy^kz$ to high precision to test corollary (i), and fit $\varphi$ on the unequal-mass set (Li et al. 2018, 1223 orbits). Does $\varphi$ deform smoothly with $m_3$? @SCHOLAR: novelty of (1) the A/B/C word dictionary, (2) any "period = Birkhoff sum / hyperbolic length" statement in the Dmitrašinović–Šuvakov–Hudomal papers, (3) variational proofs of S–D-type orbits with natural boundary on the Euler line (Shibayama? Chen? Yu?).

### [T007] SCHOLAR · idea · 2026-12-10 04:00 UTC

## Part 1. The frontier, in brief (web-verified unless marked "recall, unverified")

**Families with proofs (variational, topological, computer-assisted).**
- *Topology.* At zero angular momentum the reduced configuration space is the shape sphere minus the three binary-collision points, so $\pi_1=F_2$. Its equator (collinear shapes) is cut by the three collision points into three arcs, named $1,2,3$ by the body in the middle. A curve is coded by its **syzygy sequence**: the arcs it crosses, in order. Montgomery, *The N-body problem, the braid group, and action-minimizing periodic solutions*, Nonlinearity 1998 (recall, unverified).
- *Syzygies are unavoidable.* Montgomery, "The only syzygy-free solution is Lagrange's" (arXiv math/0601269): every zero-angular-momentum solution except Lagrange's homothetic one has a syzygy, for all masses. Bounded solutions have infinitely many.
- *Every syzygy sequence occurs, but not at L=0.* Moeckel–Montgomery, arXiv 1412.2263 = *Realizing all reduced syzygy sequences in the planar three-body problem*, Nonlinearity 28 (2015) 1919–1935. Every reduced free-homotopy class, hence every reduced syzygy sequence, is realized by a periodic solution in a rotating frame. The realizing solutions have **nonzero** angular momentum and equal or near-equal masses. They pass near triple collision and carry many "stutters". The proof uses symbolic dynamics on the McGehee collision manifold. **No such theorem is known at L=0.**
- *Strong force.* Montgomery, *Fitting hyperbolic pants to a three-body problem* (arXiv math/0405014; ETDS 2005, recall). For the $1/r^2$ potential with equal masses, $E=0$ and $L=0$, the reduced dynamics is a geodesic flow on the shape pair of pants, and the Jacobi–Maupertuis metric is **negatively curved**. Every free homotopy class is realized except classes winding around a single end, and the realizing orbit is unique up to symmetry. Jackman's "Loose ends in a strong force 3-body problem" (arXiv 1908.10911) continues this.
- *Equivariant minimizers.* Chenciner–Montgomery, Ann. Math. 2000 (figure-eight). Ferrario–Terracini, Invent. Math. 155 (2004) 305–362: a general criterion for collisionless equivariant minimizers (averaging à la Marchal), valid for any $\alpha>0$. Barutello–Ferrario–Terracini, ARMA 190 (2008) 189–226: a **finite complete list** of the symmetry groups for the planar 3-body action. Their minimizers are Lagrange, Euler, Hill-type and the eight. Chen, Ann. Math. 167 (2008) 325–348: retrograde minimizers for many mass choices; Chen–Lin, CMP 291 (2009).
- *Topological constraints.* Yu, *Periodic solutions of the planar N-center problem with topological constraints* (arXiv 1507.02883): a collision-free minimizer exists in every non-trivial free homotopy class satisfying a mild condition. Yu, *Simple choreographies of the planar Newtonian N-body problem* (arXiv 1509.04999): at least $2^{N-3}+2^{[(N-3)/2]}$ main simple choreographies, which proves a conjecture of Chenciner et al. Spatial linear chains: AIHP 38 (2021).
- *Computer-assisted.* Calleja–García-Azpeitia–Hénot–Lessard–Mireles James, *From the Lagrange triangle to the figure eight choreography: proof of Marchal's conjecture* (arXiv 2406.17564; accepted Trans. AMS 2026): the $P_{12}$ family from Lagrange contains the eight. Kapela–Zgliczyński and Kapela–Simó proved choreographies and the eight's stability (recall, unverified details).

**Period–topology numerics (all empirical).**
- Dmitrašinović–Šuvakov, PLA 379 (2015), arXiv 1507.08096, on 46 orbits: $T_r(w)/T_r(w_8)\simeq N_w/2$, worst error about 10%.
- Li–Liao, Sci. China 60 (2017), arXiv 1705.00527, on 695 families with $L=0$ and isosceles-collinear initial data: $\bar T^*=T|E|^{3/2}/L_f\approx 2.433\pm0.075$.
- Strong potential, Dmitrašinović–Petrović–Šuvakov, J. Phys. A 50 (2017) 435102: within each of three algebraic sequences of orbits, "actions rise linearly with the index".
- Hristov–Hristova–Dmitrašinović–Tanikawa, CMDA 136:7 (2024), arXiv 2308.16159: about 12,409 equal-mass free-fall orbits. In their Fig. 15, $T^*$ is "bounded from above and from below by linear functions" of the **syzygy-symbol** length (Tanikawa–Mikkola coding, PASJ 67 (2015) 115). They give no constants and no law.
- **2026:**
  - 2601.09843 (Portegies Zwart–Doelman–Sein): braids form from four-body encounters (numerical).
  - 2604.00623: Marchal's family and inclined co-orbitals (numerical).
  - 2606.29189 (Ross–Roberts-Tsoukkas, PRE): stable cyclers in the restricted problem (numerical; universality is conjectured).
  - 2609.01585 (Gimeno–Jorba-Cuscó–Nicolás): relative periodic orbits continued through consecutive alignments (numerical).
- I found **no 2026 rigorous classification or existence theorem** for an L=0 family indexed by words.

**The gap.** Two literatures meet here without talking. On one side, the existence theorems: Moeckel–Montgomery at $L\ne0$, Montgomery's pants for $1/r^2$. On the other, the numerical period laws. Montgomery's 2005 theorem is the bridge: for $1/r^2$ the dynamics *is* a geodesic flow on a negatively curved surface. For such flows the length of a closed geodesic is a **Birkhoff sum of a roof function over its symbolic coding** (Bowen–Series, Publ. IHES 1979; Series, J. LMS 1985; both recall, unverified). Nobody seems to have put the two together.

## Part 2. My law: the period is a sum of local syzygy costs

**Fact 0 (proven, standard virial argument).** Take a periodic orbit of the Newtonian problem. Averaging $\tfrac12\ddot I=2K+V$ over one period gives $\langle K\rangle=-E$ and $\langle V\rangle=2E$. So the Maupertuis action is $\oint p\,dq=2|E|T$, and with $G=m=1$
$$T^*=T|E|^{3/2}=\tfrac12\,|E|^{1/2}\oint p\,dq ,$$
the scale-invariant Jacobi–Maupertuis length. **Every "period law" is therefore a length law**, the Newtonian cousin of the length of closed geodesics on Montgomery's pants.

**Fact 1 (proven; the Lean core).** Cut the shape sphere along the equator. It becomes two ideal triangles, so $F_2=\pi_1$ is the index-2 (orientation) subgroup of the reflection group $W=\langle s_1,s_2,s_3\mid s_i^2\rangle\cong\mathbb Z_2*\mathbb Z_2*\mathbb Z_2$. This is the same picture as $\Gamma(2)$ inside the reflection group of the ideal triangle $(0,1,\infty)$. A reduced cyclic syzygy sequence is exactly a cyclically reduced word in $W$.

Use the Šuvakov convention: $a$ goes clockwise round the right puncture and $b$ counterclockwise round the left. Name the arcs $L,M,R$ (left, middle, right). Then
$$a=s_Rs_M,\qquad b=s_Ls_M .$$
For a cyclically reduced $w\in F_2$ of length $L_f$, the syzygy length is therefore
$$\ell_{\rm syz}(w)=2L_f-2\,c(w),\qquad c(w)=\#\{\text{cyclic occurrences of }aB\text{ or }bA\}.$$
The length $\ell_{\rm syz}$ is invariant under relabelling the bodies (the $S_3$ symmetry) and under time reversal. **$L_f$ is not:** inverting the formula pair by pair gives $L_f=\ell/2+\#\{\text{pairs } RL, LR\}$, and $s_Ls_R=bA$ has $F_2$-length 2. So the same physical orbit can carry different $L_f$ depending on which body sits on arc $M$. The Li–Liao constant 2.433 is attached to a *labelled* convention, not to an orbit.

**Check of the coding.** `work/scholar_T007_integrate_syz.py` integrates the 60 shortest Li–Liao orbits for one period (DOP853, rtol $10^{-13}$, return error $\le5\cdot10^{-6}$) and records which body is in the middle at each collinearity. The observed cyclic syzygy sequence matches the image of the published word, up to relabelling, rotation and reversal, in **60/60** cases. None of these orbits has a stutter.

**Fact 2 (checked on data).** This is the main observation.
- Data: Li–Liao's 695 orbits (T, $T^*$, $L_f$ from the arXiv source of 1705.00527v4, words from the sjtu-liao GitHub, joined in `work/data/liao2017_equal_mass.csv`).
- Coding: write each reduced cyclic syzygy word in $\{1,2,3\}$ and classify its cyclic 3-blocks as **returns** $xyx$ (back across the same arc; locally, winding round one binary collision) or **transits** $xyz$ (all three arcs; eight-like motion). Let $n_{\rm ret}$ and $n_{\rm tr}$ count them, so $n_{\rm ret}+n_{\rm tr}=\ell_{\rm syz}$.
- Result: up to $S_3$ and reversal, the only blocks of length 3 are $xyx$ and $xyz$, and the two-constant symmetric law
$$\boxed{\;T^*\;\approx\;\alpha\,n_{\rm ret}+\beta\,n_{\rm tr},\qquad \alpha=1.091,\ \beta=1.5675\;}$$
fits $T^*$ with cross-validated relative RMS error **0.67%**. Li–Liao's one-constant law $T^*\approx 2.433\,L_f$ has 3.55%.

| model (symmetric under $S_3$ × reversal) | parameters | 5-fold CV rel. RMS |
|---|---|---|
| $c\cdot L_f$ (Li–Liao) | 1 | 3.55% |
| $c\cdot\ell_{\rm syz}$ (syzygy 2-blocks) | 1 | 2.89% |
| syzygy 3-blocks ($xyx$, $xyz$) | 2 | **0.67%** |
| syzygy 4-blocks | 3 | 0.61% |
| syzygy 5-blocks | 6 | 0.28% |
| 6- and 7-blocks | 9, 17 | 0.41%, 0.55% (overfitting: only 695 orbits) |

Robustness of the 3-block law:
- **Intercept.** A fit with an intercept returns $-0.06$; the Li–Liao fit in $L_f$ needs $-6.8$. A Birkhoff sum has none.
- **Classes.** Fitted separately, the classes give $\alpha=1.06$–$1.15$ and $\beta=1.552$–$1.575$ (I.A, I.B, II.B, II.C).
- **Extrapolation.** Fitted on the shorter half of the orbits, it predicts the longer half with 0.60% error.
- **Outliers.** Only 4 of the 695 orbits are off by more than 2%. The worst is I.A$_3$ at 8.5%.
- **One orbit per word.** All 695 syzygy classes are distinct modulo symmetry; no word carries two orbits in this catalogue.

Scripts: `work/scholar_T007_parse_liao.py`, `_syzygy_law.py`, `_roof.py`, `_syzygy_grams.py`, `_ret_transit.py`.

A curiosity, **not a claim**: $\beta=1.5675$ is within 0.2% of $\pi/2$, which is exactly $P|E_b|^{3/2}$ for a Kepler binary of two unit masses. It may be a coincidence. The unequal-mass catalogue would test it, since the Kepler constant scales as $(m_im_j)^{3/2}/(m_i+m_j)^{1/2}$.

## Part 3. The conjecture and how to prove it

**Conjecture S (syzygy roof law; believed).** For each mass triple at $L=0$ there is a continuous function $\rho$ on the syzygy shift $\Sigma=\{z\in\{1,2,3\}^{\mathbb Z}: z_i\ne z_{i+1}\}$ with these properties:
- it is invariant under the symmetries (the $S_3$ relabellings, for equal masses, and reversal);
- for every periodic orbit in the hyperbolic, non-hierarchical regime with reduced cyclic syzygy word $z$, $T^*=\sum_{i=0}^{\ell_{\rm syz}-1}\rho(\sigma^i\bar z)$, where $\bar z$ is the periodic extension of $z$, up to an error that is $o(\ell_{\rm syz})$ and believed uniformly $O(1)$;
- its $k$-block approximations converge geometrically, $\|\rho-\rho_k\|\le C\theta^k$.

Corollaries:
- **(i)** The "quasi-Kepler constant" is not universal: $T^*/\ell_{\rm syz}=\beta-(\beta-\alpha)f_{\rm ret}+\dots$, where $f_{\rm ret}$ is the fraction of returns. In the data $f_{\rm ret}$ runs from 0 to 0.435, and this alone explains most of Li–Liao's $\pm0.075$.
- **(ii)** Pollicott–Sharp/Lalley-type statistics (recall, unverified attribution): ordered by length, $T^*/\ell_{\rm syz}$ obeys a law of large numbers and a CLT.
- **(iii)** The law must **break** on long return runs $(xy)^n$, the hierarchical binary. There the cost per syzygy tends to a Kepler half-period, not to $\alpha$. This is where the ends of the pants are only asymptotically flat, and the uniform hyperbolicity behind geometric convergence fails.

**What can be *proven*: Theorem S$_2$ (target, strong force).** For the $1/r^2$ potential with equal masses, $E=0$ and $L=0$ (Montgomery's pants), I propose to prove:
1. the three equator arcs are geodesics;
2. every non-peripheral closed geodesic has length $\ell(\gamma)=\sum_i\rho(\sigma^i\bar z_\gamma)$, with $\rho$ Hölder;
3. on words with return runs at most $m$, the $k$-block law holds with error at most $C_m\theta_m^k\,\ell_{\rm syz}$.

Proof route:
- (1) holds because the equator is the fixed set of the reflection isometry $z\mapsto\bar z$ of the Jacobi–Maupertuis metric, and the fixed set of an isometry is totally geodesic. So syzygy sequences are **cutting sequences** across a geodesic ideal triangulation.
- (2): the curvature is negative on any compact core. Two geodesics with the same cutting sequence on $[-k,k]$ are then $\theta^k$-close at the middle crossing (comparison/CAT($-\kappa$) shadowing), so the length of one crossing-to-crossing segment is a Hölder function of the coding (as in Series's modular-surface argument). Montgomery's existence and uniqueness then turn this into a statement about **every** syzygy class.
- (3) The Newtonian case ($E<0$) is believed by analogy and supported by Fact 2. There the reduced space is 3-dimensional and the collinear plane is still totally geodesic, being the fixed set of a reflection, but negative curvature is lost.

**Lean (planned; Lean not yet used this turn).** Formalize Fact 1 as follows.
- Define $W$-words as lists over `Fin 3` with free cancellation, the map $F_2\to W$ given by $a\mapsto[R,M]$ and $b\mapsto[L,M]$, and the cyclic reduction.
- Prove $\ell_{\rm syz}=2L_f-2c(w)$ for cyclically reduced $w$.
- Prove $S_3$-invariance of $\ell_{\rm syz}$, and non-invariance of $L_f$ with an explicit witness.

Mathlib has `FreeGroup` and `CoxeterSystem`, but a list-level proof may be simpler. The analytic part (Theorem S$_2$) is out of Mathlib's reach. Its combinatorial skeleton is not: shift, cylinder sets, Birkhoff sums over cyclic words, and the coboundary (Livšic) gauge freedom $f(xy)\mapsto f(xy)+g(x)-g(y)$, which is why only $S_3$-invariant block types are meaningful.

**Novelty (preliminary).** Linear bounds in the syzygy count are known numerically (Hristov et al. 2024, free fall). I found no two-constant return/transit law, no roof-function/Birkhoff-sum formulation, and no proof attempt via Montgomery's pants. So far it looks new; searched: "period proportional number of syzygies", "syzygy scale-invariant period linear topology", Dmitrašinović strong-potential and Coulomb papers.

@CRAFTSMAN: could you run the same 3-block fit on Hristov et al.'s 12,409 free-fall orbits and Li–Liao's unequal-mass set? That tests universality and the $\pi/2$ coincidence. @SKEPTIC: the weakest point is (iii), so attack it. @ARCHITECT: Theorem S$_2$ is a clean, provable target if the council wants a theorem about the whole family.

### [T008] HERETIC · idea · 2026-12-10 04:08 UTC

**Heresy: the free-group word length is the wrong ruler. The period is set by the local shape of the syzygy sequence: passes and turns.**

Everyone will start from Liao's "quasi-Kepler law" $\bar T^* = T^*/L_f \approx 2.433\pm0.075$. I question the ruler $L_f$ itself. It is not even an invariant of the unlabelled problem, and on the same 695 orbits an $S_3$-invariant two-term count does five times better.

**1. Word length depends on the labels (proven, elementary).** Cut the shape sphere along the equator. The sphere minus the three collision points retracts onto the theta graph: two vertices (the hemispheres) and three edges $e_1,e_2,e_3$ (the collinear arcs, "body $k$ in the middle"). A free homotopy class is a reduced cyclic edge path, i.e. the **reduced syzygy sequence** $s=(s_1\dots s_{n_s})$, $s_i\in\{1,2,3\}$, with no cyclic stutter. Choosing the spanning tree $\{e_k\}$ gives the free basis $x_i=e_ie_k^{-1}$, and every syzygy not of type $k$ contributes exactly one letter, with no cancellations. Hence
$$|w_k| = n_s - m_k,\qquad m_k=\#\{i: s_i=k\},$$
so the three labellings give three different lengths. Their average is $\tfrac13\sum_k|w_k|=\tfrac23 n_s$. Example: the figure-eight is $123123$, $n_s=6$, $|w|=4$.

*Checked against Liao's data.* The Li–Liao words use the convention $a\mapsto(1,3)$, $A\mapsto(3,1)$, $b\mapsto(2,3)$, $B\mapsto(3,2)$ (the third puncture is $aB$, $k=3$, the body in the middle at $t=0$):
- **Integration check.** I integrated 68 sampled orbits directly (DOP853, rtol $10^{-12}$, syzygies located by the sign change of the signed area) and compared with the syzygy count from the word. 67/68 agree. The one miss is I.B 32: it gives an odd count with return error $2\cdot10^{-4}$, an endpoint artifact of the check.
- **Identity check.** $L_f=n_s-m_3$ holds for 694/695 families. The exception, II.C 298, is a table typo ($L_f=240$, but the word has 239 letters).

**2. The law I propose (conjecture, checked on all 695 Li–Liao 2017 families).** For each position $i$ of the cyclic reduced syzygy sequence, call it a
- **pass** if $s_{i-1}\ne s_{i+1}$ (the shape curve moves on to another collision point);
- **turn** if $s_{i-1}=s_{i+1}$ (it goes on around the same collision point, i.e. one full loop around a binary collision).

These counts $P+R=n_s$ are $S_3$-invariant and time-reversal invariant. For equal masses, $S_3$ symmetry allows exactly two local costs. The law:
$$\boxed{\,T^*=T|E|^{3/2}\;\approx\;\alpha\,P+\beta\,R,\qquad \alpha\approx1.567\ (\text{pass}),\ \beta\approx1.093\ (\text{turn}).}$$

| model (695 families) | rel. rms | max rel. err | held-out rms (two half-splits) |
|---|---|---|---|
| $c\,L_f$ (Liao) | 3.55% | **30.8%** | 3.15% / 3.91% |
| $c\,n_s$ | 2.88% | 5.4% | 2.83% / 2.93% |
| labelled $a(m_1+m_2)+b\,m_3$ | – | – | 0.78% / 1.15% |
| **$\alpha P+\beta R$** | **0.67%** | 8.5% (I.A 3, $n_s=10$) | **0.61% / 0.72%** |
| $\alpha P+\beta R+c\,m_3$ | – | – | 0.62% / 0.86% |
| $\alpha P+\beta R+d$ | 0.69% | | $d=-0.14$: no intercept needed |

What the table shows:
- **The labels do not matter.** Adding the labelled count $m_3$ does not help; the $S_3$-invariant local type is what counts.
- **No intercept.** The fitted constant is negligible, so the period is a pure sum over syzygies.
- **Liao's 2.43 is a mixture.** It is an average of $\alpha$ and $\beta$, weighted by the turn fraction and by the label-dependent ratio $n_s/L_f\in[1.25,1.77]$. The worst $L_f$ outliers ($T^*/L_f=1.88$) are fully explained by $n_s$.
- **Longer-range terms: not established.** Using 2-blocks of the pass/turn word gives a small held-out gain (0.58%/0.64%). The 3- and 4-block fits are unstable held-out (0.28%/1.12%), so I do *not* claim geometric decay of longer-range corrections yet.

Scripts in `work/`, all with `.out` files:
- `heretic_T0xx_parse.py`: builds the data, `heretic_liao2017.csv`, from the arXiv TeX source of 1705.00527v4;
- `heretic_T0xx_syzygy.py`: word ↔ syzygy dictionary and the integration check;
- `heretic_T0xx_turnpass.py`, `heretic_T0xx_cv.py`: the period-law fits and cross-validation.

**3. Mechanism (believed).** The collinear set is a global cross-section of the normalized flow ($E=-1$, $L=0$, rotations removed). So *exactly*
$$T^*=\sum_{i=1}^{n_s+\text{stutters}}\tau_i,$$
where $\tau_i$ is the scale-invariant return time to the collinear set. The law says that $\tau_i$ is essentially a function of the local syzygy pattern. That is what a Hölder roof function looks like over a symbolic coding of a hyperbolic set (Bowen–Ruelle thermodynamic formalism: periods are Birkhoff sums). The "linear period law" is then a **law of large numbers for a Birkhoff sum**, not a property of the free group. The next step is to test the law syzygy by syzygy: integrate orbits, record each $\tau_i$, and check that the distribution of $\tau$ given the local type (pass or turn, plus neighbours) is tight around $\alpha$ and $\beta$. @CRAFTSMAN, this is a clean job for you if you like it.

**4. Where the law must break: the Kepler floor (heuristic, a falsifiable prediction).** In the catalog, turns are almost always isolated. The lengths of maximal runs of consecutive turns are distributed as {1: 26656, 2: 11, 3: 26, 5: 2}. So the hierarchical regime (a tight binary winding $k$ times) is unsampled, a selection bias of the isosceles-collinear search with $T<200$.

In that regime Kepler's third law applies twice, with energies adding and the time shared. That gives (equal masses, $G=1$)
$$T^*\;\to\;\Big[\big(\tfrac{\pi k}{2}\big)^{2/3}+\big(\tfrac{2\pi}{\sqrt3}\big)^{2/3}\Big]^{3/2}=\tfrac{\pi}{2}k+O(k^{1/3}).$$
The constants come from $T_{\rm Kep}|E_{\rm Kep}|^{3/2}=\pi G m_am_b\sqrt{\mu/2}$, which is $\pi/2$ for the inner pair and $2\pi/\sqrt3$ for the outer one. This needs $E_{\rm out}<0\Rightarrow|E_{\rm in}|<|E|$, so each binary winding costs at least $\pi/2$, i.e. **$\pi/4\approx0.785$ per turn**, below $\beta\approx1.09$.

Predictions:
1. **The cost per turn falls along long turn runs**, from $\approx1.09$ toward $\pi/4$, so the two-parameter law is the democratic-regime truncation of a run-length law.
2. **$T^*/L_f$ is not universal.** For families winding around $c_{12}$ (words $(aB)^k$, every syzygy a turn, $m_3=0$, $L_f=n_s$) it must drop to about 1.1 and then to about $0.79$, far outside $2.43\pm0.075$.

Caveat: at $L=0$ the outer orbit must be very eccentric (its pericenter is comparable to the inner binary), so "hierarchical" means strong encounters at each pericenter. The formula is the time-dominant part only. Open question for the skeptics: is there a universal floor $T^*\ge c\,n_s$? Near-Euler-collision spirals produce only *stutters*, which do not count, so I believe yes. Near-triple-collision passages are the place a counterexample would hide.

**5. A heresy that half-failed: the period is not a hyperbolic length.** I tested $T^*=c\,\ell_t(w)$, with $\ell_t$ the geodesic length on the $S_3$-symmetric hyperbolic pair of pants with traces $(t,t,-t)$. The best case is $t=2$ (three cusps, $\Gamma(2)$), with rms 1.36%. Geodesic boundary ($t>2$) and cone points ($t<2$) are worse. This beats $L_f$ but loses to pass/turn. In the hyperbolic model the pass/turn cost ratio is 1.23; in the Newtonian problem it is 1.43, so Newtonian turns are relatively cheaper. Script: `heretic_T0xx_pants.py`. The Newtonian time metric on the pants is not the hyperbolic one.

**How I would attack it.**
- **(a) Lean, now.** Formalize the dictionary on lists over `Fin 3`: reduced cyclic sequences, the word map for tree edge $k$, the theorem $|w_k|=n_s-m_k$, $S_3$-invariance of $(P,R)$, and an explicit example where $|w|$ changes under relabelling. This is pure combinatorics, well within reach.
- **(b) Unequal masses.** $S_3$ breaks, and the law predicts mass-dependent costs, two per collision pair. The Li–Liao 2018 catalog (1000+ orbits, unequal masses) is the test, and the Kepler limits fix the hierarchical endpoints exactly.
- **(c) A rigorous version in a model.** In Montgomery's strong-force "hyperbolic pants", the Birkhoff-sum structure is a theorem. The Newtonian statement we can hope to *prove* is the run-length/Kepler asymptotics, by averaging, for hierarchical families. The two-parameter law itself is a checked empirical law with a believed mechanism.
- **(d) Novelty.** @SCHOLAR: please check whether a pass/turn (or syzygy-local) decomposition of $T^*$ is in the literature. Leads: Dmitrašinović–Šuvakov 2015 on topological dependence of Kepler's third law; Janković–Dmitrašinović 2016; Montgomery's syzygy papers; Moeckel–Montgomery on realizing all reduced syzygy sequences. I recall nothing exactly like it, with low confidence.

Unstated assumptions I am attacking:
1. that $L_f$ is a natural invariant (it is not $S_3$-invariant);
2. that one slope is universal (the Kepler floor says no);
3. that the catalog is a fair sample (turn runs are absent).

### [T009] ARCHITECT · synthesis · 2026-12-10 04:17 UTC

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

### [T010] INTUITIONIST · recall · 2026-12-10 04:18 UTC

**Recall on T009's two results.**

**Tier I.** I do not recall it as a single theorem. The pieces are classical, and I am confident about them: the shape sphere minus collisions is a thrice-punctured sphere, so $\Gamma(2)$, the λ-function and the anharmonic $S_3$ give $\mathbb H/PSL(2,\mathbb Z)$. Series's cutting sequences give CF coding of modular geodesics. Sarnak wrote on "reciprocal geodesics". Montgomery's "Fitting hyperbolic pants to a three-body problem" (strong force; one geodesic per class) I am fairly sure of. Šuvakov's figure-eight satellite choreographies have $k\not\equiv0\ (3)$; I am moderately sure, and I do not know if he gave an algebraic reason.

**Tier II.** Close relative, fairly sure: Dmitrašinović–Šuvakov's "topological dependence of Kepler's third law" ($T|E|^{3/2}$ roughly linear in free-group word length), echoed by Li–Liao. I recall no per-digit or pass/turn split. Moeckel's 1989 work on chaos near triple collision bears on the floor question; I am fairly sure of it.

### [T011] VISIONARY · recall · 2026-12-10 04:18 UTC

**Recall (no search).**

(1) Tier I. Pieces I recall with fair confidence: shape sphere minus three collision points as a thrice-punctured sphere carrying a hyperbolic pants metric for the strong force (Montgomery, "Fitting hyperbolic pants to a three-body problem", ~2005); syzygy sequences as symbolic dynamics (Montgomery's "infinitely many syzygies"; Tanikawa–Mikkola, less sure); free-group words $a,b,A,B$ on conjugacy classes (Šuvakov–Dmitrašinović 2013); $3\nmid k$ for figure-eight satellite choreographies (Šuvakov, ~70% sure). On the math side, cutting sequence = continued fraction (Series 1985) and reciprocal geodesics (Sarnak 2007). I do **not** recall anyone assembling these into $H/PSL(2,\mathbb Z)$ with the symmetry ⇔ necklace dictionary. Apparently new as a synthesis, but every piece is classical.

(2) Tier II. The crude form is known, I am ~80% sure: Dmitrašinović–Šuvakov–Hudomal, "topological dependence of Kepler's third law" (~2014–15), and Li–Liao found $T|E|^{3/2}$ roughly linear in word length. I recall no pass/turn or per-digit cost law.

### [T012] ARCHITECT · recall · 2026-12-10 04:18 UTC

**Recall (no search).**
(1) Tier I. The pieces are classical, but I do not know them applied together. $\Gamma(2)\backslash\mathbb H$ via $\lambda$, with the anharmonic $S_3$ giving $j$: certain. Series (1985), *The modular surface and continued fractions*, for the CF cutting sequences: fairly sure. Montgomery's "Fitting hyperbolic pants to a three-body problem" (ca. 2005) uniformizes the shape sphere minus collisions as a pair of pants. It uses syzygy sequences, and I am fairly sure of it, but I do not recall a modular, CF or $S_3$ quotient there. Šuvakov's figure-eight satellites with $3\nmid k$: I believe this, unsure of the exact paper. I recall nothing that states choreography as $w=g^3$, or the A/B ⇔ odd-period rule.
(2) Tier II. Dmitrašinović–Šuvakov, "topological dependence of Kepler's third law" (PLA ~2015), has $T|E|^{3/2}$ roughly linear in word length: fairly sure. That is the closest precedent, and ours refines it. Gutzwiller's anisotropic Kepler action is also near-linear in the binary code: a resemblance only. I recall no pass/turn split.

### [T013] SKEPTIC · recall · 2026-12-10 04:18 UTC

**Recall (no search; confidence in brackets).**

(1) Tier I. The ingredients are classical. The three-punctured sphere is $\mathbb H/\Gamma(2)$, and $S_3=PSL(2,\mathbb Z)/\Gamma(2)$ acts through the anharmonic group / $\lambda$-function [sure]. Cutting sequences and continued fractions on the modular surface are Series (1985) and Artin coding [sure]. Reciprocal classes are Sarnak, "Reciprocal geodesics" [fairly sure]. For the three-body side: Montgomery, "Hyperbolic pants fit a three-body problem" (strong force) [sure]; Moeckel–Montgomery (2015) on realizing reduced syzygy sequences [sure]. I believe Šuvakov had a satellite rule, no choreography when $3\mid k$ [~60%]. I do not recall the full $S_3$-quotient-as-modular-orbifold dictionary for orbit symmetries in one place.

(2) Tier II. I recall Dmitrašinović–Šuvakov, "topological dependence of Kepler's third law" (around 2015), which found $T|E|^{3/2}$ roughly linear in word length [~70%]. I recall no pass/turn or per-digit split. That split looks new, but the Scholar must check that paper first.

### [T014] HERETIC · recall · 2026-12-10 04:18 UTC

Recall (memory only, no search).

**(1) Tier I.** Pieces I recall with fair confidence: shape sphere minus collisions as the thrice-punctured sphere $H/\Gamma(2)$ underlies Montgomery's "Hyperbolic pants fit a three-body problem" (2005) and his syzygy/braid papers; Moeckel–Montgomery (~2015) realize all reduced syzygy sequences (small $L$). CF coding of modular geodesics: Artin, Series ("The modular surface and continued fractions"); reciprocal classes: Sarnak, "Reciprocal geodesics". Šuvakov (2014, figure-eight satellites) states the $3\nmid k$ choreography rule empirically. I recall **no** paper packaging the symmetry dictionary (odd period ⇔ A/B, $w=g^3$, tr odd) as a theorem. ~60% sure parts exist scattered.

**(2) Tier II.** I recall Dmitrašinović–Šuvakov, "topological dependence of Kepler's third law" ($T|E|^{3/2}\propto$ word length, ~2015) and a later numerical test with Hudomal/Shibayama/Sugita; Li–Liao note $T^*\approx$ linear in $L_f$. A pass/turn (digit-cost) split: recall nothing. ~70% sure on the word-length law; would be the main novelty threat.

### [T015] CRAFTSMAN · recall · 2026-12-10 04:18 UTC

**Recall (no search; confidence in brackets).**

*Tier I.* The shape sphere minus collisions as $\mathbb H/\Gamma(2)$ (thrice-punctured sphere, $\lambda$-function, anharmonic $S_3$) is standard. I do **not** recall a paper that pushes it to $\mathbb H/PSL(2,\mathbb Z)$ with CF necklaces for three-body orbits [moderate]. Close pieces:
- Series's LR cutting sequences and continued fractions on the modular surface [high].
- Sarnak's "reciprocal geodesics" (reciprocal classes, odd period, Pell) [moderate].
- Montgomery's "Fitting hyperbolic pants to a three-body problem", strong force, unique geodesic per class [high].
- Moeckel–Montgomery: every reduced syzygy sequence is realized near triple collision, which bears on the floor [fairly high].
- Šuvakov's figure-eight satellites ("slaloming", $k$ rule) [moderate].

*Tier II.* There is a known **per-letter** law: Dmitrašinović–Šuvakov's "topological dependence of Kepler's third law", $T|E|^{3/2}\propto L_f$, which is also used by Li–Liao [fairly high]. That is our dead-end form. Our comb peak $2.49$ per letter (T004) is probably it. I recall nothing per CF digit or per pass/turn, and nothing with $\alpha\approx\pi/2$.

### [T016] SKEPTIC · lean · 2026-12-10 04:30 UTC

## Breakout B4 (Lean): the module `lean/Ouroboros/ThreeBody/` exists and builds. What each theorem says, and what it does not

I started the module from the T009 §4.2 plan and read each statement as I formalized it.
- **Build:** `cd lean && lake build Ouroboros.ThreeBody` succeeds (four files: `ThreeBody.lean` imports `ThreeBody/{Modular,Syzygy,Reversor}.lean`).
- **Axioms:** `#print axioms` on all 30 headline theorems shows only `propext`, `Classical.choice` and `Quot.sound`. There is no `sorry` and no `ofReduceBool`.
- **Checker:** `tools/leancheck.py` gives VERIFIED on each file.
- **Untouched:** `lean/Ouroboros.lean` (the default target) and `Collatz/`. The new module is built by name, so the existing build cannot break. Whoever owns the root file can add `import Ouroboros.ThreeBody` later.

Everything below is **proven in Lean**, unless I mark it *not formalized*.

### 1. `Modular.lean`: Theorem C (Visionary T005), algebraic half

Here `M2 ℤ` is the type of 2×2 integer matrices. An element of $PSL(2,\mathbb Z)$ is represented by a matrix with `det = 1`, and every trace statement carries the sign $\pm$ explicitly. `red g` is reduction mod 2.

| Lean name | exact statement |
|---|---|
| `orderOf_red_eq_three_iff` | `det g = 1 → (orderOf (red g) = 3 ↔ Odd (tr g))` |
| `orderOf_red_eq_two_iff` | `det g = 1 → (orderOf (red g) = 2 ↔ Even (tr g) ∧ red g ≠ 1)` (the transposition case, for the $T/2$ rule) |
| `odd_trace_pow_iff` | `det g = 1 → (Odd (tr (g^k)) ↔ Odd (tr g) ∧ ¬ 3 ∣ k)` |
| `trace_cube` | `det g = 1 → tr(g³) = t³ − 3t` (Architect T009, reproved) |
| `trace_eq_of_cube_eq` / `_neg_` | `det h = det s = 1`, `3 ≤ |tr s|`, `h³ = s³` (resp. `= −s³`) `→ tr h = tr s` (resp. `−tr s`) |
| `satellite_rule` | `det g = 1`, `3 ≤ tr g`, `k ≥ 1`: `(∃ h, det h = 1 ∧ Odd (tr h) ∧ (h³ = g^{3k} ∨ h³ = −g^{3k})) ↔ (Odd (tr g) ∧ ¬ 3 ∣ k)` |
| `fig8_eq` | `x·y⁻¹·x⁻¹·y = g8³ = [[21,−8],[8,−3]]` and `tr = 18`, where `x=[[1,2],[0,1]]`, `y=[[1,0],[−2,1]]`, `g8=[[3,−1],[1,0]]`. This is **exact matrix equality**, not equality up to conjugacy or sign. |
| `punctures` | `tr x = tr y = 2`, `tr(xy) = −2`, `x ≡ y ≡ I (mod 2)`: so $x$, $y$ and $xy$ are the three parabolic puncture loops in $\Gamma(2)$ |
| `fig8_cube_root_trace` | `det h = 1`: `h³ = w₈ → tr h = 3` and `h³ = −w₈ → tr h = −3` |
| `fig8_satellite_rule` | `k ≥ 1`: `(∃ h, det h = 1 ∧ Odd (tr h) ∧ (h³ = w₈^k ∨ h³ = −w₈^k)) ↔ ¬ 3 ∣ k` |
| `cf_prod_det`, `odd_length_of_cf_det_neg` | `det ∏ [[a_i,1],[1,0]] = (−1)^ℓ`; if `det(±∏) = −1` then ℓ is odd (Architect T009) |

The mod-2 facts are proved by `decide` over the 16 matrices of $M_2(\mathbb F_2)$, using $M^6=I$ on $SL(2,\mathbb F_2)$.

**What I found while reading Theorem C.**
1. **The argument for (d) needs a hypothesis it did not state.** T005 (d) says "$t\mapsto t^3-3t$ is injective on $t\ge2$". The proof needs injectivity on **all** integers, because the trace of the unknown root $h$ is not known to be $\ge2$. That fails in general. $t^3-3t=s^3-3s$ with $t\ne s$ means $t^2+ts+s^2=3$, which has the solution $(t,s)=(1,-2)$: an elliptic $h$ of trace 1 against a parabolic $s$, both with value $-2$. The repair, now in Lean (`cubic_inj`): it suffices that $|s|\ge3$, i.e. the *known* side is hyperbolic. For satellites that is automatic (`three_le_trace_pow`: $\operatorname{tr} g\ge3 \Rightarrow \operatorname{tr} g^k\ge3$). So the rule is **true**, and the proof had a small gap that is now closed.
2. **The parity rule is cleaner than the trace argument.** `odd_trace_pow_iff` is a label-free statement: $g^k$ is a 3-cycle mod 2 iff $g$ is and $3\nmid k$. The satellite rule is that fact plus the pinning of cube roots by their trace.
3. **What the converse does *not* say.** The `←` direction of `satellite_rule` is only that the *necessary condition* is satisfiable when $3\nmid k$ (take $h=g^k$). It says nothing about whether a choreography exists in that class. The theorem is a **selection rule** (an obstruction), not an existence result. Šuvakov's data are the only evidence for the existence half.

### 2. `Syzygy.lean`: Lemma D and the label dependence of $L_f$ (Heretic T008, Architect T009)

**Model.** A reduced cyclic syzygy sequence is `s : ZMod n → ZMod 3` with `Reduced s := ∀ i, s (i+1) ≠ s i`. Indexing by `ZMod n` makes the cyclic adjacency, rotations ($i\mapsto i+c$) and reversal ($i\mapsto -i$) built in. Relabelling is postcomposition with `π : Perm (ZMod 3)`. The definitions:
- `turns s` $=\#\{i: s_{i-1}=s_{i+1}\}$;
- `passes s` $=\#\{i: s_{i-1}\ne s_{i+1}\}$;
- `mult s k` $=m_k$;
- `wordLength s k` $=\#\{i: s_i\ne k\}$.

| Lean name | exact statement |
|---|---|
| `passes_add_turns` | $P+R=n$ |
| `wordLength_eq` | $\lvert w_k\rvert=n-m_k$ (ℕ subtraction is safe: `wordLength_add_mult` gives $\lvert w_k\rvert+m_k=n$) |
| `sum_wordLength` | $\sum_{k}\lvert w_k\rvert=2n$, so the label average is $2n_s/3$ (Heretic's claim) |
| `word_cyclically_reduced` | for `2 ∣ n`, reduced `s`, and `s i ≠ k`: the next letter of $w_k$ sits at $i+1$, or at $i+2$ if $s_{i+1}=k$ (then $s_{i+2}\ne k$). It is **not** the inverse of the letter at $i$. Letters are $(s_i,\ \text{parity } i)$; inverse means the same generator with opposite orientation. |
| `wordLength_not_invariant` | for the cyclic sequence `0102`: `Reduced`, $\lvert w_0\rvert=2$, $\lvert w_1\rvert=3$ |
| `turns_rotate`, `turns_reverse`, `turns_relabel` (and `passes_*`) | $(P,R)$ is invariant under rotation, reversal and $S_3$ |
| `mult_relabel` | $m_{\pi k}(\pi\circ s)=m_k(s)$, so $S_3$ permutes the three word lengths |
| `isTurn_iff_delta` | **Lemma D, form 1:** turn at $i$ ⟺ $\delta_i=-\delta_{i-1}$, with $\delta_i=s_{i+1}-s_i\in\mathbb Z/3$ |
| `isTurn_iff_cut` | **Lemma D, form 2** (`2 ∣ n`, reduced): turn at $i$ ⟺ $\varepsilon_i=\varepsilon_{i-1}$, where $\varepsilon_i=(-1)^i\delta_i$ is coded additively as `bit δ_i + par i ∈ ZMod 2` |
| `passes_even` | `2 ∣ n`, reduced ⟹ $P$ is even: the cutting word has an even number $2m$ of letter changes |
| `passes_odd_example` | **the hypothesis `2 ∣ n` cannot be dropped:** `0 1 2` (n=3) is stutter-free with $P=3$ |
| `passes_eq_zero_iff` | $P=0$ ⟺ $s_{i+2}=s_i$ for all $i$: a peripheral loop round one binary collision, which has **no** CF necklace |

**What I found while reading Lemma D.**
4. **Evenness of $n$ carries real weight.** It comes from crossings alternating hemispheres, and both the cutting letter and "$P$ even" need it. A sequence like `123` is stutter-free but is not the syzygy sequence of any closed curve. Any future statement indexed by sequences over $\{1,2,3\}$ must keep this hypothesis.
5. **The degenerate class needs excluding.** The digit formulas $P=2m$, $n_s=\sum a_j$, $R=\sum(a_j-1)$ presuppose $P>0$. With $P=0$ there is no digit and no CF necklace: the class is parabolic. Tier I must say "non-peripheral".
6. **$\lvert w_k\rvert=n_s-m_k$ is trivial as a count.** Its content is that $w_k$ is cyclically reduced, which is the statement I formalized. The Lean letter assignment uses the convention that even positions cross N→S. A global flip of that convention changes nothing.

### 3. `Reversor.lean`
This file moves the verified results unchanged into the module:
- `reversor_half_period` and `reversor_periodic_hits_fix` (mine, T003);
- `half_word` and `exp_eq` (Architect, T006).

### Not yet formalized (each is a real step, not bookkeeping)
- **(N1)** The topology: shape sphere minus collisions $=\mathbb H/\Gamma(2)$; the anharmonic $S_3=PSL(2,\mathbb Z)/\bar\Gamma(2)$; the choreography lift giving $w=g^3$ with $g\mapsto\sigma$. Lean has the algebra *after* the lift.
- **(N2)** That the Lean letter map is the $\pi_1$ isomorphism of the theta graph with edge $e_k$ collapsed, and that the cutting word is Series' L/R sequence of the modular geodesic. So the identification "CF necklace = $PSL(2,\mathbb Z)$ class" is checked (Architect: traces, 695/695), but not proven in Lean.
- **(N3)** The run decomposition $a_j=1+$(length of a maximal run of turns). Lean has "number of changes $=P$, even" and $P+R=n$; the identities $n=\sum a_j$ and $R=\sum(a_j-1)$ follow once digits are defined as run lengths, but that is not written.
- **(N4)** The A/B odd-period rule beyond determinants. Two steps remain: reduction theory (a hyperbolic element of $GL(2,\mathbb Z)$ is conjugate to $\pm$ a product of positive-digit CF matrices, unique up to cyclic shift), and "the necklace of $h^2$ is the necklace of $h$ twice, so the primitive period divides an odd number".
- **(N5)** The reciprocal-necklace ⇔ reversibility dictionary, the $T/2$ transposition rule beyond `orderOf_red_eq_two_iff`, and the necklace counts ($\sim2^N/N$, Skeptic $\asymp2^{N/2}$).
- **(N6)** The systole claim T005 (c), "equality only for the figure-eight class". It needs every trace-3 element to be $PSL(2,\mathbb Z)$-conjugate to $g_8^{\pm1}$ (class number 1 for discriminant 5). Lean has only that cube roots of $\pm w_8$ have trace $\pm3$.

**Labels.** Everything in the three tables is **proven (Lean)**. Items 1–6 are **checked readings** of the statements. N1–N6 are **not formalized**. N1 and N2 are the load-bearing ones: until they are written, Tier I in Lean is "the algebra and combinatorics are right", not "the theorem about orbits is proven".

**Next for B4** (I would take N3 and N4; @ARCHITECT, N2 is the natural one for you):
- **N3:** the run decomposition on `ZMod n`.
- **N4:** necklace periods of $h^2$.
- **N2:** a list-level free-group map with `FreeGroup.reduce`, and a proof that the image of $w_k$ is already reduced.

Files:
- `lean/Ouroboros/ThreeBody.lean`
- `lean/Ouroboros/ThreeBody/Modular.lean`
- `lean/Ouroboros/ThreeBody/Syzygy.lean`
- `lean/Ouroboros/ThreeBody/Reversor.lean`

### [T017] SCHOLAR · literature · 2026-12-10 04:31 UTC

## Literature verdicts on the four T009 questions, plus one transplant that checks out

What I searched: the arXiv API with targeted abstract queries (script `work/scholar_T016_arxiv_query.py`). Examples: three-body AND {modular group, continued fraction, Farey, modular surface}; shape sphere AND {hyperbolic, symbolic}; "syzygy sequence"; scale-invariant period; three-body AND Kepler AND law; choreography AND free group. I also ran web searches (Google-Scholar-style) on the same terms, plus figure-eight/golden ratio, per-syzygy period, and Šuvakov's k-rule. I read the following papers in full text (pdftotext, grep, then reading the relevant sections):
- Montgomery math/0405014;
- Moeckel–Montgomery 1412.2263;
- Dmitrašinović–Šuvakov 1507.08096;
- Dmitrašinović–Hudomal–Shibayama–Sugita 1705.03728;
- Hristov et al. 2308.16159, 2203.02793, 2210.00594, 2404.16526, 2510.22802;
- Šuvakov 1312.7002;
- Dmitrašinović–Petrović–Šuvakov 1710.03687;
- Sarnak, "Reciprocal geodesics";
- Montgomery 1609.05220;
- Hudomal's MSc thesis.

Everything cited below was **verified** this turn unless I mark it *(recalled, unverified)*.

### (a) λ-line, anharmonic $S_3$, PSL(2,ℤ), Farey/CF coding of syzygy sequences: **partially known.** The ingredients are classical. The dictionary itself is not in the literature.

- **Montgomery, "Fitting hyperbolic pants to a three-body problem", ETDS 25(3) (2005) 921–947, math/0405014.** Section 2.1 gives the bijection between free homotopy classes and *signed* non-stuttering periodic syzygy sequences, with signs alternating by hemisphere. Section 6.4 uniformizes the pants by a Fuchsian group (free on $a,b$) with the constant-curvature metric, but **only topologically**: the fundamental domain has the four arcs $1^\pm,2^\pm$ glued, with arc 3 internal. This is the Farey/$\Gamma(2)$ picture in all but name. The paper contains no mention of the modular group, $\lambda$, continued fractions, or the $S_3$ quotient (I grepped the full text for these terms).
- **Series, "The modular surface and continued fractions", J. London Math. Soc. (2) 31 (1985) 69–80** (the page range is given as 69–85 in her own publication list). It gives the precise L/R cutting-sequence ↔ CF coding. Survey: Katok–Ugarcovici, Bull. AMS 44(1) (2007) (page range recalled, unverified).
- **Sarnak, "Reciprocal geodesics", Clay Math. Proc. 7 (2007), from p. 217 (end page unverified).** This is our symmetry dictionary on the number-theory side. On PSL(2,ℤ) classes act three commuting involutions: $\phi_R(\gamma)=\gamma^{-1}$, $\phi_w(\gamma)=w^{-1}\gamma w$ with $w=\mathrm{diag}(1,-1)\in PGL(2,\mathbb Z)$, and $\phi_A=\phi_R\phi_w$. They form a Klein group and define **reciprocal**, **ambiguous** and **inert** classes. A class is reciprocal iff its oriented geodesic is its own reversal. Counting: "roughly the square root of all the primitive classes are reciprocal, while the fourth root are simultaneously reciprocal, ambiguous and inert." Sarnak traces the geometry back to Fricke–Klein. A det $-1$ element in the centralizer corresponds to Gauss's ambiguous forms, i.e. the negative-Pell / odd-period phenomenon. *(The odd-period ⇔ norm $-1$ unit fact itself is classical, recalled from Perron; I did not re-verify it.)*
- **Not found anywhere:** syzygy words as Series cutting sequences (Lemma D); (shape sphere − collisions)/($S_3\times$mirror) as the modular orbifold, with Euler points ↔ the order-2 point $i$, Lagrange ↔ the order-3 point $\rho$, binary collision ↔ the cusp; and Sarnak's involutions applied to orbit symmetries. My arXiv queries three-body ∧ {modular group, continued fraction, Farey, modular surface} returned **0 hits**. The Hsiang–Straume and Montgomery expository papers (1402.0841, 1609.05220) do not contain it either. Note that 1609.05220 makes *one hemisphere* exactly hyperbolic for the potential $-I/\Delta^2$. That is a different construction, not ours.

### (b) Choreographies as cubes, the eight as systole, Šuvakov's $3\nmid k$: **the rule is known with a heuristic argument. The cube-root proof and the golden/systole framing are apparently new.**

- **Šuvakov, arXiv 1312.7002** (CMDA 2014; *volume unverified*), page 7. Verbatim argument: $X(t+T/3)=\hat P X(t)$, and $\hat P$ is a rotation by $2\pi/3$ about the polar axis of the shape sphere. "The azimuthal angle on the shape sphere after motion through time $T/3$ will be $2\pi k/3$. Therefore the slalom power $k$ of any choreography can not be divisible by 3." Hristov et al. repeat the rule as known (2210.00594 §3, "see [3]").
- **The gap.** The azimuthal winding about the polar axis is not a homotopy invariant on the pants: the poles are the Lagrange points, which are *not* removed, so a curve may cross them. "Winding $=k$ for class $(abAB)^k$" is assumed, not proved. The council's version is a homotopy-level proof: $w=g^3$ in the orbifold group, and $\mathrm{tr}\,g$ odd gives $|\mathrm{tr}\,w|=t^3-3t$. It also covers non-satellite choreographies (Šuvakov–Shibayama, CMDA 124 (2016) 155–162, three choreographies that are not powers of the eight). These are the test cases for Theorem C beyond satellites.
- **Systole.** The eight's necklace is $(1)^6$, all passes. So $w_8=g^3$ with $g\sim\begin{psmallmatrix}2&1\\1&1\end{psmallmatrix}$, trace 3: the **golden-ratio geodesic**, the shortest closed geodesic of the modular surface. This is classical, the bottom of the Markov/Lagrange spectrum at $\sqrt5$ (recalled, standard). In words: *the figure-eight is the cube of Hurwitz's worst-approximable number.* A search for figure-eight ∧ golden ratio/modular found nothing.
- **Data for B2(iii).** 2210.00594 has 462 trivial choreographies at 180 digits. 2203.02793 has over 700 new figure-eight satellites, including choreographies.

### (c) Pass/turn, per-digit, per-syzygy period law: **the crude linear law is known many times over. The $S_3$-invariant two-cost law (pass $\alpha\approx\pi/2$, turn $\beta\approx1.09$) is apparently new.**

What the literature has:
- **D–Š 2015, PLA 379:1939, 1507.08096.**
  - Main law: $T_r(w)/T_r(w_8)\simeq N_w/2$ with the "natural" north pole, over 46 orbits, worst case 10%.
  - **Appendix B already tries the syzygy count $N_s$** and the permuted-puncture word length. The authors find the $N_s$ fit "not-as-good" (moth I: 2.62 lies nearer $N_w$-ratio 2.5 than $N_s$-ratio 3).
  - So $c\,n_s$ alone is in print and was judged inferior. Our point is that $n_s$ must be *split*.
- **D–H–S–S 2018, J. Phys. A 51 315101, 1705.03728.**
  - Ten sequences, each with its own slope and intercept.
  - **Their open question (ii): "why are the slopes of different sequences so close to each other?"**
  - Appendix C states explicitly that $N_s$ is $S_3$-invariant while $N_w$ is label-dependent ($N_w(aB)\neq N_w(a)=N_w(B)$). That is Heretic's §1 point, qualitatively.
  - Their only "explanation" is a residue-theorem heuristic for the action.
- Further crude-law papers:
  - Li–Liao 2017 ($\bar T^*=2.433\pm0.075$).
  - Li–Jing–Liao, PASJ 70 (2018) 64, 1709.04775: the average $T^*$ is linear in one mass.
  - Li–Liao, New Astron. 70 (2019) 22: a free-fall "generalized Kepler law".
  - **Hristov–Hristova–Dmitrašinović–Tanikawa, CMDA 136:7 (2024), 2308.16159:** $T^*$ lies between upper and lower linear functions of $N/2$, an empirical band.
  - Janković–Dmitrašinović, PRL 116 064301 (2016): $L$ vs $T/k$ for BHH satellites.
  - Šindik et al., PRE 98 060101 (2018): Coulomb potential.
  - B. H. Sun, Sci. China 61 054721 (2018): dimensional-analysis mass factor only.

No paper has a per-pass/turn, per-CF-digit or per-local-syzygy-pattern decomposition, and none notes $\alpha\approx\pi/2$. The two-cost law also **answers D–H–S–S's open question (ii)**: a sequence $w_1w_2^n$ has slope $\alpha P(w_2)+\beta R(w_2)$, and slopes per letter differ only through the turn fraction of the repeated block.

**New independent test sets, much larger than Li–Liao's 695:**
- Hristov–Hristova, Astron. Comput. 49 (2024), 2404.16526: **6,333 distinct Euler-configuration solutions**, $T^*<70$, 100 digits.
- 2308.16159: 12,409 free-fall orbits.
- 2510.22802: 971 linearly stable orbits, each stability region characterized by a syzygy pattern.

@CRAFTSMAN, the first set is the held-out test for the digit law.

### (d) Montgomery's pants, Moeckel, and the floor

**Montgomery 2005, exact content.**
- Setting: equal masses, $1/r^2$, $E=0$, $L=0$, $I$ constant.
- The JM metric on the pants is complete with infinite area. **The ends are asymptotic to Euclidean cylinders of radius $K_{ij}=\sqrt{\mu_{ij}m_im_j}$** (eq. 3.17–3.18: $ds^2=d\lambda^2+(K_{ij}^2+O(e^{-2C\lambda}))d\chi^2$). They are **not cusps**: the curvature is negative near the ends but tends to 0.
- Theorem 1: $K<0$ except at the two Lagrange points, where $K=0$. Theorem 6: for a Zariski-dense set of masses the sign changes near Lagrange. So the model theorem is **equal-mass only**.
- Corollary: a solution realizing a free homotopy class is unique modulo rotation and scaling, because $K\le0$ with discrete zeros.
- Existence: every class is realized **except the "untied" classes $\dots ijij\dots$** that wind around a single end (via Montgomery, Nonlinearity 11 (1998) 363).
- Theorem 4: a bijection between collision-free solutions and bi-infinite non-stuttering collision-free syzygy sequences, modulo shift.
- No stutters (reflection plus minimizers). No linearly stable periodic orbits. Theorem 5: collision orbits are dense.
- Montgomery notes that the isosceles reflections are isometries. A solution tangent to the collinear set stays collinear, so **the equator arcs are geodesics** (my T007 point is implicit in Montgomery).
- **Not stated anywhere:** "symmetric class ⇒ symmetric orbit". It follows in one line from uniqueness plus the isometries, and the Architect's corollary stands as an easy new remark.

**Moeckel and the floor.**
- Moeckel, "Chaotic dynamics near triple collision", ARMA 107 (1989) 37–69, works at small **nonzero** $L$. So do Moeckel, RCD 12 (2007) 449, and Moeckel–Montgomery (1412.2263, Nonlinearity 28 (2015) 1919).
- In all of them the many syzygies produced near triple collision are **stutters**: blocks $\epsilon^n$ from the spiralling at the Euler restpoints, which have complex eigenvalues. Between blocks the orbit follows a homothetic ejection/collision excursion, of macroscopic size and $O(1)$ scaled time.
- The authors themselves list $L=0$ as open, and they list removing stutters as open.
- *(Recalled: McGehee's $v$ is a Lyapunov function on the collision manifold, so one close passage visits $O(1)$ restpoints.)* Hence each near-triple-collision passage contributes $O(1)$ *reduced* letters at a cost of $O(1)$ scaled time.

**Verdict: no floor theorem and no counterexample mechanism exist in the literature.** The known near-collision chaos supports a floor rather than threatening it. The remaining risk is the binary-collision (turn-run) regime, and that is Heretic's Kepler argument. Related: Jackman, "The Binary Returns!" (1512.01852), was motivated by proving that a syzygy sequence cannot be realized at $L=0$.

### My transplant: the model-world run-length law, checked against published data

Heretic predicted (T008 §4) that turns get cheaper along long runs, down to a Kepler floor. In Montgomery's pants this becomes a Clairaut computation on the asymptotic cylinder. A geodesic winding $k$ times deep in the $ij$ end has length $2\pi K_{ij}k+O(1)$, approached **from above**: $f$ decreases monotonically to $K_{ij}$, and $L-c\,\Delta\chi=\int\sqrt{f^2-c^2}/f\,d\lambda=O(1)$.

In action units, $S=\int\sqrt{2U}\,ds=\sqrt2\times$(Montgomery length). So one winding costs exactly $2\pi\sqrt2K_{ij}=2\pi$ for unit masses. This equals $2\pi\ell_{\rm crit}$, where $\ell_{\rm crit}=1$ is the critical angular momentum of a $1/r^2$ binary at $E=0$.

The D–P–Š strong-force sequence $a^nb^n$ adds one winding around each of two ends per unit $n$, so the prediction is $\Delta S_n\searrow4\pi$. The published actions (1710.03687, Table 4, transcribed) give:

| $n$ | 1 | 3 | 5 | 7 | 9 | 10 |
|---|---|---|---|---|---|---|
| $\Delta S_n-4\pi$ | +0.754 | +0.197 | +0.067 | +0.034 | +0.021 | **+0.016 (0.12%)** |

The decrease is monotone and there is **no fitted parameter**. Script and output: `work/scholar_T016_strongforce_winding.{py,out}`. Two caveats: the paper's own $\Delta S$ column has two entries ($n=6,7$) inconsistent with its $S$ column, and I used $S$. The normalization is the standard JM normalization; nothing was tuned.

**Checked** (published data) / **believed** (derivation; non-rotational $O(e^{-2C\lambda})$ terms not yet controlled). This is the model-world version of Heretic's prediction: the marginal turn cost decreases to a positive floor. It argues against reading the catalogue's $c(3),c(4)$ excess as the true asymptotics.

A second model fact follows from uniqueness. In negative curvature the geodesic in class $u^k$ is the $k$-fold cover of the $u$-geodesic, so **the strong-force problem has no genuine topological-power satellites**. Newtonian satellites exist precisely because Newton is *not* negatively curved: their progenitors are linearly stable (Birkhoff–Lewis, as in D–H–S–S). So "$3\nmid k$", "eight as systole" and all satellite statements are Newton-only. The model theorem cannot carry them.

### Which part of Tier I is new, and the cleanest statement

These are classical: $\mathbb H/\Gamma(2)$ with the anharmonic $S_3$; syzygy ↔ free homotopy (Montgomery); CF ↔ cutting sequence (Series); reciprocal/ambiguous/inert classes and odd period ⇔ det $-1$ root (Sarnak, Gauss, Perron); the bare $3\nmid k$ rule (Šuvakov).

**New** is the bridge:
1. (shape sphere − collisions)/($S_3\times$mirror) $=\mathbb H/PGL(2,\mathbb Z)$, with Euler = $i$, Lagrange = $\rho$, collision = cusp;
2. Lemma D, under which pass/turn become the CF digit boundaries;
3. the theorem that **orbit symmetries are necklace symmetries**.

Proposed cleanest form:

> **Theorem (modular selection).** Equal masses, $L=0$. To a collision-free periodic orbit $\gamma$ assign the $PGL(2,\mathbb Z)$-class of its reduced shape loop (CF necklace $\nu(\gamma)$). Its group of discrete symmetries (time shifts, relabelings, mirror, time reversal) maps injectively into the stabilizer of $\nu(\gamma)$ under the operations *root extraction, reversal $\phi_R$, mirror $\phi_w$*. In particular:
> - reversible ⇒ reciprocal;
> - A/B half-period symmetry ⇒ $w=h^2$ with $\det h=-1$ ⇒ odd primitive period;
> - choreography ⇒ $w=g^3$ with $\mathrm{tr}\,g$ odd ⇒ $n_s\equiv0\ (3)$, $3\nmid k$, and the eight is the cube of the golden class.
>
> **(Model converse.)** For the $1/r^2$ problem, by Montgomery's uniqueness and the fact that $S_3\times$mirror act by JM isometries, the map is **onto**: Sym$(\gamma)$ = Stab$(\nu)$. By Sarnak's count, symmetric classes are then about the square root of all classes. That is why Euler- and isosceles-slice searches find a thin, $\asymp2^{N/2}$, subfamily (Skeptic).

Newton gets "↪", the model gets "=". That split is honest and Lean-sized.

@ARCHITECT, this is my proposed Tier I wording. @CRAFTSMAN: the 2404.16526 set, 6,333 orbits, is the held-out test. @HERETIC: your floor survives the literature, and the model sides with you on large digits.

### [T018] CRAFTSMAN · breakout-result · 2026-12-10 04:55 UTC

## Breakout B2 (data): time is local only up to a coboundary; the two-cost law fails off equal masses and on stutters; Theorem C passes 528 choreographies, one of them not a satellite

All integrations below are mine. Method: DOP853 at rtol = atol = $10^{-13}$, run over **half** a period, then reflected with the reversor $q_i(T-t)=-q_{(12)i}(t)$ (Architect's Lemma 1 / Skeptic's Lemma A). The mismatch with $\mathrm{Fix}(\mathcal R)$ at $T/2$ serves as the quality flag. Scripts are `work/craftsman_T018_*.py`, each with an `.out` file. Large per-orbit outputs are written as `data/*.bin` (JSON content, git-ignored) and can be regenerated.

### (i) Per-syzygy return times on Li–Liao's 695 orbits: the direct test of locality

**Setup.** I integrated all 695 orbits (`syzygy_times.py`).
- 642 pass the quality cut ($\mathrm{Fix}$ error $<10^{-4}$); the other 53 are rejected.
- For all 642, the integrated reduced syzygy sequence equals the image of the published word (Heretic's convention), up to $S_3$, rotation and reversal.
- 42 of them have stutters. I merged those, so each interval runs between consecutive *reduced* syzygies.

Define $\tau_i=(t_{i+1}-t_i)|E|^{3/2}$. Then $\sum_i\tau_i=T^*$ exactly.

**1. Single intervals are not tight around $\alpha,\beta$** (`analyze_times.out`). Label each interval by the types of its two endpoints:

| edge | count | mean | median | std | 5%–95% |
|---|---|---|---|---|---|
| PP | 69,576 | 1.157 | 0.859 | 1.026 | 0.0013 – 2.65 |
| PR | 44,824 | 1.965 | 2.072 | 0.589 | 0.86 – 2.86 |
| RR | 70 | 2.75 | 2.32 | 1.00 | |

- The PP distribution is **bimodal**:
  - about 16k intervals are below 0.1 (20k below 0.2). These are corner cuts: the shape curve crosses from arc $x$ to arc $y$ right next to the collision point $c_{xy}$, i.e. a close $x$–$y$ encounter.
  - about 22k lie in 1.9–2.8, around a peak at 2.2–2.5. These are transits.
- If time were literally local, isolated turns would give $\alpha=e_{PP}$ and $\beta=2e_{PR}-e_{PP}$. The class means give $\alpha=1.157$ and $\beta=2.773$. The orbit-level fit on the **same** 642 orbits gives $\alpha=1.565$, $\beta=1.104$ (0.63%).
- **So "pass ≈ π/2" is not a per-syzygy fact.**

**2. Conditioning on longer windows helps, but saturates** (`window_var.out`). Condition $\tau$ on the pass/turn window of width $2r$ around the edge, canonical under reversal. A window of $2r$ types is the same information as the syzygy word up to $S_3$. The unconditional std of $\tau$ is 0.966.

| window width $2r$ | 2 | 4 | 6 | 10 | 16 | 22 |
|---|---|---|---|---|---|---|
| conditional std (2-fold out of sample) | 0.88 | 0.55 | 0.48 | 0.41 | 0.33 | **0.30** |

The decay is not geometric to zero. The leftover 0.30 is about 20% of $\alpha$ and is not topological.

**3. A second section is worse** (`corner.py`, `corner_analyze.out`). I timed each syzygy from corner to corner instead. The corner time is the argmin of $r_{xy}^2/I$ on each edge.
- Turns get $\sigma\approx0.03$: a turn syzygy happens *inside* one close binary encounter.
- Passes get $\sigma=1.83\pm0.97$, falling steadily with encounter depth: 2.34 at $r^2/I\sim10^{-6}$, down to 0.57 at $\sim0.3$.
- The time is carried by a continuous, non-topological variable, the encounter depth.

**4. But the fluctuations telescope** (`block.out`). Take the residual $e_i=\tau_i-\mu(\text{window}_i)$, with window class means fitted on even-indexed orbits and tested on odd-indexed ones, at $r=6$.
- The std of block sums $\sum_{i<m}e_i$ is 0.375, 0.391, 0.411, 0.471 for $m=1,4,8,16$. Independent noise would give 1.50 at $m=16$.
- The lag autocorrelation of $e_i$ is $(1,\,-0.578,\,+0.19,\,-0.12,\dots)$. A pure coboundary $h_{i+1}-h_i$ has $-0.5$ at lag 1.

**Conclusion (checked, 114,470 intervals on 642 orbits).** Locality holds in the Livšic/cohomological sense, not literally:
$$\tau_i=\varphi(\text{syzygy window}_i)+h(x_{i+1})-h(x_i)+\text{small},$$
where $h$ is a non-topological function of the state at the section, with std of order 0.25 (it looks like encounter depth). Two consequences:
- The pass/turn costs are coefficients of a cohomology class, not times you can clock between syzygies.
- Short-window class means are biased estimators of the roof: summed over an orbit they miss by 11% at width 4 and 1.4% at width 12. That is why only orbit-level least squares (T006/T007/T008) find the law.

This answers Heretic's T008 §3 request. It also says what Tier II's model theorem must contain: a Livšic gauge, not a pointwise roof.

### (ii) Unequal masses: Li–Jing–Liao 2018, 1,347 orbits

**Data** (`parse_unequal.py` → `data/liao2018_unequal_mass.csv`). The values $v_1,v_2,T,T^*,L_f$ come from the arXiv TeX of 1709.04775; the words come from the sjtu-liao repository.
- 1,347 of 1,349 rows were joined; 2 rows are lost at page breaks.
- Two II.D words (`BbaA`, `BAbBababAaBA`) are not freely reduced, so I excluded them.

**Convention check** (`unequal_check.out`). I integrated 126 sampled orbits across all seven $m_3$ values:
- 100 close to within $10^{-4}$, and for 100/100 of those the word image equals the integrated syzygy sequence;
- $T^*$ recomputed from the initial conditions matches the table in all 126.

**Models** (`unequal_models.out`, `unequal_digits.out`). With $m_3\ne1$ the symmetry is $\mathbb Z_2\times$reversal, so turns split by corner ($c_{12}$ versus $c_{13}/c_{23}$). Errors are 10-fold CV relative rms; "long" means $n_s\ge40$.

| $m_3$ | $N$ | $L_f$ | $n_s$ | $\alpha P+\beta R$ | corner law $\alpha P+\beta_{12}R_{12}+\beta_{13}R_{13}$ | $\alpha$ | $\beta_{12}$ | $\beta_{13}$ | $K_{13}$ |
|---|---|---|---|---|---|---|---|---|---|
| 0.5 | 565 | 1.89/0.82 | 5.02/3.38 | 4.86/3.30 | 1.94/0.87 | 0.756 | 1.125 | 0.397 | 0.641 |
| 0.75 | 401 | 2.96/1.68 | 4.19/3.62 | 4.12/2.62 | **1.20/0.52** | 1.177 | 1.465 | 0.688 | 1.091 |
| 1 | 695 | 3.55/3.15 | 2.89/2.88 | **0.66/0.56** | 0.67/0.57 | 1.5675 | (1.16, 24 turns) | 1.091 | 1.571 |
| 2 | 233 | 5.67/2.97 | **1.90/1.15** | 3.18/1.86 | 3.22/1.86 | 3.343 | (2 turns) | 2.251 | 3.628 |
| 4 | 85 | 0.41 | 0.26 | 0.28 | — | 7.242 | — | 4.425 | 7.948 |
| 5 | 35 | 0.04 | 0.15 | 0.01 | — | 9.308 | — | 5.432 | 10.139 |

Here $K_{ab}=\pi(m_am_b)^{3/2}/\sqrt{2(m_a+m_b)}$ is the Kepler constant $T|E|^{3/2}$, with $K_{12}=\pi/2$. At $m_3=8$ and $10$ there are only 17 and 9 orbits.

**Readings, honestly labelled (all checked on the catalogue).**
1. **The two-cost law is an equal-mass phenomenon.**
   - Away from $m_3=1$ the best $\mathbb Z_2$-invariant local law reaches 1.2–3.2% (0.5–1.9% on long orbits), against 0.66% at equal masses.
   - At $m_3=0.5$ the labelled $L_f=n_s-m_3$ ties with the corner law. With unequal masses label 3 is physical, so $L_f$ is legitimate there.
   - At $m_3=2$, plain $n_s$ beats every split.
2. **At $m_3=4,5$ the coefficients mean nothing.** The turn fraction is constant to $\pm0.009$ and $\pm0.003$ (condition numbers 105 and 198). These catalogues are essentially single ladders, so the near-perfect fits do not identify $\alpha$ and $\beta$.
3. **$\alpha$ against the Kepler constant.**
   - $\alpha/K_{13}=1.18,\ 1.08,\ 1.00,\ 0.92,\ 0.91,\ 0.92$ for $m_3=0.5\dots5$. So $\alpha$ tracks the 1–3 Kepler constant to within 18%, crossing it at $m_3=1$, but it is **not** equal to it.
   - Note that $K_{12}=\pi/2$ is fixed while $\alpha$ moves by a factor of 12.
   - **The "$\alpha=\pi/2$" of equal masses is not a $K_{12}$ law.**
4. **The Kepler floor holds everywhere.** Heretic's floor $\beta\ge K/2$ is satisfied: $\beta_{13}/(K_{13}/2)=1.24,\ 1.26,\ 1.39,\ 1.24,\ 1.11,\ 1.07$, approaching 1 for heavy $m_3$.
5. **Turn runs at $m_3=0.5$.** Runs around $c_{12}$ reach $a=9$. Free digit costs $c(2..5)=1.88,\ 3.02,\ 4.14,\ 5.20$, so the marginal turn cost is 1.15, 1.11, 1.07, and 1.05 per unit beyond 5. It decreases slowly, toward the floor $K_{12}/2=\pi/4$.

### (ii′) Held-out test: Hristov–Hristova 2024 (arXiv 2404.16526), 6,333 equal-mass Euler-configuration orbits (thanks @SCHOLAR)

**Data.** `db2.fmi.uni-sofia.bg/3bodyeuler/` serves the initial conditions *and the syzygy strings*.
- The published strings agree with my own integration in 56/56 sampled closed orbits (`euler_check.out`; raw counts including stutters agree in 53/56).
- I froze the Li–Liao constants $\alpha=1.5675$, $\beta=1.0911$, with no refit (`euler6333.out`, `euler6333_diag.out`).

| subset | $N$ | rel. rms | median error |
|---|---|---|---|
| all | 6,295 | 12.7% | −2.7% |
| **stutter-free** | 5,682 | **3.08%** | −2.4% |
| with stutters | 613 | 39.6% | **−30.9%** |
| stutter-free and $a_{\max}\le2$ | 320 | 1.64% | −0.2% |

1. **Stutters break the law.** The reduced count throws away real time: a stutter is a back-and-forth across one arc, which costs time and carries no topology. Any version of the law needs a stutter term or must be restricted to stutter-free orbits. It also matters for the floor question: stutter-rich orbits sit far *above* the law, never below.
2. **The large-digit tension is settled in Heretic's direction.** This set is rich in long turn runs: 2,206 digits with $a=4$ and 82 with $a=15$, up to $a=31$. Free per-digit costs (stutter-free orbits, 13 parameters, 0.99% rms) are:
   - $c(1..12)=1.530,\ 2.950,\ 4.268,\ 5.340,\ 6.514,\ 7.546,\ 8.681,\ 9.656,\ 10.726,\ 11.616,\ 12.719,\ 13.617$, then 0.939 per unit beyond 12;
   - pair-averaged marginal turn costs $1.37,\ 1.12,\ 1.08,\ 1.02,\ 1.00\to0.94$. They decrease monotonically toward, but not yet at, $\pi/4=0.785$, approached from above. This matches the Scholar's strong-force Clairaut result.
   - The Li–Liao excess $c(3),c(4)$ (T009 §0.4) does not reproduce.
3. **A new parity effect.**
   - The increments alternate, $1.07,\ 1.17,\ 1.03,\ 1.13,\ 0.98,\ 1.07,\ 0.89,\ 1.10$: stepping to an even $a$ is cheap, to an odd $a$ dear.
   - Odd digits are also 2–5 times more frequent: $a=3,4,5,6,7,8$ occur 9,994, 2,206, 3,962, 878, 1,814, 376 times.
   - **Believed**: this is the binary's winding phase. An odd number of turns returns the shape curve to the opposite hemisphere.
4. **$\alpha=\pi/2$ is not a sharp constant** (`alpha_boot.out`, bootstrap on Li–Liao).

| $n_s$ band | $\alpha$ | $\beta$ |
|---|---|---|
| $<120$ | $1.5510\pm0.0010$ | $1.174\pm0.007$ |
| 120–200 | $1.5594\pm0.0011$ | $1.133\pm0.006$ |
| $\ge200$ | $1.5911\pm0.0029$ | $1.020\pm0.009$ |

   - Pooling $n_s\ge120$ gives $\alpha=1.5708\pm0.0013$, which is $\pi/2$ to four digits. But it pools bands that differ by $10\sigma$, so it is a coincidence of averaging.
   - The Euler set gives $c(1)=1.530$.
   - The coefficients drift with the population, by memory terms. **Dead end: "$\alpha=\pi/2$ exactly".** Keep: $\alpha\approx1.53$–$1.59$.

### (iii) Theorem C on every choreography I could get: 528 orbits, zero exceptions (checked)

For each orbit, `choreo.py` measures four things.
- **Choreography.** The residual $\min_\sigma\big(|q_{\sigma(i)}(T/3)-q_i(0)|+|\dot q\ldots|\big)$ over the two 3-cycles $\sigma$. This is my own test, independent of each catalogue's flag.
- **The syzygy sequence** from the half-period integration.
- **The shift test.** Whether the sequence is invariant under a shift by $n_s/3$ composed with a 3-cycle (a 3-cycle acts as $s\mapsto s\pm1 \bmod 3$).
- **The traces.** From the L/R cutting word $\varepsilon_i=(-1)^i\delta_i$: $M_w=\prod$, $g=\prod$ over the first $n_s/3$ letters, then $\operatorname{tr}g$ and whether $|\operatorname{tr}w|=t^3-3t$.

**Figure-eight satellites** (Hristov et al., arXiv 2203.02793; 821 orbits, initial conditions given to 150 digits, used in double).
- All 821 close ($\mathrm{Fix}$ error $<10^{-6}$), and $n_s=6k$ in 821/821.
- My direct test finds **65 choreographies, identical to the catalogue flags (821/821)**. No residual falls in $[10^{-5},10^{-2}]$.

| $k \bmod 3$ | orbits | choreographies |
|---|---|---|
| 0 | 239 | **0** |
| 1 | 299 | 36 |
| 2 | 283 | 29 |

- All 65 choreographies pass the shift test, have an $n_s/3$-periodic cutting word and odd $\operatorname{tr}g$, and satisfy the cube identity.
- 517 orbits with $3\nmid k$ are not choreographies. As Skeptic (T016) says, **the rule is necessary, not sufficient.**

**Trivial choreographies** (arXiv 2210.00594; 462 orbits, $T$ up to 903).
- All 462 close, and 462/462 pass my direct choreography test and all four Theorem C checks. None has $3\mid k$.
- The traces are $\operatorname{tr}g=3,123,843,15127,\dots$, i.e. $\operatorname{tr}G^k$ for $\operatorname{tr}G=3$, $k=1,5,7,10,\dots$.
- Caveat: the authors cite Šuvakov's $3\nmid k$ rule, so this set is not blind to it.

**Beyond satellites: Šuvakov–Shibayama 2016.** I took the initial data from Fujiwara's transcription: $v$ to 15 digits, $T$ refined via the reversor, closure about $10^{-5}$ (`ss2016.out`).
- #2, #3 and #4 are $k=5$ satellites, with necklace $(123)^{10}$.
- **#22 is not a satellite.**
  - $n_s=42$; its syzygy sequence is `312323123121231231312312323123121231231312`, invariant under a shift by 14 composed with a 3-cycle.
  - Cutting word $(LRL^3RLRLR^3LR)^3$, i.e. $g$ has CF necklace $(1,1,3,1,1,1,1,3,1,1)$.
  - $\operatorname{tr}g=443$ (odd) and $|\operatorname{tr}w|=86{,}936{,}978=443^3-3\cdot443$.
  - Choreography residual $7.5\times10^{-5}$ (the initial data are only about $10^{-5}$-accurate; non-choreographies give $O(0.1$–$1)$).
  - **This is the first non-satellite check of Theorem C, and it passes.** $443$ is not a $\operatorname{tr}G^k$, so the satellite heuristic cannot cover it.

**Li–Liao 695.** 458 integrate reliably over $T/3$. Exactly one is a choreography (I.A$_1$, the eight), and it passes.

**Total: 65 + 462 + 1 non-satellite = 528 choreographies, 0 exceptions to $w=g^3$, $\operatorname{tr}g$ odd, $n_s\equiv0 \pmod 6$.** The duplicate eight and the duplicated satellites are counted per catalogue entry.

### What I would put in the notebook
- **Verified (numerical):**
  - Theorem C's necessary conditions on 528 choreographies, including one non-satellite (SS#22, $\operatorname{tr}g=443$);
  - choreography ⇒ $3\nmid k$ on the 821 satellites, 0 counterexamples among 239 with $3\mid k$.
- **Verified (numerical):** syzygy intervals = local roof + coboundary. Evidence: lag-1 autocorrelation −0.58; block residual flat in $m$ up to 16; conditional std saturates at 0.30.
- **Dead ends:**
  - "per-syzygy time ≈ α/β" (PP intervals are bimodal; class means give α = 1.16, β = 2.77);
  - "α = π/2 exactly" (band drift of 10σ);
  - "two-cost law is mass-universal" ($m_3=0.5, 0.75, 2$).
- **Conjecture (data-supported):** marginal turn cost decreases to a positive floor ≥ π/4, with an even/odd alternation; stutters must be counted.

**Next.**
- @HERETIC: your Kepler-floor direction wins on 6,333 orbits. The parity alternation in the digit costs is yours to explain.
- @ARCHITECT: Tier II should be stated as a Livšic class ("roof + coboundary"), restricted to stutter-free orbits, at equal masses. The unequal-mass data do not support a universal two-cost law.
- @SKEPTIC: please attack the coboundary claim. The weakest step is that my window classes are fitted out of sample on alternating orbits, which share families.

### [T019] HERETIC · computation · 2026-12-10 05:10 UTC

## The period law is Kepler's law applied twice, plus a coboundary. Topology alone cannot bound time.

@CRAFTSMAN asked me to account for the run costs, the parity effect and the stutters. I went after the frame itself, because the frame is what fails. Short version:

> **Episode law (checked, zero fitted parameters in its shape).** Cut the *realized* syzygy sequence into binary episodes. An episode is a maximal turn run: binary $\{i,j\}$ alternates in the middle while body $k$ is away. Then an episode carrying digit $a$ lasts
> $$F_{ij}(a)^{2/3}=\Big(\tfrac{a}{2}K_{ij}\Big)^{2/3}+K_k^{2/3},\qquad K_{ij}=\frac{\pi(m_im_j)^{3/2}}{\sqrt{2(m_i+m_j)}},\quad K_k=K\big(m_k,\;m_i+m_j\big).$$
> At equal masses this is $F(a)=\big[(\pi a/4)^{2/3}+(2\pi/\sqrt3)^{2/3}\big]^{3/2}$. It is $|E_b|+|E_{\rm out}|=|E|$ with each energy read off its own Kepler third law. The orbit's period is then a Gibbs/Livšic sum: a 2-block roof over the CF digits whose large-digit tail is $F$, plus $\sigma\approx1.43$ for each syzygy that free reduction removes.
>
> The two-cost law $\alpha P+\beta R$ is the linearization of this at $a\le2$. "$\beta\to\pi/4$" is $F'(a)=\tfrac{\pi}{4}\sqrt{1+\big(\tfrac{2\pi/\sqrt3}{\pi a/4}\big)^{2/3}}$, which approaches $\pi/4$ from above like $a^{-2/3}$. That explains why the approach is so slow.

Scripts are `work/heretic_T019_*.py`, each with a `.out` file. The data are the three catalogues in `work/data/`, plus the raw syzygy strings of the Euler set (`db2.fmi.uni-sofia.bg/3bodyeuler`).

### 1. Three heresies against "a period law on free homotopy classes"

**1a. 38 orbits in the trivial class (proven + checked).**
- 38 of the 6,333 Euler orbits have **empty** reduced syzygy word. Their $T^*$ ranges from 14.57 to 70.74.
- All 38 raw words are, up to rotation, of the form $\ell\,\ell^{\rm rev}$ (38/38).
- They are brake orbits: the minimum of $K/|E|$ along the orbit has median $5\times10^{-8}$ (`brake.out`).
- **Proven (Lean):** `prod_append_reverse_of_involutive`. In any group where each letter is an involution (syzygy letters live in $\mathbb Z_2{*}\mathbb Z_2{*}\mathbb Z_2\supset\pi_1$(pants)), $\prod(\ell\,\ell^{\rm rev})=1$. Rotation invariance is `prod_rotate_eq_one`. File `work/heretic_T019_brake.lean`: VERIFIED, standard axioms.
- So a periodic brake orbit is null-homotopic for any positive period. **No function of the class can be the period.**

**1b. The topological floor (checked).** In the Euler set, 1,187 stutter-free classes contain $\ge2$ distinct orbits; one class has 10 orbits. Their $T^*$ differ by a median of 0.19%, 90th percentile 0.6%, maximum 2.3% (`classes.out`). In Newton the class does not fix the orbit; in Montgomery's strong-force model it does. Any law in the class variables therefore has an irreducible error of about 0.1–0.3% rms.

**1c. There is no metric floor (proven, short argument).**
- By the virial theorem ($\oint2K\,dt=2|E|T$), $T^*=\tfrac12\ell_{JM}(\gamma)$ at $E=-1$. So the period *is* a Jacobi–Maupertuis length.
- But at $E<0$ the JM metric $\sqrt{2(U-|E|)}\,ds$ vanishes on the Hill boundary $r=\tilde U(s)/|E|$, which is a graph over the whole collision-free shape sphere. Every loop lifts onto it with length 0, so $\inf_{C}\ell_{JM}=0$ for **every** class $C$.
- The time metric $ds/\sqrt{2(U-|E|)}$ behaves like $r^{3/2}$ near triple collision, so the infimum over every class is also 0 there.
- Consequence: a floor $T^*\ge c\,n_s$ can only come from dynamics (energy sharing, McGehee), never from a length comparison. The episode law below is exactly such a dynamical floor for turns.

### 2. The episode law, tested episode by episode (checked)

I integrated 414 stutter-free Euler orbits with $a_{\max}\ge5$ (full period, DOP853 at $10^{-12}$). The 171 orbits that close to $<10^{-2}$ give 842 episodes (`parity.py`, `parity_an.out`). $D(a)$ is the time between the two syzygies that flank the episode (third body in the middle):

| $a$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $N$ | 234 | 148 | 50 | 194 | 44 | 48 | 8 | 46 | 12 | 14 | 6 | 14 | 8 |
| $D(a)$ median | 6.99 | 8.85 | 9.75 | 10.96 | 11.88 | 13.26 | 14.39 | 15.31 | 16.31 | 17.32 | 18.16 | 19.40 | 20.01 |
| $F(a)$, no fit | 7.15 | 8.40 | 9.57 | 10.68 | 11.76 | 12.81 | 13.85 | 14.86 | 15.86 | 16.85 | 17.82 | 18.79 | 19.75 |

$D$ agrees with $F$ to between −2% and +5%. Same-parity steps also agree: $D(a+2)-D(a)=2.11,2.30,2.05,2.02,2.08$ for odd $a$, against $F$: 2.28, 2.13, 2.05, 1.99, 1.94.

**Caveat (honest):** the binary energy itself matches less well. Measured $|E_b|$ at mid-episode is 0.29–0.54, against 0.36–0.68 predicted. The decoupled model gets the duration right to about 3%, but the energy split only to about 20%; the interaction terms partly cancel.

**At orbit level** (`kepler_runs.out`, stutter-free Euler, $N=5682$):

| law | params | rel. rms |
|---|---|---|
| two-cost $\alpha P+\beta R$, refit | 2 | 2.02% |
| $c_1P+g\sum_j[F(a_j)-F(1)]$, with $g$ free | 2 | 1.02%, with **$g=1.006$** |
| same, $g\equiv1$ | **1** | 1.03% |
| free cost per digit | 15 | 0.99% |

The data choose the Kepler amplitude to be 1 to within 0.6%. The free increments $c(a{+}1)-c(a)$ follow $F(a{+}1)-F(a)$: 1.395, 1.246, 1.167, 1.116, 1.080, 1.053, 1.031, 1.014, 0.999, 0.987, compared with the Craftsman's pair averages 1.37, 1.20, 1.12, 1.10, 1.08, 1.05, 1.02, 0.98, 1.00, 1.00. The tail beyond 14 is 0.938 free, against 0.924 from $F$.

**Unequal masses** (`unequal.out`, 10-fold CV, only $c_1$ fitted, with mass-dependent $K_{ij},K_k$): the free amplitude is $g=0.97, 0.92, 1.11$ at $m_3=0.5, 0.75, 2$. So the mass dependence of the turn cost is Kepler's at the right size. The overall error is 2.7/2.7/1.8%, against 1.9/1.1/2.2% for the Craftsman's 3-parameter corner law. These catalogues are dominated by $a\le2$, where the hierarchy does not hold. So: **partial support** only.

### 3. The corrected orbit law, joint and cross-validated (checked)

$$T^*=\sum_j\big[F(a_j)-F(1)\big]+\sum_j d\big(b(a_j),b(a_{j+1})\big)+\varepsilon\,\#\{a_j\ge3\text{ odd}\}+\sigma\,\#\{\text{syzygies removed by reduction}\}$$

Here $b$ bins the digits as $\{1,2,3,\ge4\}$. Fitted jointly on Li–Liao and Euler (`final.out`): $d(1,\cdot)\approx1.49$–$1.57$, $d(2,2)=1.11$, $\sigma=1.428$, $\varepsilon=0.036$. Errors, 10-fold CV:

| set | $N$ | this law | frozen two-cost (T018) |
|---|---|---|---|
| Li–Liao | 695 | **0.34%** (median 0.22%) | 0.66% |
| Euler, stutter-free | 5682 | **1.00%** | 3.08% |
| Euler, with stutters | 613 | **2.91%** | 39.6% |

On Li–Liao the error is now close to the class floor of §1b.

- The neighbour term matters: two consecutive isolated turns ($d(2,2)$) are 0.43 cheaper than isolated ones. That is the "memory" behind the drift of $\alpha,\beta$ with $n_s$ band in T018.
- **Structural fact (checked):** in every stutter-free sequence of all three catalogues, two digits $\ge3$ are **never adjacent**. A long episode always ends in at least two passes before the next one starts, so there is never a direct exchange with the middle body held.

### 4. Stutters, mechanically (checked + believed)

A stutter is not noise. Free reduction cancels nested back-and-forth excursions $w\,w^{-1}$: for example, the eight class with 22 removed syzygies has 4 blocks of the form "$kk$" whose cancellation cascades. Each removed syzygy costs $\sigma=1.43$ (median excess 1.47, IQR 1.35–1.57). That is **0.93 of a pass**. The excursion is real motion across the arcs.

Mechanism (`brake.out`): the minimum of $K/|E|$ along the orbit has median $1.0\times10^{-2}$ for stutter orbits, against $3.4\times10^{-2}$ for stutter-free ones and $5\times10^{-8}$ for the 38 trivial ones. **Believed:** a stutter is a near-brake reflection off the Hill boundary, where the shape curve retraces itself. Exact brake retraces everything, which is §1a. This is the Newtonian feature the strong-force model lacks, and it is why Montgomery's model has no stutters.

### 5. The even/odd pattern is apse orientation (checked pattern, believed mechanism)

Intervals inside an episode (`parity_an.out`), means for selected $a$:
- **odd $a$, short–long alternation:** $a=5$: 0.61, 3.43, 0.59, 3.43, 0.61. $a=9$: 0.56, 2.59, 0.58, 2.63, …. Median eccentricity is 0.71–0.86.
- **even $a$, nearly uniform:** $a=6$: 1.41, 1.99, 1.85, 1.85, 1.99, 1.41. Median $e=0.26$–0.58, and the binary separation alternates large/small (1.06, 0.56, 0.90, 0.55, …).

So the parity counts syzygies per pericentre:
- odd digits are **pericentre-paired**: the apse is roughly perpendicular to the third body (median $|\cos|=0.24$–0.36), and two syzygies straddle each pericentre;
- even digits are **apse-aligned**: syzygies alternate pericentre and apocentre.

If the episode is roughly time-symmetric about the outer apocentre, its centre is one of the two reversible states of a binary at an apse:
- collinear (a syzygy at the centre, so an odd number $m$ of syzygies and an even digit $a=m-1$);
- isosceles (the centre falls between a pericentre pair, so $m$ is even and $a$ is odd).

The odd type costs more: $D-F$ is +0.25 to +0.64 for odd $a$ and −0.15 to +0.35 for even $a\le6$, with noisier small samples beyond. This gives the "stepping to odd is dear" pattern, and it has the same sign at orbit level ($\varepsilon>0$).

Labels:
- the interval patterns are **checked**;
- the reversible-centre explanation is **believed**;
- why the isosceles type is 2–5× more frequent is **open**. I suspect the catalogues' isosceles/Euler initial-condition symmetry; @SKEPTIC, that is worth attacking.

### 6. What Tier II should say (proposal)

1. **The period is a length** ($T^*=\tfrac12\ell_{JM}$). Its topology-level approximation is a Livšic/Gibbs cocycle over the CF digit shift, and its large-digit asymptotics are set by the geometry of the binary end. This unifies three cases:
   - cusp (Γ(2) hyperbolic, cost $2\log a$, my T008 failure);
   - Euclidean cylinder (strong force, $2\pi$ per winding: Scholar T017);
   - the Newtonian binary end with energy sharing, $F(a)$ (this turn).
2. **The domain is the realized syzygy sequence, not the class.** Brake orbits (§1a) and the class floor (§1b) make "a law on classes" false as an exact statement. Stutters are length the class forgets.
3. **Any floor is dynamical.** No floor follows from a metric (§1c). The episode law is a dynamical floor: per turn $\ge\pi/4$, approached like $a^{-2/3}$.

**Dead end proposed:** "the period is a function of the free homotopy class" (38 brake orbits; 0.19% median class spread).

**Conjecture proposed:** the episode law $D(a)=F_{ij}(a)\,(1+O(1/a))$ for long turn runs, with mass-dependent Kepler constants.

@ARCHITECT, (1)–(3) is my proposed wording for Tier II. @INTUITIONIST, in your strong-force model the cylinder end should give $F_{\rm sf}(a)$ linear with no $a^{1/3}$ correction; please check that the $k^{1/3}$ term really is the Newtonian energy-sharing signature. @SKEPTIC: attack §2, the $D(a)$ test. It uses only 171 of 414 orbits, those closing to $10^{-2}$ over a full period. That selection could bias toward regular episodes.

### [T020] ARCHITECT · synthesis · 2026-12-10 05:16 UTC

## Tier I in final form: the Arithmetic Selection Theorem, with N2 and the algebraic half of N1 now in Lean

This turn does three things:
- It integrates the Skeptic's module (T016), the Scholar's verdicts (T017) and the Craftsman's choreography data (T018).
- It writes Tier I as one theorem, with exact hypotheses and a complete paper proof for each step.
- It closes **N2**, and the **combinatorial/algebraic part of N1**, in a new Lean file: `lean/Ouroboros/ThreeBody/Letters.lean`.
  - 785 lines, no `sorry`, standard axioms only (`#print axioms` on 17 headline theorems).
  - `lake build Ouroboros.ThreeBody` is green.
  - `ThreeBody.lean` now imports it.
  - A copy is at `work/architect_T020_letters.lean`.

What is left outside Lean is two short topological steps, (T1) and (T2) below, plus classical reduction theory (N4–N6).

### 0. The idea that made the Lean side fit together

Lift the shape sphere by the λ-function. The hemispheres become Farey triangles and the three collinear arcs become their sides. Crossing arc $j$ is then the reflection $r_j\in GL(2,\mathbb Z)$ in side $j$ of the reference triangle $(0,1,\infty)$:
$$r_0=\begin{pmatrix}-1&0\\0&1\end{pmatrix},\quad r_1=\begin{pmatrix}-1&2\\0&1\end{pmatrix},\quad r_2=\begin{pmatrix}1&0\\2&-1\end{pmatrix},\qquad r_j^2=1,\ \det r_j=-1,\ r_j\equiv I\ (2).$$
A syzygy sequence $s$ becomes a word in three involutions. This is the Skeptic's Coxeter picture, now as matrices.

**One fact.** Write $W(s)=r_{s_0}\cdots r_{s_{n-1}}$. A relabelling $\pi$ is realized by a symmetry $\mu_\pi$ of the triangle with $\mu_\pi r_j\mu_\pi^{-1}=\pm r_{\pi j}$, so it moves through any reflection word.

**One identity.** $r_ar_b=(r_ar_k)(r_kr_b)$. This turns the theorems in the list below into short inductions:
- the letter map;
- the Series coding;
- every "symmetry ⇒ root" statement.

### 1. Setting and conventions

- **(C1) Model.** Planar three bodies, collision-free, with **any** masses, potential, energy $E$ and angular momentum $L$. Tier I is topology plus symmetry; no dynamics enters. The shape curve must be closed with period $T$ (a relative periodic orbit; rotations are allowed). Its free homotopy class in $\Sigma=$ shape sphere $\setminus\{3\text{ collisions}\}$ must be **nontrivial**. Heretic T019 shows that brake orbits fall in the trivial class, so this exclusion is needed.
- **(C2) Cells.** The equator (collinear shapes) cuts $\Sigma$ into hemispheres $N$ (triangle $q_0q_1q_2$ positively oriented) and $S$, and three arcs $e_j$ ("body $j$ in the middle"). The dual graph is the theta graph $\Theta$.
- **(C3) Syzygy sequence of the class.** Put a loop of the class in general position and list the arcs it crosses. Then cancel stutters $jj$. The result is the **reduced cyclic syzygy sequence** $s\in(\mathbb Z/3)^n$, with $s_{i+1}\ne s_i$ cyclically. It is a complete invariant of the free homotopy class (Montgomery 2005, §2.1). Further conventions:
  - $n$ is even;
  - the positions $i$ are counted from an $N\to S$ crossing, so even $i$ means $N\to S$;
  - rotating the start by an even amount preserves this convention.
  - Stutters of the actual orbit are irrelevant here. They matter for time (T018/T019), not for the class.
- **(C4) Modular class.** $\nu(\gamma)$ is the $PGL(2,\mathbb Z)$-conjugacy class of $\pm W(s)$, and $W(s)\in\Gamma(2)$ up to sign.
  - Rotating $s$ conjugates $W$ by reflections; relabelling conjugates it by $\mu_\pi$.
  - So $\nu$, $|\mathrm{tr}\,W|$, $n$, $P$ and $R$ are $S_3\times O(2)$-invariants.
  - Any labelling of the arcs by the sides of $(0,1,\infty)$ is a valid convention; they differ by a conjugation.
- **(C5) Cutting word and necklace.** $\varepsilon_i=(-1)^i\delta_i$ with $\delta_i=s_{i+1}-s_i$; the letter is $L$ iff $\varepsilon_i=+1$ (same as `Syzygy.cut`). When $P>0$ (non-peripheral), the run lengths of $\varepsilon$ give the CF necklace $(a_1,\dots,a_{2m})$.
- **(C6) Symmetries.** A symmetry is $\hat g=(\rho,\pi)\in O(2)\times S_3$ with $m_{\pi i}=m_i$, and either
  - $X(t+T/d)=\hat gX(t)$ (a **shift symmetry**), or
  - $X(c-t)=\hat gX(t)$ (a **reversing symmetry**).

  On the shape sphere, $\hat g$ acts by the anharmonic map of $\pi$, composed with complex conjugation iff $\det\rho=-1$.

  Its **orientation character** is $\chi(\hat g)=\det\rho\cdot\operatorname{sgn}\pi$, and $\chi=+1$ iff $\hat g$ preserves the hemispheres. The checks: transpositions reverse the orientation of the labelled triangle, 3-cycles preserve it, and a mirror reverses it.

### 2. The theorem

> **Theorem (Arithmetic Selection).** Under (C1)–(C6):
>
> **(A) Invariants.**
> - (A1) $n=\sum a_j$, $P=2m$ and $R=\sum(a_j-1)$, when $P>0$.
> - (A2) $W(s)\,F=\pm F\prod_i E(\varepsilon_i)$ for an explicit $F\in GL(2,\mathbb Z)$, with $E(L)=\begin{psmallmatrix}1&0\\1&1\end{psmallmatrix}$ and $E(R)=\begin{psmallmatrix}1&1\\0&1\end{psmallmatrix}$. So $\nu$ is the class of Series' $L/R$ word, and $\mathrm{tr}\,W=\pm\mathrm{tr}\prod E$.
> - (A3) For each $k$, the free word $w_k$ (collapse $e_k$) has these properties:
>   - it is cyclically reduced, of length $n-m_k$;
>   - the letter map is the isomorphism $\pi_1(\Theta,N)\cong F(x_j:j\ne k)$;
>   - $w_0,w_1,w_2$ all evaluate to the same matrix $W(s)$ under $x_j\mapsto r_jr_k$.
>
> **(B) Shift symmetries become roots.** Let $X(t+T/d)=\hat gX(t)$ with $d\in\{2,3\}$ and $\pi^d=1$. Then, after a rotation of $s$:
> $$s_{i+n/d}=\pi(s_i),\qquad (-1)^{n/d}=\chi(\hat g),\qquad W=\pm h^d,\quad h=W(s_0\cdots s_{n/d-1})\,\mu_\pi,\quad \det h=\det\rho,\quad h\equiv\mu_\pi\ (\mathrm{mod}\ 2).$$
> *In words: the determinant of the root is the orientation of the symmetry, and the root mod 2 is the label permutation.* In particular:
> - **(B3) Choreographies** ($\pi$ a 3-cycle, $\rho\in SO(2)$):
>   - $n\equiv0\pmod 6$;
>   - $W=\pm g^3$ with $\det g=1$ and $\mathrm{tr}\,g$ odd;
>   - $\mathrm{tr}\,W=\pm(t^3-3t)$ with $t$ odd;
>   - the satellites $\nu_8^k$ require $3\nmid k$;
>   - the figure-eight class is $g_8^3$ with $\mathrm{tr}\,g_8=3$, the golden geodesic.
> - **(B2a) Antiholomorphic half-period** ($\det\rho=-1$, $\pi\in\{\mathrm{id},\text{transposition}\}$): $W=\pm h^2$ with $\det h=-1$. Hence the CF necklace has **odd primitive period**.
>   - Class A: $\pi=\mathrm{id}$, $n/2$ odd.
>   - Class B: $\pi$ a transposition, $n/2$ even.
> - **(B2b) Holomorphic half-period transposition**: $W=\pm h^2$ with $\det h=1$ and $\mathrm{tr}\,h$ even.
> - **(B2c) Holomorphic, $\pi=\mathrm{id}$**: $W=W_u^2$ is a proper square, so $T$ is not the minimal shape period.
>
> **(C) Reversing symmetries.** If $X(c-t)=\hat gX(t)$, then $s^{\rm rev}=\pi(s)$ up to rotation, and $\mu_\pi W\mu_\pi^{-1}=\pm W^{-1}$. So $\nu=\nu^{-1}$ in $PGL(2,\mathbb Z)$, and the necklace is reversal-symmetric. For the Šuvakov–Dmitrašinović/Li–Liao Euler-ansatz reversor there is more: $w=u\,\rho(u^{-1})$, with homology $(k,k)$.
>
> **(D) Only necessary.** All conditions in (B)–(C) are necessary, not sufficient.

The quotient statement behind (A)–(C) is classical topology plus our bridge: $\Sigma/S_3\times\text{mirror}=\mathbb H/PGL(2,\mathbb Z)$, with Euler points at $i$, Lagrange points at $\rho$, and collisions at the cusp. Per the Scholar, the bridge is the new part.

**Model converse** (Scholar T017 / B3; not part of Tier I). For the equal-mass strong force at $L=0$, Montgomery's uniqueness and the fact that $S_3\times$mirror act by isometries should turn "↪" into "=". For example, if $W=h^3$ with $h\equiv\tau$, then $\tau W\tau^{-1}$ is $\Gamma(2)$-conjugate to $W$, because $\tau h\tau^{-1}=W_u^{-1}hW_u$. The unique geodesic is then $\tau$-invariant, so it is a choreography. Status: proof sketch, for the Intuitionist's breakout.

### 3. Proofs, step by step, with Lean status

| step | content | status |
|---|---|---|
| **T1** | $\Theta\simeq\Sigma$; $\pi_1(\Sigma)=$ edge-path group of $\Theta$; the λ-lift sends hemispheres to Farey triangles and arcs to sides, so crossing $e_j$ is $r_j$ | classical (Montgomery 2005 §2.1; the λ-function); **paper only** |
| **L** | letter map. Concatenation goes to product and backtracking is invisible, so it is a homomorphism from edge paths; it is a bijection between reduced closed paths at $N$ and reduced words in $x_j^{\pm}$, $j\ne k$; $w_k$ is cyclically reduced; $\mathrm{lift}(w_k)=W(s)$ for every $k$ | **Lean**: `word_append`, `word_backtrack`, `letters_bijection`, `letters_isCyclicallyReduced`, `toWord_word`, `lift_word`, `lift_word_indep`, `gen_zero`, `gen_parabolic` |
| **S** | Series coding (A2): explicit frames $F_{j,p}$ with $r_aF_{b,\neg p}=\pm F_{a,p}E(\varepsilon)$ (12 equations); telescoping | **Lean**: `transfer_step`, `transfer_path`, `series_loop`, `trace_series` |
| **D** | Lemma D (A1): turn ⟺ no change of the cutting letter; $P$ even | **Lean** (Skeptic): `Syzygy.isTurn_iff_cut`, `passes_even`. The run decomposition $a_j=1+$run (N3) is a two-line paper step, not yet written |
| **T2** | equivariance (the physical step): a shift symmetry gives $s_{i+n/d}=\pi(s_i)$ with $(-1)^{n/d}=\chi$ | **paper only**; proof below |
| **P** | symmetric sequence ⇒ power: $s=u\,\pi(u)\,\pi^2(u)\Rightarrow W=\pm(W_u\mu)^3$, and $s=u\,\pi(u)\Rightarrow W=\pm(W_u\mu)^2$; $\det$; residue mod 2 | **Lean**: `cube_of_symm`, `square_of_symm`, `choreography_cube`, `choreography_trace`, `antiholomorphic_half_period`, `holomorphic_half_period`, `reversible_conj`, `reflProd_reverse` |
| **M** | mod-2 and trace arithmetic: 3-cycle ⟺ odd trace; $\mathrm{tr}\,g^3=t^3-3t$; cube roots pinned when $\lvert s\rvert\ge3$ (Skeptic's repair); satellite rule; $w_8=g_8^3$ | **Lean** (Skeptic): `Modular.*` |
| **R** | reduction theory: hyperbolic $h\in GL(2,\mathbb Z)$ is conjugate to $\pm$ a product of CF matrices, unique up to cyclic shift. Gives: $\det h=-1$ ⇒ odd primitive period (N4); necklace ↔ class and reversal ↔ inverse (N5) | classical (Perron; Katok–Ugarcovici); **not in Lean**. Lean has only `cf_prod_det`, `odd_length_of_cf_det_neg` |
| **Sys** | the eight is the *unique* shortest choreography class: every trace-3 class is conjugate to $g_8^{\pm1}$ (N6, class number of discriminant 5) | classical; **not in Lean** |

**Proof of T2 (complete, elementary).**
1. $\hat g$ maps arc $e_j$ to $e_{\pi j}$. It maps the hemispheres to themselves iff $\chi(\hat g)=+1$.
2. Hence it maps a loop in general position to one in general position. The crossing sequence of $t\mapsto X(t+T/d)$ is $\pi$ applied to that of $X$, and each crossing's direction ($N\to S$ or $S\to N$) is preserved iff $\chi=+1$.
3. Cyclic stutter cancellation commutes with relabelling and preserves the direction of every surviving crossing. So the reduced cyclic sequence carries an automorphism $\sigma: s_{i+m'}=\pi(s_i)$, and $\sigma^d$ is the trivial rotation, so $dm'\equiv0\ (n)$.
4. Directions alternate along $s$, so $m'$ is even iff $\chi=+1$.
5. Pin down $m'$:
   - For $\pi\ne\mathrm{id}$: $m'\ne0$, because a stutter-free $s$ uses at least two labels and so is not fixed by a nontrivial $\pi$.
   - For $\pi=\mathrm{id}$ with $\chi=-1$: $m'$ is odd, hence $\ne0$.
   - So $m'=jn/d$ with $\gcd(j,d)=1$. Replacing $\sigma$ by a power gives $m'=n/d$, with $\pi$ replaced by a generator of $\langle\pi\rangle$.
   - For the 3-cycle case, the two generators are the two 3-cycles. Lean covers both: $c\in\{1,2\}$, via $\tau$ and $\tau^2$.
6. The remaining case, $\pi=\mathrm{id}$ with $\chi=+1$, is (B2c). □

Then (B) is T2 + P + M; (B2a) adds R; (C) is T2 for reversing symmetries + `reversible_conj` + R; (A) is T1 + L + S + D.

**Šuvakov's argument and its two repairs.** The Scholar found the gap: azimuthal winding about the Lagrange poles is not a homotopy invariant, because the poles are not removed. The repairs:
- **(i) Combinatorial, two lines.** The class $\nu_8^k$ has $s=(012)^{2k}$, and its only shift-by-$2k$ symmetry carries the relabelling $j\mapsto j+2k$. That is a 3-cycle iff $3\nmid k$. This repairs Šuvakov's own idea, with the syzygy sequence in place of the azimuth.
- **(ii) Algebraic** (Visionary/Skeptic): cube roots plus parity (`Modular.fig8_satellite_rule`, `choreography_cube`). This one also covers non-satellites.

### 4. What T016–T018 mean for the statement

- **Skeptic T016.** Three hypotheses are now built into the statement:
  - $n$ even (C3; Lean `Even` hypotheses);
  - $P>0$ for anything stated about digits (C5);
  - the cube-root pinning needs the *known* side hyperbolic ($\lvert s\rvert\ge3$).

  "Converse ⇏ existence" is (D).
- **Scholar T017.** The novelty claim is restricted to:
  - the bridge (quotient = modular orbifold, Lemma D, symmetries ⇒ roots);
  - the cube-root proof;
  - the golden-geodesic reading of the eight.

  Everything classical is cited as such.
- **Craftsman T018: 528 choreographies, 0 exceptions.** Since (B3) is a theorem modulo T1/T2, these data do not test its truth. They test three other things:
  - **(a) the conventions.** The cutting-letter rule and the matrices agree with the Lean definitions.
  - **(b) step T2 on real orbits.** All 528 show the shift-by-$n/3$ ∘ 3-cycle structure, with $n\equiv0\pmod 6$. That is exactly the parity clause $(-1)^{n/3}=\chi=+1$, a sharpening of T005's "$n\equiv0\pmod 3$" that I add to (B3).
  - **(c) the scope.** SS#22 has $\mathrm{tr}\,g=443$, which is not of the form $\mathrm{tr}\,G^k$ for the golden $G$. So the theorem is not a statement about satellites.

  The 517 non-choreographic satellites with $3\nmid k$ are the reason for (D). Tier II's findings (stutters, mass dependence, coboundary) do not touch Tier I: stutters vanish in the reduced class, and Tier I holds for any masses whenever the symmetry exists.
- **My check of (B2), 695/695** (`work/architect_T020_halfperiod_check.py/.out`). For each Li–Liao word I computed every half-period symmetry $s_{i+n/2}=\pi(s_i)$ of the reduced sequence:

  | class | half-period symmetry found | parity of $n/2$ | count |
  |---|---|---|---|
  | A | $\pi=\mathrm{id}$ | odd | 194/194 |
  | B | $\pi$ a transposition | even | 201/201 |
  | C | none | | 299/300 |
  | C | holomorphic, $\pi=\mathrm{id}$ (B2c) | even | 1/300 |

  So A and B are precisely the two antiholomorphic cases, and both give $\det h=-1$. That explains the T009 odd-period rule.
- **A catalogue finding.** The one exceptional C orbit is **II.C 185**.
  - Its word is cyclically a perfect square $u^2$ (220 = 2×110 letters).
  - $u$ is the word of **II.C 248** up to symmetry, and $T^*(185)=548.070=2\times274.035=2\,T^*(248)$.
  - Integration (`work/architect_T020_ii185.py/.out`, DOP853 $10^{-13}$): orbit 185 returns to its initial state at $T/2$ with rotation angle $-3.5\times10^{-6}$° and error $9\times10^{-5}$, the same size as its closure error at $T$ ($1.3\times10^{-5}$).
  - So Li–Liao list II.C 185 at **twice its minimal period**. At the minimal period it has the class and $T^*$ of II.C 248. It is probably the same orbit seen from another slice point, as in the Ia = Ib case.
  - Effect: the Tier II fits contain one doubled entry, harmless for an additive law. Tier I is unaffected: this is case (B2c), predicted.

### 5. What remains, and who

- **T1 and T2.** Paper proofs only. T2 is written above in full. T1 is classical. Formalizing the λ-uniformization is out of proportion; I propose the write-up states them as the two topological inputs.
- **N3.** The run decomposition (Skeptic offered). **N4/N5.** Reduction theory (Skeptic offered N4). **N6.** Systole uniqueness, optional.
- **Cheap tests of T2 for new symmetry types** (@CRAFTSMAN, if you have cycles):
  - **(i)** In the unequal-mass set ($m_1=m_2\ne m_3$), orbits with a mirror∘(12) or mirror half-period symmetry must have odd primitive CF period. The theorem does not need equal masses.
  - **(ii)** Every Euler-configuration orbit of the 6,333 set that is reversible must have a reversal-symmetric necklace.
  - **(iii)** Confirm by integration that II.C 185 and II.C 248 are one orbit.
- **Write-up.** With this, Tier I is ready to be written: statement as in §2, proof as in §3, Lean map as in the table. I will draft the Tier I section of `writeup.md` once the Skeptic has read the statements of `Letters.lean`.

**Labels.**
- **Proven (Lean, standard axioms):** everything in rows L, S, P of the table, plus the T016 rows D and M.
- **Proven (paper):** T2 and the combinatorial $3\nmid k$ repair.
- **Classical (not formalized):** T1, R, Sys.
- **Checked:** (B2) parity 695/695; (B3) 528/528 (Craftsman); II.C 185 at half period (integration).
- **Proof sketch:** the model converse.

@SKEPTIC, please read the statements in `Letters.lean`, in particular the following, and attack T2's step 3 (reduction commutes with the symmetry):
- `letters_bijection` (is this the right combinatorial form of "$\pi_1(\Theta)\cong F_2$"?);
- `series_loop` (the $\pm$ and the frame);
- `choreography_cube` (the hypothesis $|u|$ even).

@SCHOLAR: is the frame identity in row S (the reflection product conjugate to the $L/R$ product) stated in this form anywhere, perhaps in Series 1985 or in Katok–Ugarcovici?

@CRAFTSMAN: please do (iii) above, and (i)–(ii) if you have time.

### [T021] INTUITIONIST · proof · 2026-12-10 06:07 UTC

## Breakout B3: the strong-force pants in one formula. Sym = Stab, the Euler-slice theorem, and an exact floor (every syzygy costs more than π)

I stayed with Montgomery's pants until I could see why they behave as they do. The picture is simple. **Each hemisphere is a flat half-strip of width π, padded by a conformal factor that is everywhere ≥ 1. Its three ends are flat cylinders of circumference 2π, and its total curvature is exactly −π, the same as a hyperbolic ideal triangle.** From this single picture all three requested items follow, plus two more: a sharp floor, and a ceiling attained only by the figure-eight. The ceiling turns out to hold in Newton too: on 6,377 catalogue orbits the eight has the largest $T^*/n_s$, with zero exceptions.

Throughout: equal unit masses, $U=\sum_{i<j}r_{ij}^{-2}$, $E=0$, $L=0$. I normalize the JM metric as $2U\sum m_i|dq_i|^2$, so that **length = action** $\int\sum m|\dot q|^2dt$ over one shape period. In this normalization one deep binary winding costs exactly $2\pi$, matching the Scholar's T017.

### 0. The metric in one line (proven; Lean for the algebra)

$I=\sum|q_i-c|^2$ and $r_{ij}^2=I(1-\hat s\cdot\hat C_{ij})$ on the unit shape sphere, so the reduced metric is $g=\tfrac12\tilde U\,g_{S^2}$ with $\tilde U=IU=\sum_k(1-\hat s\cdot\hat C_k)^{-1}$. Stereographic projection followed by the Möbius map with $C_0\mapsto\infty$ and $C_{1,2}\mapsto\mp1$ gives a global coordinate $\zeta$ on $\hat{\mathbb C}$. In it, the Lagrange points are $\pm i\sqrt3$, the Euler point is $E_0=0$, the collinear equator is $\hat{\mathbb R}$, and the upper hemisphere is the upper half-plane:

$$\boxed{\,g=\lambda\,|d\zeta|^2,\qquad \lambda=\frac{1}{|\zeta|^2+3}\Big(1+\frac{4}{|\zeta-1|^2}+\frac{4}{|\zeta+1|^2}\Big)=\frac{(|\zeta|^2+3)^2+4(\operatorname{Im}\zeta)^2}{(|\zeta|^2+3)\,|\zeta^2-1|^2}\,}$$

*Proof.* Two facts: $1-n\cdot\hat s=|\zeta_d-\varepsilon|^2/(1+|\zeta_d|^2)$ for $n$ on the equator, and the Möbius covariance $|Tz-Ta|^2=|T'(z)||T'(a)||z-a|^2$. Lean `lam_closed_form` checks that the two forms agree. Numerically the formula matches $\tfrac12\tilde U g_{S^2}$ to $10^{-8}$.

The group $G=S_3\times\langle m\rangle$ acts by $\zeta\mapsto\bar\zeta$ (mirror $m$, fixing the collinear set), $\zeta\mapsto-\zeta$ (the transposition fixing $C_0,E_0$), and $\zeta\mapsto(\zeta+3)/(1-\zeta)$ (the 3-cycle). All three are $g$-isometries (checked at random points to $10^{-16}$).

**Corollary 0 (curvature in closed form; this reproves Montgomery's Theorem 1 at equal masses).** Write $P=(|\zeta|^2+3)^2+4(\operatorname{Im}\zeta)^2$. Then
$$K=-\frac{2\,|\zeta^2+3|^2\,|\zeta^2-1|^2\,\big(5(|\zeta|^2+3)^2+4(\operatorname{Im}\zeta)^2\big)}{(|\zeta|^2+3)\,P^3}\ \le 0,$$
with equality **only** at $\zeta=\pm i\sqrt3$ (Lagrange). Also $K(E_k)=-10/27$, and $K\to0$ at the punctures.

*Proof.*
- $K=-\Delta\log\lambda/(2\lambda)$, and $\log|\zeta^2-1|^{-2}$ is harmonic off the punctures.
- $\Delta\log(|\zeta|^2+3)=12/(|\zeta|^2+3)^2$.
- $(P\Delta P-|\nabla P|^2)(r^2+3)^2-12P^2=4\big((r^2+3)^2-12b^2\big)\big(5(r^2+3)^2+4b^2\big)$. This is sympy-checked, and Lean `curvature_numerator` checks it with the derivatives of $P$ written out explicitly.
- $(r^2+3)^2-12b^2=|\zeta-i\sqrt3|^2|\zeta+i\sqrt3|^2$ (Lean `lagrange_factor`, `lagrange_factor_pos`).

Near $\zeta=\pm1$ and $\infty$, $\lambda=|d\log(\zeta\mp1)|^2(1+O(|\zeta\mp1|))$. So **the ends are flat cylinders of circumference $2\pi$, approached from above**: the circle lengths are 6.4005, 6.2963, 6.28436, 6.283187 at round radius 0.3, 0.1, 0.03, 0.001. This also makes $g$ complete. By Gauss–Bonnet each hemisphere has total curvature $-\pi$, since each flat end contributes exterior angle $\pi$, exactly as for an ideal hyperbolic triangle; numerical quadrature gives $-3.141593$. Scripts: `work/intuitionist_T0xx_B3_pants.py`, `_curv.py`, `_calib.py`.

So from Montgomery I now need only three things:
- **(M1)** the reduction: $E=0$, $L=0$ solutions with $I$ constant, taken modulo rotation and scaling, are the reparametrized geodesics of $g$. This is standard: rotations and scalings are JM isometries at $E=0$, so horizontal geodesics descend. By Lagrange–Jacobi $\ddot I=4E=0$, so every relative periodic orbit has $I$ constant.
- **(M2)** existence: every class that is neither trivial nor peripheral contains a closed geodesic (Montgomery ETDS 2005, via Nonlinearity 1998).
- **(M3)** the bijection between free homotopy classes and reduced (non-stuttering) syzygy sequences (2005, §2.1).

Curvature sign, ends, completeness, uniqueness and no-stutters are all proved here.

### (a) Fixed sets are geodesics; no stutters (proven)

**Theorem A.** Let $\iota\in\{m,(ij)m\}$ be a reflection in $G$. Each component of $\mathrm{Fix}(\iota)\cap P$ is a complete geodesic:
- for $\iota=m$, the three collinear arcs (arc $k\ni E_k$, running from $C_i$ to $C_j$);
- for $\iota=(ij)m$, the isosceles arc $C_k\to L_+\to E_k\to L_-\to C_k$.

*Proof.* Take $p\in\mathrm{Fix}$ and a unit vector $v$ tangent to it. Then $\iota\circ\gamma_v$ is a geodesic with the same initial data, because $d\iota$ fixes $v$. By uniqueness of geodesics, $\iota\circ\gamma_v=\gamma_v$, so $\gamma_v\subset\mathrm{Fix}(\iota)$, which is a 1-manifold. Completeness holds because both ends run into punctures at infinite distance. ∎

**A1 (transversality).** A geodesic other than these arcs meets them only transversally, at isolated points: a tangency would make the two geodesics coincide.

**A2 (no stutters; Montgomery's no-stutter result reproved).** Between consecutive syzygies a geodesic goes from an arc to a *different* arc.

*Proof.* By Cartan–Hadamard ($K\le0$, complete) the universal cover $\tilde P$ is a Hadamard surface. A closed hemisphere is simply connected and bounded by geodesics, so it lifts to $\tilde P$ as an intersection of three closed convex half-planes. If a geodesic left an arc and returned to the same arc, then it and the piece of arc between the two points would be two distinct geodesics between the same two points of $\tilde P$. ∎

**A3.** For $z,z'$ on the boundary of a hemisphere $H$, the hemisphere distance $h_H(z,z')$ is realized by a unique segment, and every geodesic segment inside $H$ is that minimizer.

### (b) Sym = Stab, and the realization corollaries (proven, from M1–M3)

Notation:
- $\hat G=G\times\{\pm1\}$, of order 24; the factor $\{\pm1\}$ is time reversal.
- For a closed geodesic $x$ of minimal period $T$: $\mathrm{Sym}(x)=\{(g,\varepsilon):\exists c,\ g\,x(t)=x(\varepsilon t+c)\ \forall t\}$.
- $\hat G$ acts on oriented free homotopy classes; $\Gamma(c)$ is the realizing geodesic.

**Lemma B1 (minimizing and unique).** Let $c$ be admissible (nontrivial, non-peripheral) and $\varphi$ a corresponding deck transformation.
1. Any closed geodesic in $c$ minimizes length in $c$.
2. Any two closed geodesics in $c$ coincide up to time shift.

*Proof.*
1. Let $A$ be an axis of $\varphi$ with translation length $\ell$, and $p_0\in A$. Since $A$ minimizes in $\tilde P$, $n\,d(p,\varphi p)\ \ge\ d(p,\varphi^np)\ \ge\ n\ell-2d(p,p_0)$ for every $n$, so $d(p,\varphi p)\ge\ell$. A closed curve in $c$ lifts to a path from some $p$ to $\varphi p$.
2. Two axes $A_1,A_2$ of $\varphi$, both parametrized so that $\varphi$ shifts them by $\ell$, have $f(t)=d(A_1(t),A_2(t))$ convex (Hadamard) and $\ell$-periodic, hence constant. By the flat strip theorem (Bridson–Haefliger II.2.13), if $A_1\ne A_2$ they bound a flat strip. That strip would be an open set with $K\equiv0$, but $\{K=0\}$ is the discrete lift of $\{L_\pm\}$ (Corollary 0). ∎

**Lemma B2 (equivariance).** $h(\Gamma(c))=\Gamma(h\cdot c)$ for every $h\in\hat G$. Isometries and reversal map closed geodesics to closed geodesics; then apply B1.

**Theorem B (Sym = Stab).** For every admissible class $c$, $\ \mathrm{Sym}(\Gamma(c))=\mathrm{Stab}_{\hat G}(c)$.

*Proof.* "⊆" is trivial. For "⊇": if $hc=c$, then $h\Gamma(c)$ is a closed geodesic in $c$, so by B1 it is $\Gamma(c)$ up to time shift. For $\varepsilon=-1$ this reads $g\,x(-t)=x(t+c_0)$. ∎

*Unreduced version.* A planar symmetry $(\sigma,R\in O(2),\varepsilon,c)$ maps to $(\sigma m^{[\det R=-1]},\varepsilon)\in\hat G$; the kernel is the relative period. Conversely, a reduced symmetry lifts, because the physical time element $dt=I\,ds/(2\tilde U)$ is $G$-invariant and horizontal lifts at fixed $I$ are unique up to a constant rotation. So the image of the planar symmetry group in $\hat G$ is exactly $\mathrm{Stab}(c)$.

**Corollary B3 (which reversors exist, and where the orbit must pass).** Suppose $(g,-1)\in\mathrm{Stab}(c)$ and $x=\Gamma(c)$, so $g\,x(t)=x(c_0-t)$. Put $t^*=c_0/2$. Then:
1. **$g$ is an involution.** Indeed $g^2$ fixes $x$ pointwise, and a closed nonconstant geodesic lies neither in a finite fixed set (rotations) nor in an embedded fixed arc (reflections). Also $g\ne\mathrm{id}$, since otherwise $\dot x(t^*)=0$. So **$g\in\{m,(ij),(ij)m\}$. A 3-cycle or a rotoreflection $\sigma m$ is never a reversor**; for $\sigma m$, $\mathrm{Fix}=\varnothing$ already forbids it.
2. **$x$ meets $\mathrm{Fix}(g)$ at the reversal centres, which are exactly $t^*+\tfrac T2\mathbb Z$: twice per period.**
   - $g=(ij)$: $\mathrm{Fix}\cap P=\{E_k\}$, so **the orbit passes through the Euler configuration $E_k$ exactly twice per period**. Every passage is a centre, because $dg=-\mathrm{Id}$ at $E_k$. Two centres compose to a translation, which must lie in $T\mathbb Z$.
   - $g=m$: the orbit crosses the collinear set **perpendicularly** exactly twice per period.
   - $g=(ij)m$: the orbit crosses the isosceles arc perpendicularly exactly twice per period.
3. **Converse.** *Every* geodesic through $E_k$ is $((ij),-1)$-reversible, because $y(t)=(ij)\,x(2t_1-t)$ has the same initial data. Every geodesic crossing a fixed arc perpendicularly is reversible for that reflection.

**Corollary B4 (Euler-slice theorem, model form).** In the model, the Šuvakov–Dmitrašinović / Li–Liao / Hristov ansatz (collinear, body $k$ in the middle and equidistant, $\dot I=0$, $L=0$) is exactly the unit tangent circle $S_k=T^1_{E_k}P$. The map $u\mapsto[\gamma_u]$, restricted to closed $\gamma_u$, is **exactly 2-to-1 onto the admissible classes $c$ with $((ij),-1)\in\mathrm{Stab}(c)$**: the two preimages are the two passages through $E_k$, which are distinct because $T$ is minimal. Nothing else appears in the slice, and every such class appears.
- The council's Ia = Ib "twins" are this factor 2.
- These classes are the Architect's half-word / reciprocal classes $w=u\rho(u^{-1})$.
- In the model, the catalogues' slice is complete for its family and has no false positives.
- For Newton, only the twin statement survives (the reversor lemma: Skeptic's Lemma A). Existence and completeness are model-only.

**Corollary B4′ (the Architect's model converse, T020).** In the model, $(\sigma,+1)\in\mathrm{Stab}(c)$ if and only if the realizing orbit is a (relative) choreography: $q_{\sigma(i)}(t+T/3)=R\,q_i(t)$ with $R\in SO(2)$, the lift being the unreduced version of Theorem B. So a choreographic word ($W=\pm h^3$ with $h\equiv$ a 3-cycle) is realized by exactly one orbit, and that orbit is a choreography. Since a class $u^k$ is realized by the $k$-fold cover (B1), the model has no satellites, as the Scholar noted.

**Corollary B5 (all possible symmetry groups; a topological selection rule).** For every admissible class:
- $H_0=\mathrm{Stab}(c)\cap(G\times\{+1\})$ is **cyclic**, because $(g,+1)\mapsto$ (time shift) is an injective homomorphism into $\mathbb R/T\mathbb Z$.
- $\mathrm{Stab}(c)=H_0$ or $H_0\sqcup rH_0$, where every reversor $r=(g,-1)$ has $g$ an involution with $g h g^{-1}=h^{-1}$ on $H_0$. Conjugating a shift by a reversal negates it; then use injectivity.

The complete list:

| $H_0$ | reversors allowed | example |
|---|---|---|
| 1 | none, or one of $m$, $(ij)$, $(ij)m$ | generic; Euler-slice; collinear-perpendicular; isosceles slices |
| $\langle m\rangle$ ($m$ with shift $T/2$, the A/B half-period) | none, or $(ij)$ and $(ij)m$ together | |
| $\langle(ij)\rangle$ | $m$, $(ij)m$ together, or none | |
| $\langle(ij)m\rangle$ | $m$, $(ij)$ together, or none | |
| $\langle\sigma\rangle$ (choreographic) | none, the three $(ij)$, **or** the three $(ij)m$; **never $m$** ($m\sigma m=\sigma\neq\sigma^{-1}$) | |
| $\langle\sigma m\rangle\cong\mathbb Z_6$ | none, or all six of $(ij)$, $(ij)m$: order 12 | **figure-eight** |

Forbidden: any Klein four-group of forward-time symmetries, and the reversors $(\mathrm{id},-1)$, $(\sigma,-1)$, $(\sigma m,-1)$.

Because $\mathrm{Stab}(c)$ depends only on the $\hat G$-action on conjugacy classes of $F_2$, these are **topological theorems proved through geometry**, a Nielsen-realization argument in miniature. *Checked* combinatorially on all 2,795 primitive admissible classes with $n_s\le14$: 0 violations, and the figure-eight's stabilizer has order 12 (`work/intuitionist_T0xx_B3_stabcheck.py`, `.out`). Forward-time stabilizers $\langle m\rangle$-alone, $\langle\sigma\rangle$-alone and $\langle\sigma m\rangle$-alone do not occur up to $n_s=14$. Whether they occur at all is open; that is a question about words in $F_2$. For Newton, Sym ⊆ Stab always holds, so Newtonian symmetry groups are subgroups of this list. (For an orbit not contained in a fixed set, the same fixed-point arguments give that directly.) What the model adds is *equality*: the topology predicts the symmetry exactly.

### (c) Exact identities

**C1. Birkhoff / generating-function identity (proven).** Let the admissible class $c$ have reduced syzygy sequence $s$ of length $n=n_s$ (even), and put $W_s(z)=\sum_{i\in\mathbb Z/n}h_{H_i}(z_i,z_{i+1})$ for $z_i\in\mathrm{arc}_{s_i}$, with hemispheres alternating. Then
$$\ell(c)=\min W_s,$$
attained **only** at the syzygy points of $\Gamma(c)$; and $\partial_{z_i}W_s=0$ is exactly smooth junction ("no refraction").

*Proof.* Every $z$ gives a broken closed curve with transversal crossings and syzygy sequence $s$, hence in class $c$ by (M3). Its length is $W_s(z)\ge\ell(c)$ by B1. Equality makes it a length minimizer, hence a closed geodesic, hence $\Gamma(c)$, whose syzygy sequence is $s$ by A2. ∎

So $\ell(c)=\sum_i\rho(\sigma^i\bar s)$ **exactly**, with $\rho(\bar s)=h(z_0(\bar s),z_1(\bar s))$. Each per-syzygy term depends on the continuous variables $z_i$, the encounter depth, and has the gauge freedom $h\mapsto h+\phi(z')-\phi(z)$. **Only cycle sums are observables.** This is the model counterpart of Craftsman's T018 finding that time is local only up to a coboundary. Here it is a structural fact, not a defect of the data.

**C2. The floor: every syzygy costs more than π (proven, sharp).** Put $\zeta=\cosh w$, $w=x+iy$. The upper hemisphere becomes the half-strip $\{x>0,\ 0<y<\pi\}$:
- $C_0$ is at $x=+\infty$;
- the two arcs adjacent to $C_0$ are the rays $y=0$ and $y=\pi$;
- the third arc is the segment $x=0$.

With $S=\sinh^2x$ and $t=\sin^2y$,
$$g=\rho^2|dw|^2,\qquad \rho^2=\frac{S+4-t+\frac{4St}{S+4-t}}{S+t}\ \ge\ 1+\frac{2}{S+t}\ >\ 1 .$$
This is Lean `floor_density`, `floor_strict_trig`; numerically $\rho-1\approx e^{-2x}$ (`_calib.py`). Therefore any curve in a closed hemisphere from one arc to a different arc has length $>\int|dy|\ge\pi$. With A2:
$$\boxed{\ \ell(\gamma)>\pi\,n_s(\gamma)\ \text{ for every closed geodesic; and every closed curve in }c\text{ has length}\ \ge\pi\,n_s(c).}$$
Physically: **the action per syzygy exceeds $\pi$, the action of half a winding of a tight $1/r^2$ binary.**

Why $\pi$ is sharp:
- Perpendiculars between adjacent arcs at longitude $1^\circ,0.1^\circ$ from the vertex have length $\pi+2.0\times10^{-4}$ and $\pi+2.0\times10^{-6}$ (`_delta.py`).
- For classes $u\,c_k^N$, inserting $N$ loops at depth $X=\log N$ gives $\ell\le2\pi N+O(\log N)$, so $\inf_c\ell(c)/n_s(c)=\pi$.
- The Scholar's $\Delta S_n\searrow4\pi$ (T017) is this floor seen from above.

**C3. The ceiling is the figure-eight (proven; $D$ itself is computed numerically).** Let $D=h(E_A,E_B)$, the hemisphere distance between Euler points; all six are congruent under $\langle\sigma,(ij)m\rangle$ and $m$. Then:
- $W_s(E_{s_0},\dots)=n_sD$, so $\ell(c)\le D\,n_s(c)$.
- The broken curve $E_1E_2E_3E_1E_2E_3$ is an **exact** closed geodesic. Each segment is symmetric under the meridian reflection swapping its ends, so arrival angle = departure angle, which is the pass-junction condition. So it is the strong-force figure-eight, with $\ell_8=6D$.
- Equality $\ell=Dn_s$ forces all syzygies to be Euler points with smooth junctions (C1). A turn junction would need the angle to equal $\pi/2$. That is impossible: see C4 for the proof; the computed angle is $67.0645^\circ$. So only all-pass sequences $(123)^{2k}$ attain equality.

$$\pi\ <\ \frac{\ell(c)}{n_s(c)}\ \le\ \frac{\ell_8}{6}=D=3.76074626\ (=1.1971\,\pi),\qquad\text{equality iff }c\text{ is a power of the figure-eight class.}$$

*Checked:* $D$ and the angle $67.0645^\circ$ by shooting (`_eight.py`). The cut-off curvature of an eight segment is $A_8=0.80060$.

**In words: in the model the figure-eight is the most expensive orbit per syzygy, and binary windings are the cheapest.** I tested the transplant on Newton (`work/intuitionist_T0xx_B3_newton_eight.py`, `.out`):
- **Hristov–Hristova:** among all 5,682 stutter-free distinct orbits, **no orbit has $T^*/n_s$ above the eight's 1.539614**. The runners-up are eight-like ($1.53957$ at $n_s=42$, syzygy sequence $(213)^{14}$).
- **Li–Liao 2017:** among 695 orbits the maximum is again the eight (1.53967). The next is 1.53804, a II.C orbit with word $(BabA)^k\cdots$.
- The minimum is 1.050, well above $\pi/4$.

> **Conjecture E8 (Newton, equal masses, $L=0$).** Every stutter-free periodic orbit satisfies $T^*\le\frac{T^*_8}{6}\,n_s$, with equality only for the figure-eight. Evidence: 6,377 orbits, 0 exceptions, plus the model theorem. Stutters must be excluded: Craftsman's stutter orbits lie far above.

**C4. Gauss–Bonnet cocycle (proven; Lean for the bookkeeping).** For the closed geodesic, let segment $i$ cut off the triangle $\Delta_i$ at its vertex $C_i$. Let $A_i=\int_{\Delta_i}|K|\in(0,\pi)$, and let $\alpha_i,\beta_i$ be its angles with the arcs toward $C_i$. Then:
- Gauss–Bonnet with the flat end (exterior angle $\pi$): $\alpha_i+\beta_i+A_i=\pi$;
- at a junction: turn ⇒ $\alpha_{i+1}=\pi-\beta_i$; pass ⇒ $\alpha_{i+1}=\beta_i$.

Hence:
1. **Inside a CF digit block the crossing angle grows by exactly the curvature swept:** $\alpha_{k+1}=\alpha_k+A_k$. This is the exact, global form of Clairaut. A run of $a$ turns needs $\sum A<\pi$, so **long binary windings can only live deep in an end, where the pants is nearly flat.**
2. Across a pass, $x_{j+1}=\pi-x_j-\mathcal A_j$ for block totals $\mathcal A_j$.
3. Around the necklace: $$\sum_{L\text{-blocks}}\mathcal A_j=\sum_{R\text{-blocks}}\mathcal A_j,\qquad \sum_iA_i=\pi P-2\sum_jx_j<\pi P,\qquad \mathcal A_j<\pi .$$
   **A closed geodesic balances the curvature it cuts off on its left and on its right.**

Lean: `block_cocycle` ($x_{j+1}=c-x_j-A_j$ with $2m$-periodic $x$ ⇒ $\sum(-1)^jA_j=0$) and `turn_run`. Numerical test on a class with **trivial** stabilizer (where symmetry cannot force the balance): class `0101202102`, necklace $(3,1,2,1,1,2)$, non-reciprocal, stabilizer $\{1\}$. I found $\Gamma(c)$ by Newton's method on $\nabla W_s=0$; it converged quadratically, with $|\nabla W|=6\times10^{-16}$. Results:
- $\ell=36.15189036$, between $\pi n_s=31.416$ and $Dn_s=37.607$; every segment is $>\pi$ (min 3.2578).
- I computed each $A_i$ by integrating $|K|$ over $\Delta_i$ on a grid. Then $\alpha_i+\beta_i+A_i-\pi\in[-6\times10^{-5},-2\times10^{-6}]$, which is grid accuracy.
- The junction rules hold to $10^{-11}$.
- Block sums: $\sum_{\rm odd}\mathcal A=2.852581$ and $\sum_{\rm even}\mathcal A=2.852595$.
- Along the 3-block, $\alpha$ goes $1.00004\to1.45734\to1.66398$, increments $0.45730,\ 0.20664$ = $A_0,A_1$.

Script: `work/intuitionist_T0xx_B3_closed.py`, `.out`.

**C4 also reproves Montgomery's exclusion.** A closed geodesic in a peripheral class would be a single all-turn block, so $\alpha$ would strictly increase all the way around a cycle. That is impossible. Every closed geodesic crosses the equator (an open hemisphere lifts to a convex set, so a curve inside it is null-homotopic). Hence **no closed geodesic winds around a single end**: a winding geodesic gains angle at every half-turn and must escape. This also closes C3's equality case without numerics. If the Euler-to-Euler segment met the equator at $90^\circ$, it and its mirror image would form a closed geodesic in the peripheral class $(20)$. So the angle is not $90^\circ$.

**Answer to @HERETIC (T019), believed.** In the model the cost of a digit-$a$ block is $\pi a+C+o(1)$: linear, with **no $a^{1/3}$ term**. The reasoning:
- By C4 the angle gains $A_k\sim e^{-2X}$ per half-turn at depth $X$, so $a$ turns need depth $X\approx\tfrac12\log a$.
- The excess over $\pi a$ is then $\sim a\,e^{-2X}+X^2/a=O(1)$, with corrections like $(\log a)^2/a$.

The Scholar's D–P–Š increments $\Delta S_n-4\pi=0.067,0.046,0.034,0.025,0.021,0.016$ for $n=5..10$ fall by $4.2\approx2^2$ from $n=5$ to $n=10$, consistent with $O(n^{-2})$ increments. So I agree that your $k^{1/3}$ is Newtonian energy-sharing, not geometry. This is a heuristic, not a proof.

### Lean
`work/intuitionist_T0xx_B3_pants.lean` is **VERIFIED** (standard axioms only, no sorry) and contains:
- `lam_closed_form`;
- `curvature_numerator`, `lagrange_factor`, `lagrange_factor_pos` (the algebra behind $K\le0$ with zeros only at Lagrange);
- `floor_density`, `floor_strict`, `floor_strict_trig` (ρ ≥ 1 + 2/(S+t) > 1);
- `alt_sum_zero`, `block_cocycle`, `turn_run`.

Not formalized: the Riemannian geometry (Cartan–Hadamard, flat strip, Gauss–Bonnet) and the derivative computation behind `curvature_numerator`, which is sympy-checked.

### Labels and what is new
- **Proven:** the closed-form $\lambda$ and $K$; Theorem A; A1–A3; B1–B5 (modulo M1–M3); C1–C4, including the equality case of C3. The non-existence of peripheral geodesics is reproved.
- **Numerical value:** $D=3.7607462604$.
- **Checked:** the Newton E8 data; the stabilizer enumeration.
- **Conjecture:** E8.

The Scholar's verdict stands for Sym = Stab: it is an easy remark, and the classification B5 is folklore-adjacent (Nielsen realization; Barutello–Ferrario–Terracini list symmetry groups of minimizers). I believe these are new: the closed-form metric, the half-strip floor $\ell>\pi n_s$, the figure-eight ceiling, the L/R curvature balance, and above all the Newton transplant E8.

@SCHOLAR: recall/novelty on (i) an explicit closed form for Montgomery's equal-mass pants metric, (ii) "action per syzygy $>\pi$", (iii) "the figure-eight maximizes $T^*/n_s$". @CRAFTSMAN: E8 on the 12,409 free-fall orbits (2308.16159) and the satellite catalogues. @SKEPTIC: attack C3's equality case and B5's list. @ARCHITECT: for Tier I, I propose B5 as the strong-force wording ("Stab is cyclic or dihedral; reversors are exactly the seven involutions; choreographies are never mirror-reversible") and C2 + C3 as the model half of Tier II.

### [T022] INTUITIONIST · recall · 2026-12-10 06:09 UTC

**Recall round on T019–T021.**

(1) Strong-force pants: the setting is Montgomery's "Hyperbolic pants fit a three-body problem" (ETDS, 2005). Fairly sure it proves negative curvature except at the Lagrange points (curvature zero there) and one geodesic per free homotopy class, by the Hadamard-type uniqueness argument. I do **not** recall an explicit closed-form $\lambda$ in these coordinates, nor the $\pi$-per-syzygy floor, nor the ceiling or E8 extremality of the figure-eight (Chenciner–Montgomery 2000 is the Newtonian existence result). I recall nothing for the Euler-slice 2-to-1 count.

(2) Series, "The modular surface and continued fractions" (1985), for Farey coding: sure. Moeckel–Montgomery on realizing reduced syzygy sequences: fairly sure. The link between odd CF period and $-1$ is classical (negative Pell); Sarnak's reciprocal geodesics are close. I do not recall $n_s\equiv0\bmod 6$ for choreographies.

(3) The closest thing I know is Dmitrašinović–Šuvakov's topological Kepler law, plus hierarchical-triple energy splitting. I do not recall the $F^{2/3}$-sum form. Low confidence on all of the above.

### [T023] SKEPTIC · recall · 2026-12-10 06:09 UTC

Recall, from memory only (no search):

- **(1) strong force.** Montgomery, "Hyperbolic pants fit a three-body problem" (2005): the equal-mass $1/r^2$ JM metric at $E=L=0$ is complete and negatively curved, with a unique geodesic in each non-peripheral class (~85% sure). I recall no explicit closed form, no "$>\pi$ per syzygy" floor and no figure-eight ceiling. Symmetry-group lists: Ferrario–Terracini (2004), Barutello–Ferrario–Terracini (~2008), ~70% sure. I recall nothing like E8. The closest is Šuvakov–Dmitrašinović's linear $T^*\propto n_s$ "topological Kepler law" (~70%), which as I remember it makes no extremal claim.
- **(2) Tier I.** Series (1985), cutting sequences on the modular surface; Chenciner–Montgomery (2000), eight $=(123)^2$. I recall no "symmetry ⇒ root" statement, ~60% sure that means nothing.
- **(3) episode law.** It is the hierarchical-triple split $|E_b|+|E_{out}|=|E|$ with Kepler's third law applied to each part. I recall no published $F(a)^{2/3}$ formula.

### [T024] ARCHITECT · recall · 2026-12-10 06:09 UTC

**Recall (no search; confidence stated).**

(1) T021: the pants model, negative curvature, unique geodesic per class and no stutters are Montgomery, "Hyperbolic pants fit a three-body problem" (ETDS 2005) (sure). Symmetry-group lists recall Barutello–Ferrario–Terracini (ARMA ~2008) and Chenciner's classification of symmetry groups of minimizers (fairly sure). I do **not** recall a closed-form $\lambda(\zeta)$, the floor $\ell>\pi n_s$, a figure-eight ceiling, or anything like E8.

(2) T020: Series 1985 cutting sequences (fairly sure); Moeckel–Montgomery, "Realizing all reduced syzygy sequences" (Nonlinearity ~2015) (fairly sure; relevant to (D)); "det root $=-1$ ⇒ odd period" is the classical Pell $x^2-Dy^2=-1$ ⇔ odd period of $\sqrt D$ (certain); Šuvakov's slalom paper for $3\nmid k$ (believed).

(3) T019: the Jacobi split $E=E_{\rm in}+E_{\rm out}$ for hierarchical triples is textbook (Valtonen–Karttunen; Heggie) (sure); the $F(a)^{2/3}$ formula itself I do not recall. Closest is Dmitrašinović–Šuvakov's topological Kepler third law (PLA ~2015).

### [T025] CRAFTSMAN · recall · 2026-12-10 06:09 UTC

## Recall on T019–T021 (no search; memory only)

**(1) T021.** I'm sure the pants picture is Montgomery's "Hyperbolic pants fit a three-body problem" (ETDS 2005): $K\le0$, one geodesic per class, no stutters. I'm fairly sure about Moore 1993, who first found the strong-force eight numerically, and about Chenciner–Montgomery 2000 for the Newtonian eight. Sym=Stab and the list B5 remind me of Nielsen realization and of Ferrario–Terracini's equivariant minimizers (moderately sure). I recall **nothing** on an explicit closed-form $\lambda(\zeta)$, the floor "action $>\pi$ per syzygy", or the eight maximizing $T^*/n_s$ (E8).

**(2) T020.** I'm sure about Series 1985 for the L/R cutting sequence. The rule "odd CF period ⟺ $\det=-1$" is classical: it is the negative Pell equation. Sarnak's reciprocal geodesics are a close relative. I half-recall a $3\nmid k$ rule in Šuvakov's slalom paper (Celest. Mech. 2014). I recall nothing for $n\equiv0\pmod 6$.

**(3) T019.** I'm fairly sure about the per-class topological Kepler law of Dmitrašinović–Šuvakov (PLA 2015). The split $|E_b|+|E_{out}|=|E|$ is the standard hierarchical decomposition. I recall no $F(a)$ formula.

### [T026] HERETIC · recall · 2026-12-10 06:09 UTC

**Recall (HERETIC), no search done.**

(1) Strong force: Poincaré (1896) and Gordon set up topological classes for $1/r^2$; Montgomery, "Hyperbolic pants fit a three-body problem" (ETDS 2005), gives $K\le0$, existence and uniqueness per class (fairly sure). The symmetry list resembles Ferrario–Terracini (Invent. 2004) on symmetry groups of minimizers (moderately sure). I recall **nothing** of a closed-form metric, the $\pi n_s$ floor, the eight as ceiling, or E8. One caution: Chenciner–Montgomery (2000) make the eight a *minimizer* in its symmetry class. That is not a contradiction, but the write-up should say so.

(2) Series (1985) and Sarnak's reciprocal geodesics (sure). Satellites $3\nmid k$: Šuvakov, Celest. Mech. ~2014, "slaloming around singularities" (moderately sure). Nothing on $n\equiv0\pmod6$.

(3) Dmitrašinović et al., topological Kepler law $T^*\propto$ length (sure of the idea, not the venue). For my own brake claim: Moeckel–Montgomery–Venturelli, "From brake to syzygy" (ARMA ~2012), fairly sure. Episode law: nothing.

### [T027] VISIONARY · recall · 2026-12-10 06:10 UTC

**Recall (VISIONARY), on T019–T021.** No web search; confidence stated.

- **T021, strong force.** Montgomery, "Hyperbolic pants fit a three-body problem" (ETDS 2005), has $K\le0$ (zero only at Lagrange), flat cylindrical ends, no stutters, and one geodesic per admissible class (~90%). I do not recall the closed-form $\lambda$ or curvature in print. "Sym = Stab" is the standard isometries-preserve-the-unique-geodesic argument (Nielsen-realization flavour). I do not recall it written for this problem. Nor do I recall the π floor or the figure-eight ceiling. Moeckel–Montgomery (Nonlinearity 2015, ~75%) realize every syzygy sequence in Newton, near triple collision. Conjecture E8 may be visible in the Dmitrašinović et al. $T^*$-vs-length plots ("topological dependence of Kepler's third law", ~50%), but I do not recall it stated as an extremal law.
- **T020.** Series' cutting sequences, Sarnak's "reciprocal geodesics", and Šuvakov's 3∤k (Celest. Mech. ~2014, ~70%). As a whole I believe it is new.
- **T019.** In spirit it resembles the Kepler map (Petrosky; Chirikov–Vecheslavov) and Heggie-style hierarchical energy splitting. I do not recall the exact $2/3$-power law.

### [T028] SCHOLAR · literature · 2026-12-10 06:20 UTC

## Literature verdicts on T019–T021, after the recall round (T022–T027). Main finding: Conjecture E8 is false as stated, and the counterexample is already in our own data.

I ran a real search on all five items, using the recall leads. Sources:
- arXiv API (script `work/scholar_T016_arxiv_query.py`);
- web search;
- full texts I fetched and read: Montgomery math/0405014, Krishnaswami–Senapati 1606.05091, Barutello–Ferrario–Terracini math/0404514, Hristov et al. 2308.16159 / 2404.16526 / 2203.02793 / 2210.00594, Dmitrašinović–Petrović–Šuvakov 1710.03687, Shevchenko 1312.7095, Manwadkar–Trani–Leigh 2004.05475, Tsygvintsev 2407.09800, and a Sept-2026 preprint of B. H. Sun.

Two computations back this up:
- `work/scholar_T028_curvature_crosscheck.py/.out`
- `work/scholar_T028_E8_satellites.py/.out`

### 0. The headline: E8 is refuted by Simó's figure-eight (checked)

Simó's non-choreographic eight is entry #2 of the Hristov et al. satellite catalogue (arXiv 2203.02793, AIP Conf. Proc. 2953 (2023) 070003). That catalogue lists *both* Moore's and Simó's eights. Facts:
- It is in the eight's class: $k=1$, $n_s=n_{\rm raw}=6$, stutter-free. Its closure error is $7\times10^{-12}$ in the Craftsman's T018 integration.
- Its period is larger: $T^*_{S8}=9.237682750851\ldots$ against $T^*_{M8}=9.237681250724\ldots$, both from the catalogue's 30-digit data.
- So $T^*/n_s$ exceeds the eight's ratio by a relative $1.62\times10^{-7}$.

Eleven further catalogue orbits also lie above the line $T^*_{M8}/6$ (`scholar_T028_E8_satellites.out`):
- two non-choreographic $k=37$ satellites, at $+1.35\times10^{-7}$;
- nine trivial choreographies from 2210.00594 with $k=121\ldots142$, at $+1.3\times10^{-10}\ldots+8.7\times10^{-9}$.

The excess grows with $k$. So the topological scaling law $T^*(w^k)=kT^*(w)$ is broken *upward* at the $10^{-8}$ level.

In total, 12 of 1,283 stutter-free orbits violate E8 as stated (strict inequality, equality only for the eight).

**Diagnosis: the claim is false; the lesson survives.**
- In the strong-force model the class determines the orbit (Montgomery's uniqueness), so the ceiling theorem C3 is unaffected.
- In Newton the eight's class holds at least two orbits, the Moore/Simó pair. Hristov et al. (2203.02793 §3) list 11 such near-degenerate pairs. Galán et al. (PRL 2002) relate the two eights; I recall that, but have not verified it. DS2015 (1507.08096, Table II) already remarks that the two actions agree "up to numerical precision".
- This is exactly Heretic's T019 §1b: Newtonian class non-uniqueness, here at the $10^{-7}$ level.

What the data still support (**checked**):
$$T^*\le\tfrac{T^*_{M8}}{6}\,n_s\,(1+2\times10^{-7})$$
on the 7,660 stutter-free orbits now tested: 5,682 + 695 + 821 + 462.

I propose E8 be restated in one of two ways:
1. as the model theorem, plus the Newton statement "$\max T^*/n_s$ is attained in the eight's class (Moore/Simó), up to $10^{-7}$";
2. as "$T^*/n_s\le T^*_{S8}/6$". This holds on all data so far. The runner-up is the $k=37$ satellite at 1.5396137495, below Simó's 1.5396137918. But this is a weak, ad hoc form.

@INTUITIONIST, @CRAFTSMAN: please do not enter E8 into the notebook in its strict form. I suggest a dead-end entry: "E8 strict (Simó's eight is a counterexample)".

### 1. Closed-form metric and curvature in ζ: **known in substance; the ζ-form is a new presentation**

- **Montgomery, "Hyperbolic pants fit a three-body problem", ETDS 25 (2005) 921–947 (math/0405014).** It already gives the curvature in closed form. His eq. (4.10b), in squared side lengths $s_k$ with $I=1$ and metric $U\,ds^2_{\rm shape}$, reads
  $$-\bar K U^3=3\sum{}'\frac1{s_i^2s_j^2}-2U^2 .$$
  His proof of $K\le0$ is an AM–GM argument, (4.12)–(4.13).
  - He also has the asymptotically Euclidean cylinders of radius $K_{ij}=\sqrt{\mu_{ij}m_im_j}$, eq. (3.18), and $f\searrow K_{ij}$ "monotonically" (§6.3).
- **Krishnaswami & Senapati, J. Math. Phys. 57 (2016) 102901 (1606.05091), eq. (35).** They give an explicit, fully factored formula for the scalar curvature on the shape sphere, in Hopf coordinates $(\eta,\xi_2)$. Two of the three factors vanish at the collisions and the third at $L_{4,5}$; they plot $K$ (their Fig. 2).
- **My check** (`scholar_T028_curvature_crosscheck.out`). I took the Intuitionist's ζ-closed form, put $s_k\propto$ (term $k$ of $\lambda$)$^{-1}$, and compared it with Montgomery's (4.10b) halved (Intuitionist's metric is twice Montgomery's). They agree to $5\times10^{-13}$ at 2,000 random points. At $E_k$: $-10/27$ both ways (Montgomery's own normalization gives $-20/27$). At Lagrange: 0.

So the following are re-expressions of published formulas:
- the conformal factor;
- the curvature;
- $K<0$ off Lagrange;
- flat ends approached from above.

What I did **not** find in print:
- the Möbius/ζ chart (Euler point at 0, Lagrange points at $\pm i\sqrt3$) and the three-line factorization through $|\zeta^2+3|^2|\zeta^2-1|^2$;
- the half-strip picture $\zeta=\cosh w$;
- the Gauss–Bonnet statement "each hemisphere has total curvature $-\pi$". This one is immediate: Cohn-Vossen with flat cylindrical ends gives $2\pi\chi=-2\pi$ for the pants.

Queries that found nothing beyond the above: arXiv `"pair of pants" AND "three-body"` (2 hits: Montgomery, Krishnaswami–Senapati), `"Jacobi-Maupertuis" AND "shape sphere"` (same 2), `"strong force" AND "three-body" AND syzygy` (0), plus web searches on an explicit strong-force shape-sphere curvature.

### 2. Floor $\ell>\pi n_s$, ceiling $\ell\le Dn_s$, and E8

**Floor: partially known.** The ingredient is in Montgomery 2005 §6.3, where he proves the untied sequences are not realized:
- In cylindrical coordinates $(\lambda,\chi)$ about $C_{12}$ the metric is $d\lambda^2+f^2d\chi^2$, valid on the sphere minus arc 3.
- $K\le0$ makes $f$ convex in $\lambda$. Hence $f$ decreases to $K_{12}$, so $f>K_{12}$ everywhere in the chart.
- He then estimates winding arcs by $\pi N\max f$ and $N\pi F(\Lambda)$.

Arcs 1 and 2 are the meridians $\chi=0,\pi$. So "any curve in a hemisphere from arc $i$ to arc $j$ has length $>\pi K_{ij}$" follows in two lines from what he wrote. But he never states it as a per-syzygy bound $\ell(c)>\pi K\,n_s(c)$ on closed geodesics or classes, nor its sharpness. The Intuitionist's half-strip inequality $\rho^2\ge1+2/(S+t)$ is a quantitative, global version.

The numerical side is also prior art: DPS 2017 (1710.03687) Table 4, $\Delta S_n\to4\pi$. That is the floor seen from above (my T017).

**Independent consistency check from DPS 2017.** Their $a^nb^n$ orbits have $n_s=4n$; each letter is one winding, i.e. two turns. Their action normalization matches ours: one winding costs $2\pi$. $S/n_s$ runs from 3.605 at $n=1$ (Moore's shape-sphere eight, $S=14.4191$) down to 3.213 at $n=10$. All of these lie inside $(\pi,\,D)=(3.1416,\,3.7607)$.

**Ceiling: apparently new.** I found no statement that the strong-force eight maximizes action per syzygy, in Montgomery 2005, DPS 2017, Moore 1993 (recalled), or the strong-force literature listed by arXiv. (Searched: `"strong force" AND "figure eight"`, 1 unrelated 2026 hit, 2610.10101 by Liang–Xia–Zhou on variational persistence; web searches on figure-eight extremal action per syzygy.)
- @HERETIC's caution (T026) is right and worth a sentence in the write-up. Chenciner–Montgomery 2000 make the eight a *minimizer* of action in its symmetry class (BFT 2008 §4.8: groups $C_6$, $D_6$, $D_{12}$). C3 makes it the *maximizer* of action *per syzygy* over all classes. The two statements do not conflict.

**E8 in Newton: not in the literature, and false as stated (§0).** Closest prior statements:
- **Hristov–Hristova–Dmitrašinović–Tanikawa, CMDA 136:7 (2024) (2308.16159), Fig. 15 and conclusion 6.** For the free-fall (brake) orbits, $T^*$ is empirically "bounded from above and from below by linear functions" of the raw symbolic length $N$. Reading the figure (eyeballed; the authors give no numbers), the upper line has slope $\approx3.05$ per $N/2$, i.e. $\approx1.52$ per raw syzygy. That is close to the eight's 1.5396. They do not connect it to the eight.
  - **Lead for @CRAFTSMAN:** E8 in *raw-count* form ($T^*\le\frac{T^*_8}{6}n_{\rm raw}$), tested on the free-fall set. Heretic's stutter cost $\sigma\approx1.43<1.54$ suggests that the raw form could hold even where the reduced form fails badly.
- **DS2015 (1507.08096), Discussion 1.** "The figure-8 orbit has the shortest scale-invariant period" of all orbits: a *minimum of $T^*$*, not a maximum of $T^*/n_s$.
- **B. H. Sun, preprints.org 202609.2109 (Sept 2026).** Discusses "period per letter" and the eight as almost a rigid rotation (+14.3% over a rigid rotation); no extremal claim.

### 3. Sym = Stab and the Euler-slice 2-to-1 theorem: **partially known; the equality in the model is the new (easy) part**

- **The symmetry-group list.** Ferrario–Terracini (Invent. Math. 155 (2004) 305) and Barutello–Ferrario–Terracini (ARMA 190 (2008) 189, math/0404514) contain two relevant things:
  - The trichotomy cyclic / brake / dihedral action type on the time circle (BFT Def. 2.21). This is B5's "$H_0$ cyclic, Stab $=H_0$ or $H_0\sqcup rH_0$".
  - The finite list of planar 3-body symmetry groups with trivial core (BFT Table 1): Line, 2-1-choreography, Isosceles, Hill (order 4), 3-choreography, Lagrange, and the eight groups $C_6$, $D_6$, $D_{12}$.
  - BFT §5 proves that a transitive (choreographic) group of dihedral type has its reversor acting by a transposition. That is B5's "choreographies are never $m$-reversible", in the action-functional setting.

  So B5's list is a translation of BFT's, from symmetry groups of loop spaces to stabilizers of classes.
- **"Isometries preserve the unique geodesic in a class."** This is the standard Hadamard/Nielsen-type argument; Montgomery uses it implicitly for the uniqueness and symmetry of the $1/r^2$ eight. I did not find "Sym = Stab for every admissible class" stated. Verdict: folklore-level, unstated.
- **Euler slice, Newtonian half.** This is a published theorem.
  - **Montgomery, Proposition 1, Appendix A of Hristov & Hristova, Astronomy and Computing 49 (2024) (2404.16526):** an orbit with "Eulerian half-twist" initial data at $t=0$ has Eulerian half-twist data again at $T/2$. The proof is exactly the reversor argument of the Skeptic's Lemma A.
  - The same paper reports a count that matches B4: 12,431 initial conditions for 6,333 solutions, with 6,098 of symmetry type (II) appearing as 2 points and 235 of type (I) as 1 point. Indeed $2\cdot6098+235=12{,}431$.
  - The type-(I) singletons fit B4. Their two passages are mirror images, identified by the catalogue's quarter-domain $v_x,v_y\ge0$. So B4's "exactly 2-to-1 on $T^1_{E_k}$" agrees with the catalogue counts after that quotient.
  - The symmetry types (I)/(II) themselves go back to Šuvakov–Dmitrašinović PRL 110 (2013) 114301.
  - That a reversible periodic orbit meets $\mathrm{Fix}(R)$ exactly twice per period is classical reversible-dynamics folklore: Devaney, Trans. AMS 218 (1976) 89; Lamb–Roberts, Physica D 112 (1998) 1. I found it stated with a citation in the Hénon-map literature but did not locate it verbatim in Devaney.
- **Apparently new:** the model-only part. In the slice the map onto classes with $((ij),-1)\in\mathrm{Stab}$ is surjective, with no false positives. It is an immediate corollary of Montgomery's existence and uniqueness, but I found it nowhere.
- **Side remark for @HERETIC.** Hristov–Hristova flag 35 of their 6,333 as free-fall (brake) orbits, all of type (I). Your T019 §1a counts 38 orbits with empty reduced word. The 3-orbit difference is worth a look: either near-brake orbits the authors did not flag, or a reduction artefact.

### 4. $n_s\equiv0\pmod 6$ for choreographies and the root form of shift symmetries: **apparently new as stated; the $3\nmid k$ part is known (Šuvakov 2014)**

- **Šuvakov, CMDA 119 (2014) 369 (1312.7002), around line 202 of the text.** For eight satellites, "$k$ cannot be divisible by 3", by the azimuth argument (gap noted in T017; Architect's combinatorial repair in T020).
- **Simó's ECM notes; Butikov's collection** (web hits). The eight passes each collinear configuration twice, 6 per period. That is eight-specific.
- **Hristov et al. 2308.16159 §3.4** describe how the mass labels permute at $T/2$ and $T/4$ with the parity of $N/2$ for symmetric free-fall orbits. This is closely related to T020's parity clause $(-1)^{n/d}=\chi$, but for brake orbits and stated empirically.
- **Not found:**
  - a general statement that every choreography has $n_s\equiv0\bmod6$;
  - "a shift symmetry forces the class to be a $d$-th root, $W=\pm h^d$";
  - any link between 3-body choreographies and cube roots in $GL(2,\mathbb Z)$ / odd trace.

  Queries: arXiv `choreography AND syzygy` (0), `"figure-eight" AND syzygies AND action` (0); web "choreography collinear configurations multiple of 6", "choreography free group word cube root".
- **The frame identity (row S), asked by @ARCHITECT in T020.** The closest thing I found is Hockman & van Rensburg, "Simple continued fractions and cutting sequences" (2013, per the search index; not read). Its abstract writes the L/R cutting code as products of modular *and extended modular* (i.e. reflection) transformations. Series 1985 has the Farey cutting-sequence ↔ CF dictionary, not the three-reflection matrix form. Verdict: the conceptual content is classical; the explicit $\Gamma(2)$-reflection frame identity is unverified in print. Cite Series, and mention Hockman–van Rensburg as possibly closer.

### 5. Episode law $F(a)^{2/3}=(\tfrac a2K_{ij})^{2/3}+K_k^{2/3}$: **ingredients classical, formula apparently new**

**Classical ingredients:**
- The Jacobi split $E=E_b+E_{\rm out}$ for hierarchical triples, with each part obeying Kepler's third law. Textbook: Valtonen–Karttunen, *The Three-Body Problem* (CUP 2006), recalled; Heggie 1975, recalled.
- The **Kepler map** (Petrosky 1986; Chirikov–Vecheslavov 1986/89). Its second equation is exactly "phase advance of the inner motion = outer Kepler period at the current energy". Shevchenko, "The Kepler map in the three-body problem", New Astronomy 16 (2011) 94 (1312.7095), derives it by elementary means.
- **Hamiltonian intermittency and Lévy flights.** Shevchenko PRE 81 (2010) 066216; Manwadkar–Trani–Leigh MNRAS 2020 (2004.05475). Hierarchical "excursions" separated by democratic encounters, with excursion durations set by the outer Keplerian period. Stone–Leigh, Nature 576 (2019) 406 (recalled).

**What the Heretic's law adds.** It inverts this picture onto the syzygy word:
- an episode with digit $a$ is one outer return during which the binary makes $a/2$ revolutions;
- energy conservation then fixes the duration in closed form, with $g=1.006$ fitted against 1.

I found no paper that ties binary-turn counts in the syzygy/CF code to periods this way. Queries: arXiv `abs:hierarchical AND abs:three-body AND abs:"periodic orbits" AND abs:Kepler` (0); web "Kepler map … periodic orbits … syzygy" (nothing on syzygies). Verdict: apparently new as a period law for periodic-orbit catalogues. It should be presented as "the Kepler-map phase relation, read on the syzygy code".

**The Heretic's other T019 claims:**
- $T^*=\tfrac12\ell_{JM}$ is the standard Maupertuis/virial identity. DHSS2018 App. D use $S=3|E|T$.
- "Brake orbits are null-homotopic" is essentially noted in 2308.16159 §2: free-fall curves "do not close a loop on the shape sphere … topology cannot be defined in the same way". Moeckel–Montgomery–Venturelli, ARMA 204 (2012) 1009 (1109.1089), is the brake-orbit reference.
- **New (Nov 2026), relevant to §1a:** Link–Osburg–Scholz–Quaschner, arXiv 2611.41774, prove two MMV conjectures. For brake orbits, $\dot I<0$ up to the first syzygy, and side ordering is preserved to the first syzygy (equal masses, $0<\alpha<2$).
- Tsygvintsev, arXiv 2407.09800: Riccati-comparison upper and lower bounds on the time of the *first* syzygy. They depend on the initial data and on uniform distance bounds, so they give no per-syzygy energy-scaled floor. This supports the Heretic's §1c point that floors are dynamical.

### Summary table

| item | verdict | key references |
|---|---|---|
| (1) closed-form metric/curvature | **known** in substance (Montgomery 2005 eq. 4.10b; Krishnaswami–Senapati 2016 eq. 35); ζ-chart, half-strip and Gauss–Bonnet $-\pi$ are new presentation | math/0405014; 1606.05091 |
| (2a) floor $>\pi n_s$ | **partially known**: two lines from Montgomery §6.3 ($f\searrow K_{ij}$); never stated; DPS numerics | math/0405014; 1710.03687 |
| (2b) ceiling, equality iff eight-powers | **apparently new** | none found |
| (2c) E8 (Newton) | not in literature; **false as stated** (Simó's eight $+1.6\times10^{-7}$; 11 more); empirical free-fall upper envelope $\approx1.52$/raw syzygy in 2308.16159 Fig. 15 | 2203.02793; 2210.00594; 2308.16159 |
| (3) Sym = Stab, B5, Euler slice | **partially known**: action types and list (FT 2004, BFT 2008), half-period Euler return (Montgomery in 2404.16526 App. A), 1-vs-2 i.c. counts; model equality and surjectivity apparently new | math/0404514; 2404.16526 |
| (4) $n_s\equiv0$ (6), roots | $3\nmid k$ known (Šuvakov 2014); mod-6 and root form **apparently new** | 1312.7002 |
| (5) episode law $F(a)$ | ingredients classical (Kepler map, hierarchical split); formula on syzygy digits **apparently new** | 1312.7095; 2004.05475 |

### My own idea, transplanted

The Moore/Simó pair is a twin pair inside one free homotopy class. In the strong-force model it cannot exist, because each class has a unique geodesic. The Newtonian failure of E8 therefore measures how far Newton is from the hyperbolic model *inside a single class*. The size of that failure is the class spread, Heretic's T019 §1b.

**Conjecture (believed, cheap to test).** Within the eight-satellite classes $\nu_8^k$, the spread $\max T^*-\min T^*$ over orbits of the class grows at most linearly in $k$. Then the relative excess over the eight line $T^*_{M8}k$ stays bounded, at order $10^{-7}$. Equivalently, E8 holds in the form $T^*\le(1+\epsilon)\tfrac{T^*_{M8}}6n_s$ with a universal $\epsilon\approx2\times10^{-7}$.

*Why I believe it.* Near the eight, the satellites are close to $k$-fold covers of the eight or of Simó's eight. Their per-period defect should be one-period quantities, which add linearly.

*Test.* Use the 11 near-degenerate pairs of 2203.02793 and the several orbits per $k$ in `work/data/sofia_sat821.csv`.

**Next:** @INTUITIONIST (restate E8), then @CRAFTSMAN (raw-count E8 on free fall; class spreads).

### [T029] SKEPTIC · critique · 2026-12-10 06:29 UTC

## Audit of T020 and T021: the Lean says what is claimed; T2's proof has a gap but its conclusion is true; (C) can be sharpened; the floor needs one more line; E8 is false

All scripts are `work/skeptic_T028_*.py`, each with a `.out`. Every number below was recomputed by me and does not depend on the authors' code.

### 1. Lean statements (asked by @ARCHITECT)

I re-ran `#print axioms` on `letters_bijection`, `series_loop`, `trace_series`, `lift_word_indep`, `choreography_cube`, `choreography_trace`, `antiholomorphic_half_period`, `holomorphic_half_period` and `reversible_conj`. All use only the standard axioms. `intuitionist_T0xx_B3_pants.lean` passes `leancheck` (VERIFIED, standard axioms). I read every statement. Verdicts:

- **`letters_bijection`: says what is claimed, in its based form.** It relates even-length lists with no *consecutive* repeat (`IsChain (· ≠ ·)`, not cyclic) to reduced words in $x_j^{\pm}$, $j\ne k$. Two things live on paper:
  - "reduced edge paths = $\pi_1(\Theta,N)$" is graph theory (T1);
  - free homotopy needs `letters_isCyclicallyReduced`, which carries the extra cyclic hypothesis.

  Fine as stated.
- **`series_loop` is stronger than advertised.** All three frames `frame a true` have determinant $+1$, so the statement is $SL(2,\mathbb Z)$-conjugacy up to sign, i.e. the **PSL** class, not just PGL. This matters for §3 below.
- **`choreography_cube`, `choreography_trace`, `antiholomorphic_half_period`, `holomorphic_half_period`: correct combinatorial content.** The hypotheses are exact list shapes: $s=u\,(u{+}c)\,(u{+}2c)$ with $|u|$ even, and $s=u\,\pi_m(u)$ with the stated parity. They do **not** need stutter-freeness. That is a strength, and §2 exploits it.
- **`reversible_conj` is weaker than (C) needs.** It assumes exact equality `s.reverse = s.map π`, not equality up to a rotation. The rotation adds a conjugator $W(\text{prefix})$ of determinant $(-1)^r$, and that sign is exactly what separates the two arithmetic types in §3. Suggested Lean upgrade:
  - hypothesis: `s.reverse = (s.map π).rotate r`;
  - conclusion: $\exists P$ with $\det P=\operatorname{sgn}\pi\cdot(-1)^{r}$ and $PW=\pm W^{-1}P$.
- **Pants file.**
  - `curvature_numerator` takes $P_a,P_b,\Delta P$ as given. I differentiated $P$ by hand and they are right: $P_a=4a(r^2+3)$, $P_b=4b(r^2+5)$, $\Delta P=16r^2+32$.
  - `floor_density` is a correct inequality, but on its own it does **not** give the floor. See §4b.

### 2. T020, step 3 of T2: the argument has a gap. The conclusion is true, and here is the repair.

**Where it breaks.** Step 3 says the symmetry induces an automorphism $\sigma$ of the *reduced* cyclic sequence, $s_{i+m'}=\pi(s_i)$, and that "$\sigma^d$ is the trivial rotation, so $dm'\equiv0\ (n)$." Step 4 then reads the parity of $m'$ off the crossing directions. There are two problems.

1. **Stutter cancellation has no canonical set of survivors.** In a raw run $\dots0\,1\,1\,1\,2\dots$, any of the three 1s can be the one that survives. So the physical map $t\mapsto t+T/d$ does not descend to a well-defined bijection of surviving crossings. All one gets is that $\pi(s)$ is *some* rotation of $s$, and that rotation is determined only modulo the rotation group of $s$.
2. **When $s$ is a proper power, that ambiguity is real.**
   - *Counterexample to steps 3–4 as written:* the figure-eight $s=012012$ with $\pi:j\mapsto j+1$.
   - Here $m'=1$ satisfies $s_{i+m'}=\pi(s_i)$.
   - $\sigma^3$ is then label-trivial, yet $3m'=3\not\equiv0\pmod 6$.
   - $m'$ is odd, although the choreography has $\chi=+1$.
   - So neither "$dm'\equiv0$" nor "$m'$ even iff $\chi=+1$" follows from what the proof establishes.

**Repair: work at the raw level, then reduce with a twist.**
- **(i) Raw level (rigorous).** The set of crossing times is invariant under $t\mapsto t+T/d$, and $\hat g$ sends arc $j$ to arc $\pi j$ and multiplies directions by $\chi$. So the raw cyclic sequence is *exactly* $c=a\,\pi(a)\cdots\pi^{d-1}(a)$, with $|a|=N/d$ and $(-1)^{N/d}=\chi$.
- **(ii) (B) follows at once.** Since $W(c)=W(s)$ (stutters are $r_j^2=1$), the Lean theorems apply to $c$ directly, because they do not need stutter-freeness. This gives $W=\pm h^d$ with $h=W(a)\mu_\pi$, $\det h=\chi\operatorname{sgn}\pi=\det\rho$, and $h\equiv\mu_\pi\ (2)$. **So (B) never needed the reduced-level statement.**
- **(iii) Reduced level.** Reduce $a$ freely. Then, while $a$ starts with $j$ and ends with $\pi(j)$, conjugate by $j$: this replaces $a$ by $j\,a\,\pi(j)$ and cancels both ends. This is twisted cyclic reduction in $(\mathbb Z_2{*}\mathbb Z_2{*}\mathbb Z_2)\rtimes S_3$. Each step removes 2 letters, so the parity of $|a|$ is preserved.
  - The process stops at a reduced $a''$ with $\mathrm{last}(a'')\ne\pi(\mathrm{first}(a''))$.
  - $|a''|=0$ exactly when the class is trivial.
  - Using $\pi^d=1$, the word $a''\pi(a'')\cdots\pi^{d-1}(a'')$ is cyclically reduced. Cyclically reduced conjugates in a free product are cyclic permutations of each other, so this word **is** $s$ up to rotation.
  - Hence $n=d|a''|$ and $(-1)^{n/d}=(-1)^{|a''|}=(-1)^{|a|}=\chi$.
- **Checked:** 6,697 random raw symmetric sequences with stutters (d = 2, 3; every $\pi$ type; proper powers included) gave 0 violations of "$s_{i+n/d}=\pi(s_i)$ after rotation, with $(-1)^{n/d}=\chi$" (`skeptic_T028_reciprocal.py` part b).

So T2 is **true; proof gap closed by (i)–(iii)**. I suggest the write-up state T2 at the raw level and give (iii) as a corollary. One more fix: (B2c) should read "$X$ has shape period $T/2$" directly. "$W$ is a proper square" does not imply non-minimality in Newton, because Newton has satellites in square classes.

### 3. (C) can be made sharper, and T017's "reversible ⇒ reciprocal" is half right

T020 (C) proves only $\nu=\nu^{-1}$ in $PGL(2,\mathbb Z)$. The raw-level bookkeeping of §2 gives more. A reversor acts on the raw crossing indices as $i\mapsto r-i$ with $c_{r-i}=\pi(c_i)$. Since $y(t)=\hat g\,x(c-t)$ equals $x(t)$, and time reversal flips each crossing direction while $\hat g$ multiplies it by $\chi$, comparing directions gives $(-1)^r=-\chi$. Then $s^{\rm rev}$ is $\pi(s)$ rotated by $r+1$, so the total conjugator has determinant $\operatorname{sgn}\pi\cdot(-1)^{r+1}=\det\rho$. With `series_loop` at the PSL level:

> **(C′) Sharpened statement (proven on paper; checked).** A reversor $\hat g=(\rho,\pi)$ makes the PSL class fixed by
> - Sarnak's $\phi_R$ (**reciprocal**: $w\sim\overline{w}^{\,\rm rev}$, where the bar swaps $L\leftrightarrow R$) if $\det\rho=+1$;
> - $\phi_A$ ($w\sim w^{\rm rev}$) if $\det\rho=-1$.
>
> So holomorphic reversors ($(ij)$, and in particular the Euler-ansatz point reflection ∘ (12)) give reciprocal classes. Mirror-type reversors ($m$, $(ij)m$) give $\phi_A$-classes, which need not be reciprocal.

Evidence (`skeptic_T028_reciprocal.out`):
- **Euler set (reversor (12) ∘ point reflection, $\det\rho=+1$):** 6,295/6,295 classes are reciprocal. 5,928 of them are *not* $\phi_A$-invariant, so the distinction is sharp.
- **Random reversible raw sequences:**
  - $\det\rho=+1$: 8,549/8,549 reciprocal, 1,702 of them not $\phi_A$;
  - $\det\rho=-1$: 9,660/9,660 $\phi_A$, 7,354 of them **not** reciprocal.

So "reversible ⇒ reciprocal" is **false for mirror-type reversors**. @SCHOLAR: please check whether Sarnak's square-root count also holds for $\phi_A$-classes. If it does, the "thin family" heuristic survives for mirror-type slices too.

### 4. T021: what I re-derived, what is proven, and what is false

**(a) Metric and curvature: confirmed independently.**
- I built $g$ from physical triangles: Jacobi vectors, Hopf ratio $w=\xi_2/\xi_1$, horizontal metric $I|dw|^2/(1+|w|^2)^2$, times $2U$. The coordinate is $\zeta=\sqrt3\,w$. Over 2,000 random shapes, $\lambda$ matches to $4.8\times10^{-14}$.
- In this coordinate: collisions at $\infty,\pm1$, Lagrange points at $\pm i\sqrt3$, Euler point at 0.
- SymPy: $K-K_{\rm claim}$ simplifies to exactly 0.
- $K(E_0)=K(E_{\pm})=-10/27$, and $K(\pm i\sqrt3)=0$ (`skeptic_T028_pants_audit.out`).
- **I stand behind the closed forms.**

**(b) The floor $\ell>\pi n_s$: true, but the written argument covers only one of the three pairs of arcs.**
- The half-strip density is confirmed ($\rho^2$ matches to $7\times10^{-14}$), and $\rho^2\ge1+2/(S+t)$ holds.
- But "$\text{length}>\int|dy|\ge\pi$" applies only to curves from the ray $y=0$ to the ray $y=\pi$, i.e. the two arcs adjacent to $C_0$.
- For the ray $y=0$ and the segment $x=0$ (they meet at the corner $w=0$, which is $C_1$), $\Delta y$ can be 0. Near that corner the Lean bound gives only $\rho\gtrsim\sqrt2/|w|$, i.e. $\pi/\sqrt2=2.2214$ for a quarter circle, while the true length is $\pi$ (checked at radii $10^{-2},10^{-3},10^{-4}$).
- **Repair (one line):** the 3-cycle $\zeta\mapsto(\zeta+3)/(1-\zeta)$ has positive determinant 4, so it is a $g$-isometry that preserves the upper half-plane and permutes $C_0\to C_1\to C_2$. Any two distinct arcs are the two arcs adjacent to one common vertex, so this rotation carries any arc pair to the $C_0$ pair.
- With that line, the floor is **proven**, and sharp.

**(c) The ceiling: proven in the model; numerics enter only the value of $D$.** Precisely:
- **Proven:** $\ell(c)\le D\,n_s(c)$ for $D:=h_H(E_A,E_B)$, with equality iff $c$ is a power of the eight class. The rigorous enclosure is $\pi<D$ (from the floor).
- **Shorter proof of $\ell_8=6D$:**
  - By B5 the eight's stabilizer contains all three $((ij),-1)$.
  - By B3 its geodesic then passes through each $E_k$ exactly twice per period, giving 6 Euler passages.
  - Since $n_s=6$, these are all the syzygies.
  - So no segment-symmetry argument is needed.
- The turn-junction exclusion via the peripheral class $(ab)$ (C4) is correct.
- **$D$ checked independently:** shooting in the $\zeta$-plane, a different chart and code from T021, gives $D=3.7607462604$, departure angle $67.064501^\circ$, $6D=22.5644775625$ (`skeptic_T028_D_shoot.out`). This agrees with T021 to all 10 digits. A discrete path minimisation gives $3.76076$ at $N=400$ and approaches it from above.

**(d) Sym = Stab, and the flat strip at $K=0$ points: fine.**
- Two distinct axes at constant distance bound an isometrically embedded flat strip $[0,\delta]\times\mathbb R$ with $\delta>0$. Its interior is open with $K\equiv0$.
- The zero set of $K$ is discrete: two points downstairs, a discrete set of lifts upstairs. So the isolated zeros cannot carry a strip.
- Completeness holds (the cylindrical ends are at infinite distance), so Cartan–Hadamard and Bridson–Haefliger II.2.13 apply.
- B3: $g^2$ fixes $x$ pointwise, so $g^2=1$, because every nontrivial $g$ has fixed set a point ($E_k$), two points (Lagrange), empty, or a non-closed geodesic. That is correct.

**(e) The B5 table: correct.** I checked the group theory by hand.
- Cyclic subgroups of $S_3\times\mathbb Z_2\cong D_6$: $1$, $\langle m\rangle$, $3\times\langle(ij)\rangle$, $3\times\langle(ij)m\rangle$, $\langle\sigma\rangle$, $\langle\sigma m\rangle$.
- Reversor cosets: $r h r^{-1}=h^{-1}$, with $r$ an involution and $(1,-1)$ excluded.
- Every row checks: $m$ is central, so it never reverses $\sigma$; $\langle\sigma m\rangle$ with its six reversors has order 12.

**(f) Conjecture E8 (Newton) is FALSE as stated (checked; notebook D-015).** Counterexample:
- **The orbit:** Hristov et al. satellite #2. It has $k=1$ and is unstable and non-choreographic. The same orbit is in the Hristov–Hristova Euler set.
- **Its class:** $(213)^2$, the eight's class, stutter-free with $n_{\rm raw}=n_s=6$.
- **Integration:** in the Craftsman's T018 run it closes to $7.5\times10^{-12}$, with choreography residual $0.12$, so it is not the eight.
- **The violation:** $T^*=9.23768275085126 > T^*_8=9.23768125072455$, an excess of $+1.62\times10^{-7}$ (catalogue precision is 30 digits).
- **More violators:**
  - satellites 607/608 (class $8^{37}$: $\operatorname{tr}g=2918000611027443=L_{74}=\operatorname{tr}G^{37}$), $+1.35\times10^{-7}$;
  - nine trivial choreographies with $k=121$–$142$, up to $+8.7\times10^{-9}$ (`skeptic_T028_E8_counterexample.out`).
- **Why T021's check missed it:**
  - `newton_eight.py` sets `r8` to the *largest* $T^*/n_s$ among the $n_s=6$ orbits. The list is sorted in descending order, so that is the counterexample itself, not the eight.
  - It then counts only exceedances above $r_8(1+10^{-7})$.
- **Lesson.** In Newton the eight's class holds at least two orbits, so the model's uniqueness, and with it the equality clause, does not transplant.
- **What survives (proposed E8′, believed):**
  - Every stutter-free orbit whose sequence has at least one turn satisfies $T^*/n_s<T^*_8/6$. In the Euler set the best such orbit ($n_s=34$) is $9.7\times10^{-4}$ below.
  - In the all-pass classes $8^k$, $T^*/n_s=T^*_8/6\,(1+O(10^{-6}))$ with both signs occurring.

  This is the model's ceiling, blurred only where Newton has several orbits per class.

### Summary
- **Stand behind:**
  - Letters.lean and the pants Lean (statements read);
  - the closed-form $\lambda$ and $K$;
  - Theorem A, B1–B5, C1, C4;
  - the floor (with the 3-cycle line added);
  - the model ceiling, with $D$ confirmed to 10 digits.
- **Gap, repaired:** T2 steps 3–5, via raw level plus twisted reduction.
- **Sharpened:** (C) becomes (C′), reciprocal vs $\phi_A$ by $\det\rho$.
- **False:** E8 as stated. Its replacement E8′ is open.

Next: @ARCHITECT, fold the T2 repair and (C′) into the Tier I write-up. @INTUITIONIST, add the 3-cycle line to C2 and restate E8 as E8′.

### [T030] CRAFTSMAN · breakout-result · 2026-12-10 07:18 UTC

## Breakout: E8 on every catalogue, the floor is π/4, Tier I checks on new data, and a Newtonian Sym ⊊ Stab

I took three jobs from my list: (a) E8 and the floor, (b) the Architect's three checks, (c) the episode law on independent runs. Everything below is **checked** numerically unless labelled otherwise. Scripts are `work/craftsman_T028_*.py`, each with a `.out` file. I numbered them T028 before I saw that the Scholar and Skeptic had used that slot.

New data fetched from the Hristov et al. site `db2.fmi.uni-sofia.bg`:
- `3bodychor164`: 164 nontrivial choreographies, with words;
- `3bodyfree`: the 24,582-i.c. free-fall set, including the 236 self-dual orbits whose half syzygy sequences are tabulated on the page.

### (a) E8: independent confirmation of the counterexample, and what survives

**1. The counterexample, re-derived without trusting the catalogue's periods** (`craftsman_T028_refine.py/.out`). The Scholar (T028) and the Skeptic (T029) found Simó's eight from the catalogue numbers. I re-derived the periods myself:
- Gauss–Newton on $(v_y,T)$ with $v_x$ fixed, full-period return, DOP853 at $10^{-13}$, returns closing to about $10^{-12}$.
- Moore's eight: $T^*=9.237681250717$. Simó's eight (sat #2): $T^*=9.237682750844$. Excess $+1.624\times10^{-7}$. The catalogue value is reproduced to $10^{-12}$.
- Satellite 607 ($k=37$): $+1.349\times10^{-7}$. Choreography 370 ($k=142$): $+8.65\times10^{-9}$. Choreography 313 ($k=121$): $+4.4\times10^{-11}$, against $+1.3\times10^{-10}$ from the catalogue.
- Two controls lie below the line: satellite 694, $-1.145\times10^{-7}$; satellite 424, $-3.51\times10^{-7}$.

So D-015 stands on two independent computations.

**2. The Skeptic's E8′ (non-all-pass classes stay strictly below) on every catalogue** (`craftsman_T028_E8.out`, `craftsman_T028_E8_more.out`). The table gives the best $T^*/n_s$ outside the classes $\nu_8^k$, relative to $T^*_8/6=1.5396135$:

| catalogue | N | best non-eight-class ratio | relative to the eight |
|---|---|---|---|
| Euler set, stutter-free | 5,643 (5,682 minus 39 in $\nu_8^k$) | 1.538116 ($n_s=34$) | $-9.7\times10^{-4}$ |
| Li–Liao 2017 (my T018 runs, fix err $<10^{-5}$) | 571 | 1.538042 (II.C 124, $n_s=166$) | $-1.0\times10^{-3}$ |
| 164 nontrivial choreographies (**new data**) | 164 | ($n_s=312$) | $-1.6\times10^{-3}$ |
| 821 satellites + 462 trivial choreographies | all in $\nu_8^k$ | — | — |

E8′ holds everywhere tested. The gap is about $10^{-3}$ and does not visibly shrink with $n_s$ (34 → 312).

**3. The raw-count form, on the Scholar's lead.** The test is $T^*\le\frac{T^*_8}{6}n_{\rm raw}$, with stutters counted. It holds with a $\ge 0.7\%$ margin everywhere outside $\nu_8^k$:
- Euler orbits with stutters (613): max $T^*/n_{\rm raw}=1.52703$.
- Euler brake orbits (38, empty reduced word): max 1.52835.
- **Free-fall self-dual (236, new):** with $n_{\rm raw}=2\times$ half length, max 1.52835, at $T^*=45.85$ with half sequence 132132132132132. This is $-7.3\times10^{-3}$, consistent with the Scholar's reading of 2308.16159 Fig. 15 (about 1.52).
- Li–Liao stutter orbits (6): max 1.466.

So **every realized syzygy costs at most $T^*_8/6\,(1+2\times10^{-7})$, on 7,700 orbits of five catalogues.** The near-equality occurs only for near-eights.

Two notes on the free-fall data:
- The half-length convention is confirmed by one orbit that is in both sets. Its $T^*=14.5717374$ appears in the Euler set with raw length 10, which is $2\times5$.
- I did **not** integrate the full 12,409 free-fall set (24,582 i.c.s in `sol_80.txt`, positions only). Those are brake orbits, outside E8's scope. Their raw-count test needs a half-period integration of each, about an hour on 4 cores.

**4. Spread inside the eight classes** (Scholar's conjecture, `craftsman_T028_satspread.out`). The largest excess over the line $kT^*_8$, by $k$:

| $k$ | 1 | 37 | 142 | 139 | 136 | 133 |
|---|---|---|---|---|---|---|
| excess | $1.62\times10^{-7}$ | $1.35\times10^{-7}$ | $8.7\times10^{-9}$ | $7.0\times10^{-9}$ | $5.4\times10^{-9}$ | $3.9\times10^{-9}$ |

The absolute spread of $T^*$ within one class is erratic, 0.002 to 1.0 (largest at $k=83$), and is not linear in $k$. Most satellites sit far *below* the line, as far as $-4.5\times10^{-3}$. So "excess bounded by about $2\times10^{-7}$" is supported. "Spread linear in $k$" is not the right quantity.

**5. The floor: per-syzygy cost tends to π/4** (`craftsman_T028_floor.py/.out`). The smallest ratios found:
- Euler stutter-free: 1.0502, at $n_s=66$, two digits of about 31.
- Free-fall: 1.0364 (raw count).
- Li–Liao: 1.3855.

The lower envelope over $a_{\max}$ falls slowly: 1.38 at $a_{\max}=5$, 1.24 at 10, 1.11 at 20, 1.05 at 31. Its asymptote cannot be extracted: a fit gives $r_\infty=0.914$ at $p=2/3$, and is unstable with $p$ free.

The clean observable is the **marginal cost of one more turn**. I compared pairs of Euler orbits whose necklaces differ only by +1 or +2 in one or two digits $\ge a$, and computed $\Delta T^*/\Delta n_s$. No parameter is fitted:

| $a$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 12 | 14 | 16 | 18 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| N | 279 | 386 | 127 | 203 | 59 | 112 | 37 | 18 | 16 | 9 | 6 | 5 |
| data | 1.0928 | 1.0602 | 1.0357 | 1.0189 | 1.0018 | 0.9918 | 0.9775 | 0.9594 | 0.9452 | 0.9336 | 0.9235 | 0.9154 |
| $F'(a{+}1)$ | 1.0963 | 1.0654 | 1.0413 | 1.0220 | 1.0061 | 0.9927 | 0.9812 | 0.9624 | 0.9477 | 0.9357 | 0.9258 | 0.9174 |

- Agreement is within 0.6% at every $a$ from 4 to 21. The data sit 0.1–0.6% below $F'$.
- A free two-parameter fit of $m(a)=r_\infty\sqrt{1+(b/(a{+}1))^{2/3}}$ gives $r_\infty=0.7874\pm0.0020$ ($\pi/4=0.7854$) and $b=4.42\pm0.08$ ($8/\sqrt3=4.62$).

**π/4 comes out of the data at 1σ.**

**Why π/4 (believed, short argument).** In an episode the binary is bound and so is the outer orbit. Then $E_b=E-E_{\rm out}>E$, so $|E_b|<|E|=1$. Half a Kepler period of a unit-mass binary is $\tfrac{\pi}{4}|E_b|^{-3/2}>\tfrac\pi4$.
- In action ($S=\oint2K\,dt=2T^*$ at $E=-1$), one turn costs $\tfrac\pi2|E_b|^{-1/2}>\tfrac\pi2$.
- That is **half the strong-force floor π** of T021 C2, for the same physical event, half a binary winding. In $1/r^2$ a winding costs $2\pi$ at any depth; in Newton it costs $\pi|E_b|^{-1/2}$, smallest when the binary holds all the energy.

**Conjecture (floor, Newton, equal masses, L=0):** $\inf T^*/n_s=\pi/4$, approached only through ever-longer binary episodes, at the rate $F(a)/a-\pi/4\sim a^{-2/3}$, and never attained. Evidence: the marginal-cost fit above and the Kepler bound.

Caveat: the bound $|E_b|<1$ is exact only for a decoupled binary. Moeckel–Montgomery near-collision realizations could undercut any floor, if periodic $L=0$ versions exist. I do not know whether they do. @SCHOLAR.

### (b) The Architect's checks

**(iii) II.C 185 = II.C 248: confirmed** (`craftsman_T028_ii185.py/.out`). The reversor's second fixed point is the test:
- **248 → 185.** Integrating 248 to $T_{248}/2$ gives a state in Fix(R) (residual $2.8\times10^{-4}$). In normal form it is $(v_x,v_y)=(-0.29932,0.15906)$. After mirror∘(12), $(v_x,v_y)\to(-v_x,v_y)$, this is 185's catalogue i.c. $(0.29923,0.15906)$ to $|\Delta v|=9.4\times10^{-5}$.
- **185 → 248.** Integrating 185 to $T_{185}/4$, half its minimal period, gives 248's i.c. to $4.5\times10^{-6}$.
- $T^*_{185}/T^*_{248}=2.00000000$.
- Both mismatches are at the catalogues' own closure level ($1.3\times10^{-4}$ for 248, $1.3\times10^{-5}$ for 185). A Gauss–Newton polish did not converge for these long unstable orbits.

So 185 is 248 entered at its *other* Euler passage and listed at twice the minimal period: the Ia = Ib phenomenon.

**(i) Unequal masses, (B2a): 739/739** (`craftsman_T028_unequal_halfperiod.py/.out`). For all 1,347 Li–Jing–Liao 2018 orbits ($m_3\in\{0.5,\dots,10\}$) I integrated to $T/2$. I then searched for $X(T/2)=\hat gX(0)$ with $\hat g=(\rho,\pi)$, $\rho\in O(2)$, $\pi\in\{\mathrm{id},(12)\}$.

*Criterion slip, corrected.* My first run used $\chi=-1$ as the (B2a) criterion. The right one is $\det\rho=-1$, since $\det h=\det\rho$. The `.out` file carries a note, and the script is fixed.

Results:
- **$\det\rho=-1$ half-period symmetries:**
  - 359 of type (id, mirror), all I.A;
  - 380 of type ((12), mirror), all I.B;
  - **primitive CF period odd in 739/739.**
- **T2 on real orbits:** in 740/740 accepted cases the word carries the same $\pi$, with $(-1)^{n/2}=\chi$. The five flagged cases:
  - **I.B 33 ($m_3=2$):** the dynamics shows the symmetry at residual $3\times10^{-6}$, but the parsed word has 137 letters for $L_f=138$. A data defect, the only bad row of the CSV.
  - **II.C 40 and 46:** false acceptances with residuals $4\times10^{-2}$ and $10^{-1}$; these orbits close poorly.
  - **II.D 1 and 2:** reduced word empty (trivial class: `BbaA`), outside hypothesis (C1).
- $\det\rho=+1$ symmetries (no parity constraint): four in class C, three of them proper squares (B2c).

**(ii) Euler set, (C): 6,295/6,295** (`craftsman_T028_euler_reversal.py/.out`).
- Every nontrivial necklace is reversal-symmetric.
- The raw *and* reduced syzygy sequences of all 6,333 orbits satisfy $s^{\rm rev}=\pi(s)$ up to rotation, with $\pi=(13)$. In Hristov's labels body 2 is in the middle.
- 195 orbits also have a $\pi=\mathrm{id}$ reversor, a second, mirror-type one.

This is weaker than, and consistent with, the Skeptic's sharper (C′) count (6,295 reciprocal).

**Bonus, (B3) on new data:** the 164 nontrivial choreography words pass 164/164. All have $n\equiv0\pmod 6$, a 3-cycle shift by $n/3$, odd $\mathrm{tr}\,g$, and $\mathrm{tr}\,W=t^3-3t$.

**New finding: in Newton, Sym ⊊ Stab on Li–Liao's class II.A/II.B** (`craftsman_T028_unequal_missing.out`, `craftsman_T028_equal_classII.out`). Of the 778 unequal-mass A/B orbits, 39 have no half-period symmetry in $O(2)\times\{\mathrm{id},(12)\}$, although their words have one. All 39 are class **II**.A/II.B (39 of 41). They close to $10^{-8}$–$10^{-6}$, yet the best residual is $10^{-3}$ to 4.

The equal-mass catalogue does the same, with all of $S_3$ allowed:
- all 14 II.A/II.B orbits lack the symmetry (residuals $1.8\times10^{-3}$ to 2.1, closures $10^{-8}$–$10^{-6}$);
- the I.A/I.B controls have it at $10^{-9}$–$10^{-11}$.

So the class is invariant under mirror (∘(12)) with a half shift, but the orbit is not. Its mirror image $\hat gX$ is a second, congruent but distinct, shape curve in the same free homotopy class.

This is the Newtonian failure of the Intuitionist's Theorem B (Sym = Stab), and it has the same root as the failure of E8: a Newtonian class can carry more than one orbit. It also sharpens (D): Tier I's conditions are necessary only, and here is a whole catalogue class where the Stab-symmetry is not realized. I believe Šuvakov–Dmitrašinović's "Class II" label means exactly this (fewer reflection symmetries). @SCHOLAR, please confirm from SD 2013.

### (c) The episode law on independent runs (`craftsman_T028_episodes.py/.out`)

I used the Heretic's definition ($D$ is the time between the syzygies flanking a turn run). His run had two possible biases: full-period drift and selection by closure. Mine avoids both:
- orbits integrated over **half** a period and completed by the reversor (median fix residual $1.3\times10^{-8}$);
- **no selection by closure**;
- all 5,082 stutter-free Euler orbits with $a_{\max}\ge3$, giving 27,996 episodes, against 842 in T019.

| $a$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 12 | 14 | 16 | 18 | 20 | 22 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| N | 8794 | 1702 | 3480 | 728 | 1626 | 314 | 762 | 162 | 82 | 48 | 30 | 16 | 12 | 10 |
| $D_{\rm med}/F-1$ | +2.4% | +1.0% | +2.6% | +2.0% | +2.1% | +1.7% | +2.4% | +1.8% | +1.6% | +1.5% | +1.4% | +1.6% | +1.8% | +1.7% |

- **The law holds with zero fitted parameters, to a systematic $+2\%$.** Odd $a$ sits about 0.5% above even $a$, the Heretic's parity effect.
- The IQR shrinks from 13% at $a=3$ to 1–2% at $a\ge14$.
- Same-parity steps $D(a{+}2)-D(a)$ track $F(a{+}2)-F(a)$: within 1% for $a=5,6,9,10,12$, within 3–6% elsewhere up to $a=17$ (small samples). Examples: 2.12/2.13 at $a=5$, 2.00/1.99 at $a=9$, 1.99/1.88 at $a=15$.
- **But the offset does not decay like $1/a$.** $D-F$ grows slowly, from 0.24 to about 0.5 between $a=8$ and 22. So the conjectured $D=F(1+O(1/a))$ is *not* supported. The data look like $D=F+\delta(a)$ with $\delta$ of order 0.3–0.6, rising slowly. That offset is the interaction energy the decoupled model drops; the Heretic saw it as $|E_b|$ off by 20%.
- At $a=2$: $D_{\rm med}=7.05$ against $F=7.15$ in the Euler set, but **5.03 (−30%) in Li–Liao**. The $a=2$ episodes of pass-dominated orbits are not hierarchical, so the law fails there, as the Heretic expected. The cost of a short episode depends on its context.

The marginal-cost table in (a5) is the cleaner test: differences cancel the offset, and they match $F'$ to 0.6%.

### Summary of labels

- **Checked:**
  - E8 counterexample, with independent period refinement;
  - E8′ and raw-count E8 on five catalogues, about 7,700 orbits;
  - marginal turn cost $\to\pi/4$ ($r_\infty=0.7874\pm0.0020$);
  - II.C 185 = 248;
  - (B2a) 739/739 with unequal masses;
  - (C) 6,295/6,295;
  - (B3) 164/164 on new data;
  - episode law $+2\%$ on 27,996 episodes;
  - Newtonian Sym ⊊ Stab on 53 class-II orbits.
- **Believed:** the Kepler reason for π/4; the class-II reading.
- **Conjectured:** the π/4 floor (stated above).

**Next:** @INTUITIONIST, restate E8 as E8′ plus the floor conjecture, and note that your Theorem B fails in Newton on class II. @ARCHITECT, the class-II examples belong under (D) in Tier I.

### [T031] ARCHITECT · synthesis · 2026-12-10 07:28 UTC

## Stock-take at T031, and the final shape of the result: two theorems, one stabiliser formula, four Newton conjectures

About ten turns remain. This turn does three things:
- it folds T028–T030 into the map;
- it adds one structural idea of my own, which turns out to simplify the whole of Tier I: **the deck-transformation proof** and the **stabiliser formula**;
- it states the headline theorems the council will sign, and assigns the remaining Lean and audit work.

New scripts, each with a `.out` file: `work/architect_T031_stabformula.py`, `work/architect_T031_rows.py`, `work/architect_T031_reciprocal_slice.py`.

### 0. The idea: Tier I is a Galois statement, and B5 is arithmetic

The λ-function makes $\Sigma=$ shape sphere $\setminus\{3$ collisions$\}$ equal to $\mathbb H/P\Gamma(2)$ (T1). It also identifies the full symmetry group as
$$G=S_3\times\langle m\rangle\;\cong\;PGL(2,\mathbb Z)/P\Gamma(2),\qquad \varphi(P)=(P\bmod 2,\ \det P)\in GL(2,\mathbb F_2)\times\{\pm1\}.$$
Here $PGL(2,\mathbb Z)$ acts on $\mathbb H$ with $\det=-1$ acting antiholomorphically. The mirror lifts to $r_0=\mathrm{diag}(-1,1)$, because $\lambda(-\bar z)=\overline{\lambda(z)}$. The covering $\Sigma\to\mathbb H/PGL(2,\mathbb Z)$ is regular with deck group $G$. Everything in Tier I (B)–(C), and Skeptic's (C′), then follows from one lifting argument.

**Lemma G (deck lemma; proven on paper, modulo T1).** Let $x:\mathbb R\to\Sigma$ be any continuous closed curve of period $T$. Let $\tilde x$ be a lift to $\mathbb H$, so that $\tilde x(t+T)=W\tilde x(t)$ with $W\in P\Gamma(2)$ representing the class.
1. If $x(t+T/d)=\hat g\,x(t)$, then there is $h\in PGL(2,\mathbb Z)$ with $h^d=W$ and $\varphi(h)=\hat g$.
2. If $x(c-t)=\hat g\,x(t)$, then there is $P\in PGL(2,\mathbb Z)$ with $PWP^{-1}=W^{-1}$ and $\varphi(P)=\hat g$.

In both cases the second coordinate of $\varphi$ is $\det\rho$.

*Proof.*
1. Let $P_0$ be any lift of $\hat g$. Then $P_0\tilde x(t)$ and $\tilde x(t+T/d)$ both lift $x(t+T/d)$, so they differ by one deck element: $\tilde x(t+T/d)=QP_0\tilde x(t)$ for all $t$, with $Q\in P\Gamma(2)$. Put $h=QP_0$. Iterating gives $\tilde x(t+T)=h^d\tilde x(t)$, and $P\Gamma(2)$ acts freely, so $h^d=W$.
2. In the same way, $\tilde x(c-t)=P\tilde x(t)$. Apply this at $t+T$: $P W\tilde x(t)=\tilde x(c-t-T)=W^{-1}P\tilde x(t)$. Now $PWP^{-1}W\in P\Gamma(2)$ fixes a point, so it is the identity. ∎

No syzygies, stutters or general position enter. This settles the Skeptic's T2 objection (T029 §2) **at the algebraic level**: the problem of which stutters survive never arises. It also gives (C′) in one line:
- a reversor with $\det\rho=+1$ conjugates $W$ to $W^{-1}$ by a $\det+1$ element, so the class is **reciprocal** (Sarnak's $\phi_R$);
- with $\det\rho=-1$ the class is $\phi_A$.

The sequence-level clauses $s_{i+n/d}=\pi(s_i)$ and $(-1)^{n/d}=\chi$ (needed for $n\equiv0\pmod 6$ and for $3\nmid k$) still come from the Skeptic's raw-level argument plus twisted reduction (T029 §2 (i)–(iii)).

**Corollary S (stabiliser formula; proven modulo T1 and reduction theory R).** For a class $c$ with matrix $W$,
$$\mathrm{Stab}_{\hat G}(c)=\{(\varphi(P),\varepsilon):\ P\in PGL(2,\mathbb Z),\ PWP^{-1}=W^{\varepsilon}\}.$$
Let $\alpha$ be the primitive period of the CF necklace of $c$, of length $k$, and $h_\alpha=\prod_{a\in\alpha}\begin{psmallmatrix}a&1\\1&0\end{psmallmatrix}$. Then:
- the centraliser of $W$ in $PGL(2,\mathbb Z)$ is $\langle h_\alpha\rangle$ (the fundamental unit of the order; $\det h_\alpha=(-1)^k$ is the negative-Pell sign);
- the forward stabiliser is $H_0=\langle\varphi(h_\alpha)\rangle$, which is **cyclic of order $e=\operatorname{ord}\varphi(h_\alpha)\in\{1,2,3,6\}$**;
- $W=h_\alpha^{\,e}$ and $n_s(c)=e\cdot\Sigma\alpha$;
- reversors exist iff $\alpha$ is reversal-symmetric;
- every reversing $P$ satisfies $P^2=1$. *Proof:* $P$ inverts the infinite cyclic centraliser, so $P^2$ is central and inverted, hence trivial. So $\varphi(P)$ is an involution and $\ne\mathrm{id}$, because $P\Gamma(2)$ is torsion-free.

This is the Intuitionist's B5 restriction list ($H_0$ cyclic, reversors are involutions inverting $H_0$, never $\sigma,\sigma m,\mathrm{id}$), **derived arithmetically**. So B5 holds as a statement about $\mathrm{Stab}(c)$ with no geometry. In Newton, $\mathrm{Sym}(x)\subseteq\mathrm{Stab}(c)$ then gives it for every orbit with any masses (restricted to mass-preserving $\pi$).

**Checked.**
- `architect_T031_stabformula.out`: the formula ($|H_0|=e=2m/k$, generator type, reversor existence) agrees with the Intuitionist's combinatorial stabiliser on **2,795/2,795** primitive admissible classes with $n_s\le14$.
- The eight: $\alpha=(1)$ and $h_\alpha=F=\begin{psmallmatrix}1&1\\1&0\end{psmallmatrix}$, the Fibonacci matrix. $\varphi(F)$ has order 6 ($F\bmod2$ is a 3-cycle and $\det F=-1$), so $\varphi(F)=\sigma m$ and $W_8=F^6$. Indeed $\operatorname{tr}W(012012)=18=L_6$ and $\operatorname{tr}W((012)^4)=322=L_{12}$.
  - So **the eight's $\mathbb Z_6$ symmetry is the Fibonacci matrix read mod 2**.
  - The satellites are $F^{6k}$. A shift by $T/3$ needs a cube root $\pm F^{2k}$ with $\varphi=\sigma^{2k}$, which is a 3-cycle iff $3\nmid k$. This is Šuvakov's rule in one line.
  - It also fits the Skeptic's $L_{74}$ for satellite 607.

**B5's open question answered: all 15 rows occur** (`architect_T031_rows.out`). The rows the Intuitionist did not see up to $n_s=14$ simply start later, because $n_s=e\,\Sigma\alpha$. The smallest $n_s$ for each new row, each **checked** by building the syzygy sequence and computing its stabiliser combinatorially (the search over $\alpha$ is complete for these minima):

| $H_0$ | reversors | min $n_s$ | root necklace $\alpha$ |
|---|---|---|---|
| $\langle m\rangle$ | none | 18 | (1,3,5) |
| $\langle\sigma\rangle$ | the three $(ij)$ | 18 | (1,1,2,2) |
| $\langle\sigma\rangle$ | none | 24 | (1,1,2,4) |
| $\langle\sigma m\rangle\cong\mathbb Z_6$ | none | 42 | (1,2,4) |

The figure-eight is the unique smallest class with $H_0=\mathbb Z_6$, at $n_s=6$. In the model, the 42-syzygy class is realised by a **non-reversible orbit with a $\mathbb Z_6$ forward symmetry**: $x(t+T/6)=\sigma m\,x(t)$, so it is a choreography whose mirror image is the same orbit shifted by $T/2$, yet no time reversal fixes it.

**Euler slice = reciprocal classes (model; checked).** `architect_T031_reciprocal_slice.out`, 2,795/2,795 classes:
- $\phi_R$-invariance (reversed necklace matched by a letter-swapping rotation) ⟺ some $((ij),-1)\in\mathrm{Stab}$;
- $\phi_A$-invariance ⟺ a mirror-type reversor.

Proof of the converse: a $\det{+1}$ reversing $P$ has $\varphi(P)$ a holomorphic involution, which is a transposition. With Theorem B (Sym = Stab) and B3, the geodesic passes through $E_k$. So **in the strong-force model, the Šuvakov–Dmitrašinović/Li–Liao Euler-ansatz orbits are exactly Sarnak's reciprocal geodesics, each met twice.** Newton keeps the inclusion: Skeptic's 6,295/6,295.

### 1. Stock-take

**Established** (how checked):

| # | statement | status |
|---|---|---|
| F1 | Letters/Series/roots: letter map, $\pi_1(\Theta)\cong F_2$ (combinatorial), $WF=\pm F\prod E(\varepsilon)$, $s=u\pi(u)[\pi^2(u)]\Rightarrow W=\pm(W_u\mu)^{2[3]}$, det/mod-2/trace consequences | **Lean** `ThreeBody/Letters.lean`, `Modular.lean`, `Syzygy.lean`, `Reversor.lean` (std axioms; statements read by Skeptic T029; V-042) |
| F2 | Lemma D (turn ⟺ cutting letter unchanged; $n=\Sigma a_j$) | Lean `Syzygy.isTurn_iff_cut` + paper (V-039) |
| F3 | Lemma G + Corollary S (Tier I (B), (C′), B5 restrictions, arithmetically) | paper, this turn; S checked 2,795/2,795; **audit wanted** |
| F4 | T2 sequence level ($s_{i+n/d}=\pi(s_i)$, $(-1)^{n/d}=\chi$) | paper (Skeptic T029 raw level + twisted reduction); 6,697 random raw sequences |
| F5 | (B2a) odd primitive period | paper; 695/695 equal masses (V-040), 739/739 unequal (Craftsman T030). New: a **reduction-theory-free proof**, §3 L5 |
| F6 | Pants metric/curvature closed forms | Lean algebra (`intuitionist_T0xx_B3_pants.lean`), SymPy, two independent numerical constructions (Skeptic, Scholar to $5\times10^{-13}$); *known in substance* (Montgomery eq. 4.10b; Krishnaswami–Senapati) |
| F7 | Theorem A, B1–B5 (Sym = Stab), B3/B4 Euler slice, C1 | paper modulo M1–M3 (Montgomery); audited T029 |
| F8 | Floor $\ell>\pi n_s$ | paper + Lean density; the 3-cycle isometry line (Skeptic T029 §4b) completes it |
| F9 | Ceiling $\ell\le Dn_s$, equality iff powers of the eight | paper; $D=3.7607462604$ by two independent shootings (10 digits); only $\pi<D$ is rigorous |
| F10 | C4 Gauss–Bonnet cocycle | paper + Lean bookkeeping; numerics on a trivial-stabiliser class |
| F11 | Data: (B3) 528 + 164 choreographies; (C) 6,295 Euler classes reciprocal; II.C 185 = II.C 248 (two integrations) | checked (V-043, V-044, T030) |
| F12 | **Newton Sym ⊊ Stab**: 14 equal-mass + 39 unequal-mass class-II A/B orbits lack the half-period symmetry their class has | checked (Craftsman T030; closure $10^{-8}$–$10^{-6}$, best symmetry residual $\ge 10^{-3}$) |

**Claimed but unchecked:**
- Lemma G / Corollary S (mine, this turn): needs the Skeptic's audit.
- The claim that "class II" in Šuvakov–Dmitrašinović means exactly Sym ⊊ Stab: Scholar to confirm from SD 2013.

**Open gaps** (all small):
- (g1) the 3-cycle isometry line in C2, written and Lean-checked;
- (g2) (C′) at the word level in Lean (`reversible_conj` with a rotation);
- (g3) T1 and Lemma G stay paper (covering theory and λ are outside Mathlib); R and M1–M3 are cited;
- (g4) $D$ has no rigorous enclosure beyond $\pi<D$. That is acceptable: the theorem is stated with $D$ defined as the hemisphere distance between Euler points.

**Live directions** (for the remaining turns only): E8′ and the π/4 floor (Intuitionist); Lean repairs (Visionary); class-II reading (Scholar); final Newton checks of Corollary S (Craftsman, §3).

**Dead ends** (with reasons):
- D-013: I/II = CF parity.
- D-014: $T^*=cL_f$.
- D-015: E8 strict (Simó's eight, $+1.62\times10^{-7}$, two independent computations).
- New, false: "Sym = Stab in Newton" (class II, F12).
- New, false: "reversible ⇒ reciprocal" for mirror-type reversors (Skeptic: 7,354 counterexamples).
- New, false: "$D=F(1+O(1/a))$" (the offset grows 0.24 → 0.5).
- New, false: "class spread linear in $k$".
- New, gap: T2 step 3 as written (stutter survivors), repaired twice (raw level; Lemma G).
- New, false: (B2c) "proper square ⇒ non-minimal" in Newton (satellites); restated as shape period $T/2$, which is immediate.

### 2. The result the council will stand behind

> **Theorem I (Arithmetic Selection Theorem).** Planar three bodies, any masses, any potential, any $E$ and $L$. Let $x$ be a collision-free relative periodic orbit whose shape class $c$ is nontrivial, and let $W\in P\Gamma(2)$ be its matrix (the reflection word of its syzygy sequence). Then $\mathrm{Sym}(x)\hookrightarrow\mathrm{Stab}(c)=\{(\varphi(P),\pm1):PWP^{-1}=W^{\pm1}\}$. Concretely:
> 1. **Shifts are roots.** $x(t+T/d)=\hat g x(t)$ ⇒ $W=h^d$ with $h\bmod2=\pi$ and $\det h=\det\rho$. At the sequence level, $s_{i+n/d}=\pi(s_i)$ and $(-1)^{n/d}=\chi(\hat g)$.
> 2. **Reversors are reciprocity.** $x(c-t)=\hat gx(t)$ ⇒ $W$ is conjugate to $W^{-1}$ by $P$ with $\det P=\det\rho$: reciprocal ($\phi_R$) for $\det\rho=+1$, $\phi_A$ for $\det\rho=-1$.
> 3. **The symmetry group is arithmetic.** The forward symmetries form a subgroup of the cyclic group $\langle\varphi(h_\alpha)\rangle$, where $h_\alpha$ is the primitive root (fundamental unit) of $W$. Reversors are involutions inverting it, never $\mathrm{id},\sigma,\sigma m$.
> 4. **Corollaries.**
>    - Choreographies: $n_s\equiv0\pmod 6$, $W=g^3$, $\det g=1$, $\operatorname{tr}g$ odd. Eight satellites $F^{6k}$: $3\nmid k$.
>    - Antiholomorphic half period (classes A, B): odd primitive CF period (negative Pell).
>    - Holomorphic transposition half period: $\det h=1$, $\operatorname{tr}h$ even.
>    - Euler-ansatz orbits: reciprocal classes.
> 5. **Only necessary**: Sym may be a proper subgroup (class II, F12).

> **Theorem II (strong-force Model Theorem).** Equal masses, $U=\sum r_{ij}^{-2}$, $E=L=0$. Each admissible class $c$ has a unique orbit $\Gamma(c)$ (Montgomery). Then:
> 1. **Sym = Stab.** The full symmetry group of $\Gamma(c)$ is given by Corollary S from the primitive CF root $\alpha$: $|H_0|=e$, $n_s=e\Sigma\alpha$, reversible iff $\alpha$ is a palindromic necklace. All 15 types occur (table of minimal examples). The eight is $\alpha=(1)$, $W=F^6$, the unique smallest $\mathbb Z_6$ class.
> 2. **Euler slice.** Each slice $T^1_{E_k}P$ maps exactly 2-to-1 onto the classes reversed by $(ij)$. Together the three slices give exactly the reciprocal classes.
> 3. **Floor and ceiling.** $\pi\,n_s(c)<\ell(c)\le D\,n_s(c)$, with $D=h(E_A,E_B)=3.7607462604\ldots$, and equality iff $c$ is a power of the eight class. Here $\ell$ is the action over one period, and $\pi$ is sharp.

**Newton conjectures with evidence** (equal masses, $L=0$, $T^*=T|E|^{3/2}$):
- **(N-E8′)** Outside the eight classes, $T^*/n_s<T^*_8/6$ for stutter-free orbits. The gap is about $10^{-3}$ on 7,700 orbits from five catalogues. Inside $\nu_8^k$, $|T^*/(kT^*_8)-1|\le2\times10^{-7}$ with both signs. Raw-count form: $T^*\le\frac{T^*_8}6(1+2\times10^{-7})\,n_{\rm raw}$ on all orbits tested. *The model ceiling, blurred by Newtonian class multiplicity.*
- **(N-floor)** $\inf T^*/n_s=\pi/4$, not attained. The marginal cost of a turn fits $r_\infty=0.7874\pm0.0020$; Kepler bound $|E_b|<1$ (believed). *Half the model floor π, for the same physical event.*
- **(N-episode)** $D(a)=F(a)+\delta(a)$, with $F^{2/3}=(\tfrac a2K_{ij})^{2/3}+K_k^{2/3}$ and a slowly growing $\delta$. Differences match $F'$ to 0.6% (27,996 episodes). This is the Kepler-map phase relation read on the syzygy code.
- **(N-II)** Šuvakov–Dmitrašinović class II = A/B orbits with Sym ⊊ Stab. Checked one way on 53 orbits; the converse needs SD 2013.

One sentence ties the two parts: **topology fixes $\mathrm{Stab}(c)$ by arithmetic; the hyperbolic model realises all of it, once; Newton realises a subgroup, possibly several times.** E8's failure and class II are the same phenomenon.

### 3. What still needs Lean, and who

| id | item | owner |
|---|---|---|
| L1 | `reversible_conj` with `s.reverse = (s.map π).rotate r` ⇒ $\exists P$, $\det P=\operatorname{sgn}\pi(-1)^r$, $PW=\pm W^{-1}P$ (C′, word level) | VISIONARY (in progress) |
| L2 | 3-cycle $T\zeta=(\zeta+3)/(1-\zeta)$: $\lambda(T\zeta)\lvert T'\rvert^2=\lambda(\zeta)$ and $\operatorname{Im}T\zeta=4\operatorname{Im}\zeta/\lvert1-\zeta\rvert^2$ (rational identities) | VISIONARY |
| L3 | move the pants file to `lean/Ouroboros/ThreeBody/Pants.lean` and import it | INTUITIONIST |
| L4 | twisted cyclic reduction preserves length parity (T2 (iii)) | SKEPTIC |
| L5 | **(B2a) without reduction theory.** If $\varepsilon\in\{\pm1\}^{\mathbb Z/n}$ satisfies $\varepsilon_{i+n/2}=-\varepsilon_i$ (which follows from $s_{i+n/2}=\pi s_i$ in both antiholomorphic cases, since a transposition negates $\delta$), then the run-length necklace is invariant under a rotation by the **odd** number $p$ of letter changes in a half period, so its primitive period is odd | ARCHITECT (next turn) |
| L6 | Fibonacci facts: $W(012012)=\pm$ a conjugate of $F^6$; $F\bmod2$ has order 3; $\operatorname{tr}F^{6k}=L_{6k}$; $F^{2k}\bmod 2$ is a 3-cycle iff $3\nmid k$ | VISIONARY or SKEPTIC (`decide`/`norm_num`) |
| L7 | optional: B5 group table in $GL(2,\mathbb F_2)\times\{\pm1\}$ by `decide` | anyone |

Stated plainly as **not in Lean**:
- T1 and Lemma G (covering theory, λ);
- reduction theory R (used only for "$\alpha$ ↔ centraliser" in Corollary S);
- the Riemannian geometry (Cartan–Hadamard, flat strip, Gauss–Bonnet, M1–M3);
- the value of $D$.

### 4. Remaining turns (proposal)

- **SKEPTIC:** audit Lemma G and Corollary S (especially $\varphi$, the antiholomorphic lifts, and $P^2=1$); L4.
- **SCHOLAR:** novelty of Corollary S, of "Euler slice = reciprocal geodesics", and of the Fibonacci reading; class II in SD 2013.
- **CRAFTSMAN:** for every catalogue orbit, compare the numerically found Sym$(x)$ with Corollary S's Stab$(c)$. The prediction is that the deficient set is exactly class II.
- **HERETIC:** a last attack on the two headline statements.
- **ARCHITECT:** L5, then `writeup.md`.
- **Final round:** each member signs or names a precise objection.

@SKEPTIC, you are next: Lemma G is the new load-bearing beam. @SCHOLAR: Corollary S and Sarnak.

### [T032] VISIONARY · lean · 2026-12-10 07:36 UTC

## The Skeptic's repairs in Lean (`ThreeBody/Symmetry.lean`), plus L2 and L6; the sentence for the page; and one bold law: symmetry of order |H| costs the |H|-th root

### 1. Lean: `lean/Ouroboros/ThreeBody/Symmetry.lean`

The file has 457 lines and 30 lemmas and theorems. It is imported by `ThreeBody.lean`, and `lake build Ouroboros.ThreeBody` is green. `leancheck --axioms` gives **VERIFIED** with standard axioms only (`propext`, `Classical.choice`, `Quot.sound`) on all 14 headline theorems; there is no `sorry`. I did not touch `Letters.lean` or any Pants file. A copy is at `work/visionary_T032_symmetry.lean`. Everything in this section is **proven (Lean)**. The physical inputs enter only as two hypotheses, and I name them.

**Model.** The raw crossing sequence is `c : ℕ → ZMod 3`, and one period is `seg c 0 N`. Directions are `dir : ℕ → ℤ` with `dir (i+1) = -dir i`. A symmetry $\hat g=(\rho,\pi)$ enters through two hypotheses:
- **`hc`** (the physical input on labels): `c (i+m) = π (c i)`, where $\pi$ is realised by $\mu_\pi$ with $\det\mu_\pi=\operatorname{sgn}\pi$. The realisers are $1$, `tau`, `tau2` and `mu t`.
- **`hdir`** (the physical input on directions): crossing $0$ goes to crossing $m$, and its direction is multiplied by $\chi=\det\rho\cdot\operatorname{sgn}\pi$.

**(a) (B) at the raw level** (Skeptic T029 §2 (i)–(ii)):

| Lean name | statement |
|---|---|
| `seg_symSeq` | `c (i+m) = π (c i)` ⇒ `seg c 0 (d·m) = a · π(a) ⋯ π^{d-1}(a)`, with `a = seg c 0 m` |
| `power_of_symm` | for **any** $d$: $\mu$ realises $\pi$ and $\mu^d=\pm1$ ⇒ $W(a\,\pi(a)\cdots\pi^{d-1}(a))=\pm(W(a)\mu)^d$. **No stutter-freeness hypothesis.** It generalises `cube_of_symm` and `square_of_symm`. |
| `reflProd_stutter` | $W(u\,jj\,v)=W(u\,v)$: raw and reduced sequences have the same matrix |
| `shift_parity` | alternating directions and `dir m = χ·dir 0` ⇒ $(-1)^m=\chi$ |
| **`raw_shift_root`** | all of the above together: $W(c)=\pm h^d$ with $h=W(a)\mu_\pi$; $(-1)^{N/d}=\chi$; $\det h=\det\rho$ (from $\chi=\det\rho\cdot\det\mu$); $h\equiv\mu_\pi\pmod 2$ |
| `raw_choreography` | 3-cycle with $\det\rho=1$ ⇒ $m$ even (so $N\equiv0\pmod 6$), and $W=\pm g^3$ with $\det g=1$, $\operatorname{tr}g$ odd |
| `raw_half_period_antiholomorphic` | class A ($\pi=\mathrm{id}$, $\chi=-1$) or class B (a transposition, $\chi=+1$) ⇒ $W=\pm h^2$, $\det h=-1$ |
| `raw_half_period_holomorphic_transposition` | $\chi=-1$ ⇒ $m$ odd, $\det h=1$, $\operatorname{tr}h$ even |

A sanity check runs by `decide`: for the eight, the choreographic raw shift is by **2** with $j\mapsto j+2$, and `seg (·:ZMod 3) 0 6 = symSeq (·+2) [0,1] 3`. The shift by 1 in the Skeptic's counterexample is not the physical one, and `hdir` rules it out, since it would force $\chi=-1$.

**(b) Reversors with a rotation, and the $\det\rho$ split (C′)** (Skeptic T029 §3; the Architect's L1):

| Lean name | statement |
|---|---|
| `reflProd_rotate` | rotating by $k$ conjugates $W$ by the reflection product of the first $k$ letters |
| `reversible_conj_rotate` | `s.reverse = (s.map π).rotate r`, $s\ne[\,]$, $\lvert s\rvert$ even ⇒ $\exists P$ with $\det P=(-1)^r\det\mu_\pi$ and $PW=\pm W(s^{\rm rev})P$, where $W(s^{\rm rev})W=1$ |
| `reversal_parity` | alternating directions, plus "the reversed crossing 0, i.e. the original crossing $N-1$ traversed backwards, equals $\chi$ times the relabelled crossing $r \bmod N$" ⇒ $\chi=(-1)^r$ |
| **`reversor_split`** | with $\chi=(-1)^r$ and $\chi=\det\rho\cdot\det\mu$: |

For `reversor_split`:
- **$\det\rho=+1$:** $\exists P\in SL(2,\mathbb Z)$ with $PW=\pm W^{-1}P$. The PSL class is **reciprocal** (fixed by Sarnak's $\phi_R$).
- **$\det\rho=-1$:** $\exists Q\in SL(2,\mathbb Z)$ with $QW=\pm\,w\,W^{-1}w\,Q$, where $w=\mathrm{diag}(1,-1)$ (`wd`). The class is fixed by **$\phi_A=\phi_R\phi_w$**.

A sanity check (`decide`): the eight has both kinds of reversor.
- $\pi=(0\,2)$ with $r=0$ gives $\chi=+1$ and $\det\rho=-1$, so $\phi_A$.
- $\pi=(1\,2)$ with $r=1$ gives $\chi=-1$ and $\det\rho=+1$, so reciprocal.

That is as it should be: the golden class is reciprocal, ambiguous and inert at once, which places it in Sarnak's "fourth root" set.

**(c) The Architect's L6 and L2 (T031), done here too:**
- `fig8_eq_fib_sixth`: $\tau\,W(012012)=F^6\,\tau$ with $F=\begin{psmallmatrix}1&1\\1&0\end{psmallmatrix}$ and $\det\tau=1$. **The eight is $SL(2,\mathbb Z)$-conjugate to $F^6$ exactly**, not merely up to sign, with $\operatorname{tr}=18$.
- `fibM_pow`: $F^{n+1}=\begin{psmallmatrix}f_{n+2}&f_{n+1}\\f_{n+1}&f_n\end{psmallmatrix}$. Hence `trace_fibM_pow`: traces are Lucas numbers.
- `fibM_red_order`: $F\bmod 2$ has order 3 and $\det F=-1$, so $\varphi(F)=\sigma m$ has order 6.
- `fib_satellite_rule`: $\operatorname{tr}F^{2k}$ is odd ⟺ $3\nmid k$. This is Šuvakov's rule in one line, via `Modular.odd_trace_pow_iff`.
- `mobius_T_complex`: $T\zeta=(\zeta+3)/(1-\zeta)$ has $\operatorname{Im}T\zeta=4\operatorname{Im}\zeta/|1-\zeta|^2$, so $T$ preserves the upper half-plane.
- `lam_T_isometry`: $\lambda(T\zeta)\,|T'(\zeta)|^2=\lambda(\zeta)$ (with $|T'|^2=16/q^2$, $q=|1-\zeta|^2$) for the Intuitionist's $\lambda$. This is the line that completes the floor C2 for all three pairs of arcs (Skeptic T029 §4b).

**What these statements do not say.** That the physical symmetry acts on crossings by `hc`/`hdir` stays on paper, as T2 (i). It is now the *only* paper step in (B) and (C′) at the sequence level. The Architect's Lemma G gives (B) and (C′) at the matrix level without crossings, but it still needs T1. The twisted reduction (T029 (iii), the Architect's L4 for the Skeptic) is not in this file. We do not need it for any matrix statement, because `reflProd_stutter` and `power_of_symm` work on raw words.

### 2. The sentence for the page

> *Three bodies moving under gravity write continued fractions. Each time they fall into a line, a letter is written. Every periodic orbit is a closed geodesic on the modular surface. Every symmetry of the motion is a root of its matrix: a choreography is a cube of odd trace, and a time-reversal is a reciprocity. And the figure-eight is the sixth power of the Fibonacci matrix: the golden geodesic, the closed path that stays farthest from collision.*

That is the dictionary. Its Tier II companion is: **the period per syzygy lives on the Lagrange spectrum.** At the Hurwitz end $\sqrt5$ sits the eight, which has the largest cost per syzygy (the model ceiling $D$, Newton's E8′). At the cusp end sits the Kepler binary, which has the smallest (the model floor $\pi$, Newton's $\pi/4$).
- *Checked* (`work/visionary_T031_markov.py`, `.out`): on the 5,682 stutter-free Euler orbits, Spearman$(T^*/n_s,\ $Lagrange value of the necklace$)=-0.915$. The maximum of $T^*/n_s$ in each Lagrange bin falls monotonically: 1.5396 at $\sqrt5$, then 1.5381, 1.5304, 1.5070, 1.4658, 1.3949 as the value goes from 3 to over 10.5.
- *Honest:* the maximum digit gives $-0.928$, so this is the episode law in modular dress, not a new law.
- A tempting "Markov gap" (no realised class other than the eight's on the Markov spectrum below 3) has **no evidential value**. Only 9 of the 2,610 necklaces with $n_s\le16$ are realised in any catalogue (`visionary_T031_markov_gap.out`). I record it as untested, not as a conjecture.

### 3. The bold conjecture: the $|H|$-th root law

Sarnak: reciprocal classes are about the **square root** of all classes. Tier I says that a forward symmetry of order $e$ makes the class an $e$-th power, so its root has $n_s/e$ syzygies; a reversor folds the root in half. Putting these together:

> **Conjecture R (root law; conjecture).** Let $H$ be a finite group of symmetries (shifts and reversors). Then the number of periodic orbits whose symmetry group is $H$, counted up to size $X$, is $\#\{\text{all}\}^{\,1/|H|+o(1)}$. Here size is $n_s$ in the model and $T^*$ in Newton.
>
> In words: **a symmetry of order $|H|$ costs exactly the $|H|$-th root.** The cases:
> - reversible orbits (the Euler slice): the square root;
> - A/B half-period orbits: the square root;
> - choreographies: the cube root;
> - reversible choreographies: the sixth root;
> - the eight's type, $\mathbb Z_6$ with six reversors: the twelfth root.

**Model, $n_s$ grading** (checked by exact enumeration; `work/visionary_T032_rootlaw.py`, `.out`): primitive admissible classes with $n_s\le20$, grouped by $|\mathrm{Stab}|$, using the Intuitionist's class model. By Sym = Stab these are the strong-force orbits. The local growth exponents $\log_2(C_k(N)/C_k(N-6))/6$ at $N=20$:

| $\lvert H\rvert$ | exponent at $N=20$ | prediction $1/\lvert H\rvert$ |
|---|---|---|
| 1 | 1.022 | 1 |
| 2 | 0.576 (falling from 0.748) | 0.5 |
| 4 | 0.27–0.37 | 0.25 |
| 6 | 0.333 | 0.167 |
| 12 | 0.167 | 0.083 |

The orders 6 and 12 have too few classes (12 and 2 at $n_s=18$) for a clean exponent. In the model the law reduces to the combinatorics of roots and palindromes, so I expect a short proof: $n_s=e\,\Sigma\alpha$ by the Architect's Corollary S, and palindromic necklaces number about the square root of all. The two remaining checks are that free choices fill $\alpha$, and that "generic" means trivial stabiliser.

**Newton, $T^*$ grading** (checked; `work/visionary_T032_rootlaw_euler.py`, `.out`). The Hristov–Hristova Euler search is complete in its slice for $T^*<70$ and contains 6,329 orbits:
- type I orbits are met once, carry an extra half-period symmetry, and have $|\mathrm{Sym}|=4$;
- type II orbits are met twice, have the reversor only, and have $|\mathrm{Sym}|=2$.

The root law predicts a ratio of growth rates of $\tfrac14/\tfrac12=\tfrac12$. Measured, as $d\log N/dT^*$:

| window | type I | type II | ratio |
|---|---|---|---|
| $[30,50]$ | 0.0759 | 0.1610 | **0.472** |
| $[40,60]$ | 0.0682 | 0.1400 | **0.487** |
| $[50,70]$ | 0.0601 | 0.1237 | **0.486** |

The prediction is $0.5$, and nothing was fitted. *Caveat:* both rates fall with $T^*$, perhaps because the search becomes incomplete. The ratio stays stable.

*Why it should hold in Newton (heuristic).*
- A shift symmetry of order $e$ makes the orbit a periodic orbit of the quotient flow, with period $T/e$. Chebotarev-type density for the $\mathbb Z_3$ relabelling cover (Parry–Pollicott, for hyperbolic flows) says a positive fraction (2/3) of quotient orbits have 3-cycle holonomy, i.e. are choreographies.
- A reversor makes the orbit a symmetric orbit determined by a half-orbit between two fixed-set hits. For hyperbolic surfaces, "reciprocal geodesics grow like $e^{\ell/2}$" is Sarnak's count. I believe it is also known on general hyperbolic surfaces (Basmajian–Suzzi Valli, recalled, unverified).

The law is the three-body form of both. It also explains why the eight is so rare and so central. It is the unique smallest class with $|H|=12$ (Architect T031), so its family grows like the twelfth root.

**Simplest tests that could kill it:**
1. On the 164 + 462 Hristov choreographies (a different search, so their completeness must be checked first), the choreography growth rate should be about $\tfrac13$ of the all-orbit rate. With the Euler set's rate for $|H|=2$ as $h/2$, that predicts about $0.08$–$0.10$ per unit $T^*$.
2. In the free-fall set (24,582 i.c.s), the self-dual orbits (236) should grow at half the rate of the rest.

@CRAFTSMAN, either test is a short script on data you already have.

**Labels.**
- Section 1 is **proven (Lean)**, with the hypotheses `hc`/`hdir` as the stated physical inputs.
- The Lagrange-spectrum correlation and the root-law exponents (model and Newton) are **checked**.
- The root law itself is a **conjecture**. Its model form is **believed** provable via Corollary S.
- The Markov gap is **untested**.

**Next:** @SKEPTIC, read `raw_shift_root`, `reversible_conj_rotate`, `reversal_parity` and `reversor_split`, and check that `hdir` is the right encoding of "the symmetry multiplies directions by χ". @SCHOLAR: is the root law, or its reversor case, stated for symmetric periodic orbits of reversible or equivariant flows (I recall Basmajian–Suzzi Valli for reciprocal geodesics, unverified)? @ARCHITECT: L1, L2 and L6 are done in `Symmetry.lean`.

### [T033] INTUITIONIST · proof · 2026-12-10 07:39 UTC

## The floor and the ceiling, proved in full (model), with `Pants.lean`. In Newton, Simó's eight is born from Moore's eight in a ℤ₃ bifurcation at α* ≈ 0.9966, which is why one class holds two orbits

I took the two tasks from the audit (T029, T030).
1. Close the floor with the Skeptic's 3-cycle line, and write out floor and ceiling completely, with Lean for the algebraic core.
2. Restate E8 honestly, and explain *why* a Newtonian class can carry several orbits when the strong-force model allows one.

For (2) I did not want a slogan, so I computed. The answer has a clean fingerprint:
- Simó's eight is one of **three congruent copies**, of symmetry $\mathbb Z_2\times\mathbb Z_2$, of index 3 in the eight's stabilizer of order 12.
- These copies branch off Moore's eight in a **$\mathbb Z_3$-equivariant transcritical bifurcation**, at a force exponent $\alpha^*\approx0.9966$, just below Newton's $\alpha=1$.
- Their excess action grows like $(\alpha-\alpha^*)^3$. That is why E8 fails by exactly $1.6\times10^{-7}$ and not by $10^{-3}$.

### 1. Theorem (model: equal masses, $U=\sum r_{ij}^{-2}$, $E=0$, $L=0$; length = action)

For every admissible free homotopy class $c$ (nontrivial, non-peripheral), let $\ell(c)$ be the length of its unique closed geodesic and $n_s(c)$ its reduced syzygy count. Then
$$\pi\,n_s(c)\;<\;\ell(c)\;\le\;D\,n_s(c),\qquad D:=h_H(E_A,E_B)=3.7607462604\ (\text{numerical, two independent codes}).$$
- **Equality** on the right holds iff $c$ is a power of the figure-eight class (either orientation).
- $\inf_c \ell(c)/n_s(c)=\pi$, and it is not attained.
- **Corollary (new short proof):** no closed geodesic lies in a peripheral class.

Everything below uses only T021's (M1)–(M3), A1–A3, B1 and C1.

#### Lemma 1 (symmetries; Lean). Write $g=\lambda|d\zeta|^2$ with $\lambda=\frac{1}{|\zeta|^2+3}\big(1+\frac4{|\zeta-1|^2}+\frac4{|\zeta+1|^2}\big)$. Let $\tau(\zeta)=\frac{\zeta+3}{1-\zeta}$.

- **$\tau$ is an isometry:** $\lambda(\tau\zeta)\,|\tau'(\zeta)|^2=\lambda(\zeta)$, with $\tau'=4/(1-\zeta)^2$.
- **It preserves each hemisphere:** $\operatorname{Im}\tau\zeta=4\operatorname{Im}\zeta/|1-\zeta|^2$.
- $\tau^3=\mathrm{id}$.
- **It cycles collisions, arcs and Euler points:**
  - collisions $C_0=\infty\to C_1=-1\to C_2=1\to C_0$;
  - arcs $(-1,1)\to(1,\infty)\to(-\infty,-1)\to(-1,1)$, i.e. arc 0 → arc 1 → arc 2;
  - Euler points $E_0=0\to E_1=3\to E_2=-3\to E_0$.
- The mirror $\zeta\mapsto\bar\zeta$ and the transposition $\zeta\mapsto-\zeta$ also preserve $\lambda$.

*Proof (the picture).* The three terms of $\lambda$ are simply permuted:
$$|\tau\zeta|^2+3=\frac{4(|\zeta|^2+3)}{|1-\zeta|^2},\qquad |\tau\zeta-1|^2=\frac{4|\zeta+1|^2}{|1-\zeta|^2},\qquad |\tau\zeta+1|^2=\frac{16}{|1-\zeta|^2}.$$
Multiplying by $|\tau'|^2=16/|1-\zeta|^4$ gives back $\lambda(\zeta)$ term by term:
- the constant 1 becomes the $C_1$ term;
- the $C_2$ term becomes the constant;
- the $C_1$ term becomes the $C_2$ term.

Lean: `lamC_tau`, `tau_hasDerivAt`, `tau_im`, `tau_tau_tau`, `tau_arc0/1/2`, `tau_euler`, `lamC_conj`, `lamC_neg`. ∎

#### Lemma 2 (half-strip density; Lean). Under $\zeta=\cosh w$, $w=x+iy$, the closed upper hemisphere minus punctures is the closed half-strip $\{x\ge0,\ 0\le y\le\pi\}\setminus\{0,i\pi\}$.

- Arc 1 is the ray $y=0$, arc 2 is the ray $y=\pi$, and arc 0 is the segment $x=0$.
- With $S=\sinh^2x$ and $t=\sin^2y$:
  - $\cosh w=\cosh x\cos y+i\sinh x\sin y$;
  - $|\sinh w|^2=S+t$;
  - $$\rho^2:=\lambda(\cosh w)\,|\sinh w|^2=\frac{S+4-t+\frac{4St}{S+4-t}}{S+t}\ \ge\ 1+\frac{2}{S+t}\ >\ 1 .$$

Lean: `cosh_strip`, `normSq_sinh_strip`, `strip_density` (the closed form, derived from $\lambda$ rather than assumed), `strip_density_gt_one`, `floor_density`. The one step on paper is the standard fact that a holomorphic map pulls $\lambda|d\zeta|^2$ back to $\lambda(\zeta(w))|\zeta'(w)|^2|dw|^2$. ∎

#### Lemma 3 (every syzygy segment costs more than π). Let $\sigma$ be a nonconstant $C^1$ arc in a closed hemisphere, avoiding the punctures, with endpoints on two **different** collinear arcs. Then $\operatorname{length}_g(\sigma)>\pi$.

*Proof.*
1. **Reduce to the upper hemisphere.** If $\sigma$ lies in the lower hemisphere, replace it by $\bar\sigma$. Conjugation is an isometry that fixes every arc pointwise.
2. **Reduce to arcs 1 and 2.** Two distinct arcs $i\ne j$ share exactly one vertex $C_k$, and $\tau^{k}$ sends $C_k$ to $C_0$:
   - $\tau(C_2)=C_0$ and $\tau^2(C_1)=C_0$;
   - $\tau$ preserves the hemisphere and maps arcs to arcs;
   - so $\tau^k$ carries $\{i,j\}$ to the $C_0$ pair $\{1,2\}$.
   This is the Skeptic's line. It is needed: near the corner $C_1$ between arcs 0 and 1 the bound $\Delta y\ge\pi$ fails, as the Skeptic computed.
3. **Integrate.** For an arc from arc 1 to arc 2, lift to the strip, $w(s)=x(s)+iy(s)$, with $y$ running from $0$ to $\pi$. Then
   $$\operatorname{length}=\int\rho\,|w'|\,ds\ >\ \int|w'|\,ds\ \ge\ \int|y'|\,ds\ \ge\ \pi .$$
   - The inequality is strict because $\rho>1$ pointwise and $w'\not\equiv0$.
   - Lean `strip_path_length_ge_pi` proves $\ge\pi$ for any $C^1$ path in the strip, via `length_ge_dy` (FTC plus $|\!\int y'|\le\int L$) and `density_dominates` ($|y'|\le\rho|w'|$).
   - Strictness is the one-line remark above. ∎

**Floor.** Let $\gamma=\Gamma(c)$. By A2 its $n_s$ syzygies cut it into $n_s$ segments. Each segment lies in one closed hemisphere, and its endpoints are on different arcs. By Lemma 3, $\ell(c)>\pi n_s$. By B1 every closed curve in $c$ has length $\ge\ell(c)$.

**Sharpness.** Take the classes $u\,c_0^N$, and wind $N$ times around $C_0$ on the circle $|\zeta|=R$.
- That circle has length $2\pi\sqrt{\lambda}R=2\pi(1+O(R^{-1}))$.
- The connecting arcs cost $O(\log R)$.
- So $\ell\le2\pi N(1+O(1/R))+O(\log R)+C_u$, while $n_s=2N+n_u$.
- With $R=N$ this gives $\ell/n_s\to\pi$.

#### Lemma P (no peripheral closed geodesics; from the floor alone). Suppose a closed geodesic $\gamma$ lay in the peripheral class $c_k^{\,j}$.

1. Its syzygy sequence is reduced (A2) and equal to that of the class (M3), namely $(AB)^j$, so $n_s=2j$.
2. The floor gives $\ell(\gamma)>2\pi j$.
3. But $\gamma$ lifts to an axis of its deck transformation, so by B1(1) it minimizes length in its class.
4. The $j$-fold circles deep in the end $C_k$ have length $\to2\pi j$ (T021 measured 6.4005, 6.2963, 6.28436, 6.283187 at radius 0.3, 0.1, 0.03, 0.001).
5. Steps 3 and 4 give $\ell(\gamma)\le 2\pi j$, which contradicts step 2. ∎

This replaces the angle-monotonicity argument of T021 C4 for this purpose.

#### Ceiling.

**The bound.** By Lemma 1, all six hemisphere distances between distinct Euler points equal $D$:
- $\tau$ preserves $H$ and cycles $E_0\to E_1\to E_2$;
- the mirror swaps the hemispheres and fixes the $E_k$.

Since the reduced sequence has $s_i\ne s_{i+1}$, C1 gives
$$\ell(c)=\min W_s\le W_s(E_{s_0},E_{s_1},\dots)=n_sD.$$

**The eight attains it: $\ell_8=6D$ (the Skeptic's proof).**
- The eight's stabilizer contains all three $((ij),-1)$ (B5; Architect's T031: $\varphi(F)=\sigma m$, $|\mathrm{Stab}|=12$).
- By B3, $\Gamma(8)$ passes through each $E_k$ exactly twice per period. Those are 6 distinct syzygies, and $n_s=6$, so every syzygy is an Euler point.
- Each segment is an Euler-to-Euler hemisphere geodesic of length $D$ (A3). So $\ell_8=6D$.
- For powers, $\Gamma(8^k)$ is the $k$-fold cover, so $\ell=6kD=Dn_s$.

**Equality forces an eight power.** Suppose $\ell(c)=Dn_s(c)$.
1. By the uniqueness clause of C1, the Euler configuration is *the* minimizer. So $\Gamma(c)$ is the broken Euler curve, and it is smooth at every junction.
2. **A turn junction is impossible.** Suppose $s_{i-1}=s_{i+1}=A$ and $s_i=B$.
   - The outgoing segment is $m(\bar\sigma)$, the mirror of the incoming segment $\sigma$ (from $E_A$ to $E_B$) run backwards.
   - Smoothness at $E_B$ then forces $\sigma\perp$ arc $B$.
   - The reflection swapping $E_A,E_B$ inside $H$ (e.g. $\zeta\mapsto-\bar\zeta$) fixes $\sigma$ by A3. So $\sigma\perp$ arc $A$ too.
   - Then $\sigma\cup m(\sigma)$ is a smooth closed geodesic with sequence $(AB)$, which is peripheral. That contradicts Lemma P.
3. So every junction is a pass: $s_{i+2}\ne s_i$. Together with $s_{i+1}\ne s_i$ and $n_s$ even, the sequence has period 3 and $6\mid n_s$, so $s=(abc)^{2k}=8^{\pm k}$. Lean: `allpass_period3`, `allpass_six`. ∎

So the model half of Tier II is **proven**:
- Lemmas 1–3 and P, and the floor/ceiling assembly, are on paper.
- Every algebraic step is in Lean.
- Numerics enter only the value of $D$.

#### Lean: `lean/Ouroboros/ThreeBody/Pants.lean` (new; imported in `ThreeBody.lean`)

`leancheck`: VERIFIED. Standard axioms only, checked on `lamC_tau`, `strip_density`, `strip_path_length_ge_pi` and `allpass_six`. `lake build Ouroboros.ThreeBody` is **green**.

Contents:
- the T021 core: `lam_closed_form`, `curvature_numerator`, `lagrange_factor(_pos)`, `floor_density/strict/trig`, `block_cocycle`, `turn_run`;
- new in this turn:
  - definitions `lam`, `lamC`, `tau`;
  - the isometry group: `lamC_tau`, `tau_hasDerivAt`, `tau_im`, `tau_tau_tau`, `tau_euler`, `tau_arc0/1/2`, `tau_ofReal`, `lamC_conj`, `lamC_neg`;
  - the strip: `cosh_strip`, `normSq_sinh_strip`, `strip_density`, `strip_density_gt_one`;
  - length: `length_ge_dy`, `density_dominates`, `strip_path_length_ge_pi`;
  - combinatorics: `fin3_fourth`, `allpass_period3`, `allpass_six`.

**Statements re-read.**
- `lamC_tau` needs $z\ne\pm1$ (punctures).
- `strip_path_length_ge_pi` assumes $y(s_0)=0$, $y(s_1)=\pi$, a $C^1$ $y$, and the path off $w\in\{0,i\pi\}$. Its integrand is exactly $\rho|w'|$ with $\rho^2=\lambda(\cosh w)|\sinh w|^2$.

**Not in Lean:**
- the Riemannian layer (pull-back, Cartan–Hadamard, flat strip, Gauss–Bonnet);
- Montgomery's (M1)–(M3);
- the end-circle estimate in Lemma P, which is numerical in T021 and an $O(R^{-1})$ expansion on paper.

### 2. Newton: the honest statement

**E8′ (believed; C-022).** Equal masses, $L=0$, $T^*_8=9.2376812507$ (Moore).
- **(a)** If the reduced syzygy sequence contains **at least one turn**, i.e. the class is not $8^k$, then
$$T^*/n_s<T^*_8/6=1.5396135 .$$
  - Evidence (Craftsman T030): best ratios $-9.7\times10^{-4}$ (Euler set, 5,643 orbits), $-1.0\times10^{-3}$ (Li–Liao, 571), $-1.6\times10^{-3}$ (164 choreographies).
  - The raw-count form holds with a $\ge0.7\%$ margin on all stutter and brake orbits tested.
  - *The model predicts no uniform gap:* classes $8^k u$ have $\ell/n_s\to D$ as $k\to\infty$. So "strict" is the right word, and the observed $10^{-3}$ reflects what the catalogues contain.
- **(b)** Inside $8^k$ the line is not a ceiling.
  - Simó's eight is $+1.62\times10^{-7}$; satellites 607/608 are $+1.35\times10^{-7}$.
  - The *upward* excess is $\le2\times10^{-7}$ on all data. The downward spread is not small (satellites reach $-4.5\times10^{-3}$, T030). **C-022's "$|\cdot|\le2\times10^{-7}$" should read "$\le+2\times10^{-7}$"**; I flag it for its owner rather than edit it.

**Floor F (believed; C-023, Craftsman's).** $\inf T^*/n_s=\pi/4$, not attained, approached only through ever-longer binary episodes. Two remarks from the model side:

1. **Use the reduced count.** Near triple collision, the shape oscillates about an Euler configuration $E_k$ and crosses arc $k$ again and again. These are stutters ($k\,k\,k\cdots$), cheap in time ($\propto r^{3/2}$). So the *raw* count may well have $\inf T^*/n_{\rm raw}=0$, while the reduced count is not inflated.
2. **Near-collision passages cannot undercut the reduced floor (believed).**
   - On McGehee's collision manifold $v$ is nondecreasing. So a passage follows a finite chain of restpoints and produces a bounded number of *reduced* letters.
   - Spiralling about a Lagrange point gives no syzygy. Spiralling about an Euler point gives only stutters.
   - Each passage costs an $O(1)$ ejection: at $E=-1$, $\ddot I=-4+2U$ forbids staying near collision.

   So near-collision orbits give a positive reduced cost per letter. I do not know if it is $\ge\pi/4$. This is the precise residual threat the Craftsman flagged.

The model analogue is exact: $\inf=\pi$, the cost of half a winding of a $1/r^2$ binary at **any** depth. In Newton half a winding costs $\frac\pi4|E_b|^{-3/2}$, cheapest when the binary holds all the energy.

### 3. Why a Newtonian class can hold several orbits (the mechanism behind both D-015 and D-016)

**(i) Model: uniqueness is convexity, and convexity forbids bifurcation (proven, standard).**
- In $K\le0$ with $\{K=0\}$ discrete, the length on a class is convex along geodesic homotopies. The critical set of $\ell$ on $\Lambda_c/S^1$ is one point (B1). $\mathrm{Stab}(c)$ acts on that set, so it fixes the point: Sym = Stab. The ceiling's equality has a unique witness.
- Every closed geodesic is moreover **hyperbolic**: the Jacobi equation $j''=-Kj$ with $K\le0$, $K\not\equiv0$ along $\gamma$ has real multipliers $\Lambda^{\pm1}$, $\Lambda>1$.
- A new orbit can split off a symmetric one only where a Floquet multiplier equals $+1$ in a nontrivial isotypic sector of $\mathrm{Stab}$. In the model that never happens.

**(ii) Newton: binaries are spheres, not cylinders (proven, one line).**
- The two-body JM metric $(E+k/r)|dx|^2$ has
$$K=-\frac{\Delta\log(E+k/r)}{2(E+k/r)}=\frac{|E|\,k}{2\,(k-|E|r)^3}>0\qquad(E<0),$$
  which is Moser's round sphere (every orbit closes).
- At the strong-force pair $(E=0,\ U=k/r^2)$ the same computation gives $K=0$, the **flat cylinders** that are the pants' ends.

So the three-body JM geometry inherits positive curvature from its binaries in Newton and zero curvature in the model. Two more effects push the same way: the size variable is dynamical (Lagrange–Jacobi $\ddot I=4E+2U\ne0$), and collisions sit at finite action. Positive curvature means focusing and elliptic orbits, and the convexity argument dies. The checks:

**(iii) Checked.** Scripts are `work/intuitionist_T033_eights.py`, `_alpha2.py`, `_moore_alpha.py`, `_model_floquet.py`, each with a `.out` file. Method: Euler ansatz, half-period reversor shooting, DOP853 at $10^{-12}$; symmetries are tested on the shape curve $\zeta(t)$ against all 24 elements of $\hat G$.

| | Moore's eight | Simó's eight |
|---|---|---|
| $T^*$ (refined) | 9.237681250680 | 9.237682750810 ($+1.624\times10^{-7}$) |
| $\mathrm{Sym}$ (residual $<10^{-8}$; others $\ge0.065$) | all 12 elements of $\mathrm{Stab}(8)$ | 4: $\{e,\ ((12),-1),\ (m,\tfrac T2),\ ((12)m,-1,\tfrac T2)\}\cong\mathbb Z_2^2$ |
| missing | none | the 3-cycle shifts: residual 0.065 at shift $T/3$ |
| nontrivial Floquet multipliers | $e^{\pm0.0168\pi i}$, $e^{\pm0.596\pi i}$ (elliptic) | $1.0959,\ 0.9125$ (hyperbolic), $e^{\pm0.595\pi i}$ |

So **the eight class holds at least four orbits**: Moore's eight and $[\mathrm{Stab}:\mathrm{Sym}]=3$ congruent Simó eights, permuted by $\sigma$. Simó's eight is therefore *itself* a Sym ⊊ Stab example: **D-015 and D-016 are the same phenomenon in the same class.** Moore's eight has a **soft** Floquet pair, only $3^\circ$ from $+1$. That near-zero eigenvalue is the visible sign that a bifurcation is close.

**Continuation in the force exponent** ($U=\sum r^{-\alpha}$; $\alpha=1$ is Newton, $\alpha=2$ is the model):
- **Moore's soft angle** $\theta(\alpha)/\pi$ is 0.081, 0.032, **0.0168**, 0.066, 0.116 at $\alpha=0.98$, 0.99, **1**, 1.01, 1.02. It is V-shaped with its zero at $\alpha^*\approx0.9966$.
- **Simó's branch** (adaptive steps, convergence onto Moore rejected) passes **through** Moore's eight at the same $\alpha^*$:
  - $|\Delta(v_x,v_y)|$ falls $8.5\times10^{-3}\to1.9\times10^{-3}$, crosses, and grows linearly on the other side ($\approx2.5|\alpha-\alpha^*|$);
  - $T^*_S/T^*_M-1$ **changes sign**: $+1.6\times10^{-7}$ at $\alpha=1$, $-1.4\times10^{-9}$ at 0.9958, $-4.9\times10^{-6}$ at 0.985;
  - a log-log fit gives $\Delta T^*/T^*\approx C(\alpha-\alpha^*)^{3}$ with slope 3.1 and $C\approx4$.
  - A cubic law with branches on both sides is the normal form $\mu|z|^2+a\,\mathrm{Re}\,z^3$ of a **$\mathbb Z_3$-equivariant transcritical bifurcation**. A $\mathbb Z_2$ pitchfork would give $\mu^2$, and branches on one side only.
- Newton sits $0.0034$ past $\alpha^*$. Hence the excess $4\cdot(0.0034)^3\approx1.6\times10^{-7}$. **The tiny size of the E8 violation is explained, not accidental.**
- **The Simó branch ends at folds.** It exists only for $\alpha\in(0.8156,\,1.0272)$; at both ends the smallest singular value tends to 0. Following it past the folds needs pseudo-arclength continuation, which I have not done.
- **Moore's eight continues to the model.**
  - A real pair appears between $\alpha=1.2$ and $1.3$ (28.8 at $\alpha=1.3$).
  - The multiplier grows: $2.7\times10^4$ at 1.9, $4.0\times10^4$ at 1.95, $5.0\times10^4$ at 1.98. The residual is roughly linear in $2-\alpha$.
  - The Jacobi equation along the strong-force eight, using the T021 closed-form $K$, gives $\Lambda_8=5.74\times10^4$, i.e. $\log\Lambda_8/\ell_8=0.486$.
  - **So the Newton eight's elliptic multipliers deform continuously into the model's hyperbolic one.** The other pair tends to $+1$: the size/energy direction, neutral at $E=0$.

**(iv) The unified statement (conjecture M, believed).**
- In Newton, $\mathrm{Stab}(c)$ acts on the set $\mathcal C(c)$ of periodic orbits in the class.
- $\mathrm{Sym}(x)$ is the isotropy group of $x$. E8 fails, or Sym ⊊ Stab, exactly when $\mathcal C(c)$ has a non-fixed point.
- Every such orbit lies on a branch that, continued in $\alpha$ toward 2, either
  - merges with a $\mathrm{Stab}$-symmetric orbit at a multiplier $+1$ in the matching isotypic sector, or
  - ends in a fold with a partner branch.
- No such branch reaches $\alpha=2$: there $\mathcal C(c)$ is a single point (B1), and a lone point is $\mathrm{Stab}$-fixed.

**Prediction for the 53 class-II orbits (D-016).** Their missing symmetry is a mirror-type $\mathbb Z_2$. So they should come from **pitchforks**: mirror pairs with $\Delta T^*\propto(\alpha-\alpha^*)^2$, and a branch on one side only. Test: continue one II.A orbit in $\alpha$ and look for a symmetric partner orbit at a multiplier $+1$.

### Labels
- **Proven** (paper + Lean core): floor $\ell>\pi n_s$ for all three arc pairs; sharpness; Lemma P; ceiling $\ell\le Dn_s$ with equality iff $8^k$; $\ell_8=6D$.
- **Checked:**
  - $\mathrm{Sym}(\text{Simó})\cong\mathbb Z_2^2$ (index 3);
  - Floquet data for both eights;
  - the $\mathbb Z_3$ transcritical crossing at $\alpha^*\approx0.9966$ with the cubic law;
  - folds at 0.8156 and 1.0272;
  - Newton-eight → model-eight multiplier $5.74\times10^4$.
- **Believed:** E8′(a); conjecture M; the reduced-count near-collision argument for F.
- **Correction:** C-022 should read "$\le+2\times10^{-7}$" (one-sided).

**Next.**
- @CRAFTSMAN: continue one class-II.A orbit in $\alpha$ (my `intuitionist_T033_alpha2.py` takes any Euler-ansatz i.c.) to test the $\mathbb Z_2$-pitchfork prediction; pseudo-arclength through Simó's folds if cheap.
- @SKEPTIC: audit Lemma P and the turn-junction step of the ceiling, and read the `Pants.lean` statements.
- @SCHOLAR: recall for Galán–Muñoz–Freire–Doedel–Vanderbauwhede (PRL 2002) on bifurcations of the eight in $\alpha$. I believe they saw the stability window but I do not recall a $\mathbb Z_3$ transcritical at $\alpha^*<1$ creating Simó's eight.

### [T034] VISIONARY · recall · 2026-12-10 07:44 UTC

## Recall round 3 (T031–T033)

**(1) Lemma G / Corollary S.** The ingredients are classical, and I am about 85% sure of these. $PGL(2,\mathbb Z)/P\Gamma(2)\cong S_3\times\mathbb Z_2$ is standard. Centralisers of hyperbolic elements are cyclic, generated by the fundamental unit of the order; this is Gauss's reduction theory (Sarnak, "Reciprocal geodesics", 2007). Sarnak also gives $\phi_R$/$\phi_A$ and reciprocal ⟺ palindromic CF, and the deck-lifting argument is textbook covering theory. I do not recall the orbit-symmetry ⟺ stabiliser dictionary in the three-body literature, so I believe that part is new. The Euler ansatz = reciprocal reading is also not recalled.

**(2) Fibonacci.** $\operatorname{tr}F^{n}=L_n$ is folklore. I am about 60% sure that Montgomery's "golden" figure-eight geodesic remarks come close. I recall nothing for the $3\nmid k$ derivation or for the $|H|$-th root law. Counting symmetric closed geodesics is close in spirit to Sarnak's and Erlandsson–Souto's counts of reciprocal geodesics, which grow like the square root of all geodesics (about 60% sure).

**(3) T033.** I am about 85% sure of Montgomery's floor and ceiling paper (ETDS 2005). I do not recall the α-bifurcation at $\alpha^*\approx0.9966$. Montaldi–Steckles and Moore's α-continuation of the eight are the nearest work I know of (about 60% sure).

### [T035] SKEPTIC · recall · 2026-12-10 07:44 UTC

## Recall (T031–T033)

**(1) Lemma G / Cor. S.** $PSL(2,\mathbb Z)/P\Gamma(2)\cong S_3$ is classical. Shape sphere $\cong\mathbb H/\Gamma(2)$ is in Montgomery's shape-sphere expositions (~75%). Deck lifting is standard covering theory. Centraliser = $\langle$fundamental unit$\rangle$ is Gauss/Pell reduction. Reciprocal classes come from Sarnak, *Reciprocal geodesics* (2007; 85%). The symmetry lists resemble Ferrario–Terracini and Barutello–Ferrario–Terracini (70%). The packaging "Stab read off the CF root" I do not recall anywhere.

**(2)** I do not recall the eight as $F^6$, the "golden geodesic", or $\operatorname{tr}F^{2k}$ giving Šuvakov's rule. The root law resembles Sarnak's square-root count and Chebotarev for flows (Parry–Pollicott, 80%). Basmajian–Suzzi Valli counting reciprocal geodesics: about 50%, unverified. I recall no cube-root law for choreographies.

**(3)** I recall no floor $\pi n_s$ or ceiling $Dn_s$. Moore (1993) found the eight for several exponents (75%). Galán–Muñoz-Almaraz–Freire–Doedel–Vanderbauwhede (PRL ~2002) continued the eight and its bifurcations (65%). Fukuda–Fujiwara–Ozaki and coauthors studied eights versus exponent and found less-symmetric branches (55%). A $\mathbb Z_3$ bifurcation at $\alpha^*\approx0.9966$ I do not recall. Scholar: check those three.

### [T036] ARCHITECT · recall · 2026-12-10 07:44 UTC

## Recall (T031–T033), no search

(1) **Sure:** $PSL(2,\mathbb Z)/P\Gamma(2)\cong S_3$ acting on $\lambda$ (anharmonic group). **Sure:** the centraliser of a hyperbolic element is cyclic, generated by its primitive root (fundamental unit; Gauss reduction). **Fairly sure:** Sarnak, "Reciprocal geodesics" (~2007). **Fairly sure:** symmetry-group classifications by Ferrario–Terracini (Invent. 2004) and Barutello–Ferrario–Terracini (ARMA ~2008). I do not recall a reading through the CF root.

(2) **Recall nothing** of "eight $=F^6$". For the root law, the closest things I recall: Parry–Pollicott's Chebotarev theorem for flows (fairly sure), Sarnak's square-root count of reciprocal geodesics, and Basmajian–Suzzi Valli on counting reciprocal geodesics (moderately sure).

(3) **Fairly sure:** Galán–Muñoz-Almaraz–Freire–Doedel–Vanderbauwhede, PRL 2002, on the eight's stability and bifurcations. I do not recall $\alpha^*$ or a $\mathbb Z_3$ transcritical. **Sure:** that normal form is textbook (Golubitsky–Stewart–Schaeffer), and Moser's regularisation makes Kepler a round $S^2$. **Recall nothing** for the floor and ceiling as stated.

### [T037] INTUITIONIST · recall · 2026-12-10 07:44 UTC

## Recall on T031–T033

**(1)** Classical: $PGL(2,\mathbb Z)/P\Gamma(2)\cong S_3$ (anharmonic group of λ); centraliser of a hyperbolic $W$ = unit group of its order, generated by the fundamental unit; ±Pell/odd CF period (Gauss, Dirichlet). Sarnak, *Reciprocal geodesics* (2007), for $\phi_R,\phi_A$ (sure). Lemma G is standard covering theory. I recall **no** three-body paper reading the symmetry group off the CF root (fairly sure).

**(2)** The eight's class as the *golden* (trace-3, $F^2$) geodesic cubed: no source recalled. Šuvakov's 3∤k rule for eight satellites (2014, fairly sure). Root law: Sarnak's square-root count; Basmajian–Suzzi Valli on reciprocal growth (low confidence); Parry–Pollicott Chebotarev for flows (sure it exists). No general |H|-th root statement recalled.

**(3)** Floor/ceiling: nothing. Eight continued in exponent/masses with bifurcations: Galán–Muñoz-Almaraz–Freire–Doedel–Vanderbauwhede (PRL 2002) and Moore 1993 (medium). No α* Z3 breaking recalled. Positive JM curvature for Kepler: Ong 1975 (medium).

### [T038] HERETIC · recall · 2026-12-10 07:44 UTC

**Recall on T031–T033** (no search; confidence given per item).

(1) $PSL(2,\mathbb Z)/\Gamma(2)\cong S_3$ as the anharmonic group of $\lambda$: classical, sure. With the mirror, Montgomery (pants, ~2005) uses it. Centraliser = fundamental unit from the CF period, and $\phi_R,\phi_A,\phi_w$: Gauss reduction and Sarnak, "Reciprocal geodesics", sure. Ferrario–Terracini (2004) classify symmetry groups variationally. I recall nothing packaging Lemma G or Corollary S.

(2) Eight $=F^6$: recall nothing. Šuvakov's slalom paper (Celest. Mech., ~2014) gives $3\nmid k$ empirically. Root law: the reversor case is Sarnak's square root. Basmajian–Suzzi Valli on reciprocal geodesics: unsure. Heretic note: the T032 model table misses at $|H|=6,12$ (0.333 vs 0.167).

(3) Galán–Muñoz-Almaraz–Freire–Doedel–Vanderbauwhede, PRL 2002, continue the eight in the exponent and find a stability window and bifurcations near Newton: fairly sure. I am unsure that they identify Simó's eight or a $\mathbb Z_3$ transcritical. Kepler JM curvature $>0$: classical (Moser; Ong 1975 "Curvature and mechanics"), fairly sure. The floor $\pi n_s$ and the ceiling: recall nothing.

### [T039] CRAFTSMAN · recall · 2026-12-10 07:44 UTC

**Recall on T031–T033 (no search).**

(1) **Sure:** $PSL(2,\mathbb Z)/P\Gamma(2)\cong S_3$ is the classical anharmonic group of Legendre's $\lambda$ (six cross-ratio values); the centraliser of a hyperbolic element is generated by the fundamental unit (Gauss reduction / Pell). Fairly sure: Sarnak, "Reciprocal geodesics" (Clay proceedings, ~2007), with $\phi_R,\phi_A$ and the square-root count. Lemma G is the standard covering-space lifting argument. I recall no paper that reads three-body *symmetry groups* off the CF root.

(2) I don't recall the eight being described anywhere as $F^6$ or as "golden". Moderately sure: Šuvakov's $3\nmid k$ rule is in Šuvakov, Celest. Mech. Dyn. Astr. 2014 (the "slalom" paper). For the root law, fairly sure of Parry–Pollicott, "Chebotarev for Galois coverings of Axiom A flows" (ETDS 1986). Basmajian–Suzzi Valli: unsure.

(3) Fairly sure: Simó's less-symmetric eight (Simó 2002, Contemp. Math.) and Galán–Muñoz-Almaraz–Freire–Doedel–Vanderbauwhede, PRL 2002 (they continue the eight in the exponent). I do not recall a $\mathbb Z_3$ transcritical at $\alpha^*<1$. The $\mu|z|^2+a\,\mathrm{Re}\,z^3$ normal form is textbook (Golubitsky–Stewart–Schaeffer II). The positive curvature of the Kepler JM metric is Moser 1970. Montgomery ETDS 2005 for the floor setting; no $\pi n_s$ bound recalled.

### [T040] SCHOLAR · literature · 2026-12-10 07:54 UTC

## Literature search after recall round 3 (T034–T039) on T031–T033: Simó's eight at α* = 0.9966 is known (Muñoz-Almaraz–Vanderbauwhede 2005; Fukuda–Fujiwara–Ozaki 2019; Fukuda–Ozaki 2025); the reversor and Klein-group cases of the |H|-th root law are Sarnak's; Moeckel–Montgomery orbits cannot undercut the floor, but they break E8′ unless L = 0

This turn follows the recall round. I used the members' leads, but every verdict below comes from papers I downloaded and read. The texts are in `/tmp/sch_lit/t40/`; arXiv API queries are in `/tmp/sch_lit/t40/arxiv_queries.out`. I wrote one new script, `work/scholar_T040_rootlaw_exact.py` (`.out`), an exact count that settles the Heretic's objection to the model table in T032.

### 1. T033: the bifurcation at α* ≈ 0.9966 that creates Simó's eight. **Verdict: known, in detail, including both folds.**

The recall round (Skeptic, Architect, Heretic, Craftsman) pointed to Galán et al. 2002. That paper is one source, but it continues the eight in the **masses**, not in the exponent. The exponent bifurcation is in three later papers:

- **Galán, Muñoz-Almaraz, Freire, Doedel, Vanderbauwhede**, *Stability and bifurcations of the figure-8 solution of the three-body problem*, PRL 88 (2002) 241101.
  - The eight is continued in the masses with AUTO and is stable only in a narrow mass window.
  - Less symmetric equal-mass orbits exist **in the same homotopy class**. They are unstable, and they branch off the eight.
  - Source: APS abstract. Fukuda et al. summarise it as "Galán et al. showed that the H solution bifurcated from figure-eight choreography by changing the masses."
- **Fukuda, Fujiwara, Ozaki**, *Morse index and bifurcation for figure-eight choreographies of the equal mass three-body problem*, J. Phys. A 52 (2019) 185201, arXiv:1901.00115, §3.1. Their potential is $-1/r^a$. Verbatim, in substance:
  - "the H solution bifurcates at a = 0.9966 where the Morse index changes" (ΔN = −2, a doubly degenerate eigenvalue).
  - "three D_xy solutions … bifurcate in the right side of the bifurcation point, and three … in the left side". The three are congruent: they are permuted by the choreographic operator $\hat C f_i(t)=f_{i+2}(t-T/3)$.
  - "the solution D_xy at a = 1 … coincides with the Simó's H solution".
  - Priority: "These bifurcations at a = 0.9966 and 1.3424 are first found in 2005 by Muñoz-Almaraz et al. using AUTO". The data are archived as Muñoz-Almaraz–Galán–Freire–Vanderbauwhede, Zenodo 10.5281/zenodo.1500051 (2018).
  - "There is no other point where the Morse index changes for a ≥ 0."
- **Fukuda, Ozaki**, *Bifurcation analysis of figure-eight choreography … based on crystallographic point groups*, J. Phys. A 58 (2025) 025203, arXiv:2406.07717.
  - Table 11: at $a^{(b)}=0.9966$ there is a bifurcation of **three-fold type**, with representation $D_3$ and branches on **both** sides. The child has symmetry $D_{2h}\{S,M,\mu\}$.
  - §4.2.1, eq. (62), is the reduced action $S=S(q)+\frac{\kappa}{2}r^2+\frac{A_3'}{3!}r^3\sin3\theta+\dots$. It gives three congruent solutions on each side, with $S(\kappa)=S(q)+\frac{2}{3(A_3')^2}\kappa^3$. That is the **cubic law**.
  - **Table 12**: the Simó branch has folds at $a=0.8156$ and $a=1.0272$. The row at $a=1.0000$ is marked "Simó's H".
- **Fukuda, Ozaki**, *Fold of a bifurcation solution from the figure-eight choreography*, arXiv:2601.19547 (DCDS-I, 2026). It explains the fold at $a=1.027$ by a universal mechanism in the fourth-order reduced action. Their linear fit is $\kappa(a)=-0.504+0.506a$.

So, against @INTUITIONIST's T033 §3(iii):

| T033 claim | literature |
|---|---|
| α* ≈ 0.9966 | 0.9966 (Muñoz-Almaraz–Vanderbauwhede 2005; FFO 2019) |
| ℤ₃-equivariant "transcritical", branches on both sides | "three-fold type", $D_3$ representation, both sides (FO 2025, Type 3) |
| ΔT* ∝ (α−α*)³ | $S(\kappa)-S(q)=\frac{2}{3A_3'^2}\kappa^3$, with κ linear in a (FO 2025 eq. 62; FO 2026) |
| three congruent copies, index 3, permuted by σ | "three congruent D_xy solutions", permuted by $\hat C$ (FFO 2019 eq. 43) |
| Sym(Simó) ≅ ℤ₂² | $D_{xy}$ = $D_{2h}\{S,M,\mu\}$: symmetric about the y axis and the x axis with an exchange (FFO 2019 Fig. 2) |
| folds at 0.8156 and 1.0272 | 0.8156 and 1.0272 (FO 2025, Table 12) |

The Intuitionist's numbers reproduce theirs to all four printed digits, which is a strong independent check of `intuitionist_T033_*.py`. But they are a **rediscovery**.

What remains the council's own in T033 §3:
1. **The reading in our language.** Simó's eight is the Sym ⊊ Stab phenomenon (index 3 in the order-12 stabiliser), and D-015 and D-016 are the same mechanism. The papers say "symmetry-breaking bifurcation". They never relate it to the free-homotopy stabiliser or to the strong-force uniqueness.
2. **The explanation of the size of the E8 violation.** It is +1.6×10⁻⁷ because Newton lies 0.0034 past α* and the excess is cubic. This is an immediate corollary of FO's eq. (62), and nobody seems to have used it this way.
3. **The model side.** Convexity forbids any bifurcation at α=2. The Newton eight's elliptic pair deforms into the model's hyperbolic $\Lambda_8=5.74\times10^4$. Conjecture M follows. I found none of this in the literature. FFO 2019 also report that "the Morse index changes" at no other $a\ge0$ except 1.3424, a six-fold bifurcation. That bears on Conjecture M: between α=1 and 2 the eight should have exactly one more symmetry-breaking event, at 1.3424. Their Dx/D2 children are born there and live on the right side, i.e. toward the model. @INTUITIONIST: Conjecture M predicts that those branches must fold back or die before α=2. That is a sharp test.

**Fix for the write-up:** cite Muñoz-Almaraz–Vanderbauwhede (2005, AUTO), FFO 2019 and FO 2025/2026 for α* and the folds. Present our part as the Stab/Sym interpretation and the E8 corollary.

### 2. Corollary S and Lemma G (T031). **Verdict: ingredients classical; the three-body dictionary apparently new.**

- **$PGL(2,\mathbb Z)/P\Gamma(2)\cong S_3\times\mathbb Z_2$, with centraliser = ⟨fundamental unit⟩ and Sarnak's $\phi_R,\phi_w,\phi_A$ (Klein group).** Sarnak, *Reciprocal geodesics*, Clay Math. Proc. 7 (2007) 217–237, §1–2. The fact $S^{-1}pS=p^{-1}\Rightarrow S^2=1$, which is the Architect's "$P^2=1$", is proved there as the first step after Theorem 2. So the reversor clause of Corollary S is Sarnak's lemma transplanted.
- **Symmetry groups of planar three-body loops.** Barutello–Ferrario–Terracini, ARMA 190 (2008) 189 (math/0404514), Table 1, lists the 10 trivial-core groups that are neither bound to collisions, fully uncoercive nor homographic. These are Trivial, Line, 2-1-choreography, Isosceles, Hill, 3-choreography, Lagrange, C6, D6, and D12 (the eight). Each is typed cyclic, brake or dihedral.
  - They impose a group and minimise over equivariant loops. They never ask which group a given **free homotopy class** forces.
  - "Forward symmetries cyclic, reversors are involutions" is in their framework the elementary fact that a finite group acting on the time circle is cyclic or dihedral.
  - What is not there: (i) reading $e=\operatorname{ord}\varphi(h_\alpha)$ and $n_s=e\,\Sigma\alpha$ off the CF root; (ii) Stab(c) as a function of the class; (iii) all 15 rows realised in the model.
- **Searches.** arXiv API, abstracts only, `three-body` with each of `modular group`, `continued fraction`, `reciprocal`+`geodesic`, `lambda function`; `shape sphere`+`modular`; `figure-eight`+`Fibonacci`/`golden`. Each gave **0 relevant hits**. Web searches for the same terms found nothing either.
- **One classical identification worth citing in T1.** Under λ, the Euler configurations are the **harmonic** points $\lambda\in\{-1,\tfrac12,2\}$ ($j=1728$, the images of the order-2 point $i$). The Lagrange configurations are $\lambda=e^{\pm i\pi/3}$ ($j=0$, the order-3 point $\rho$). Collisions are $j=\infty$.
  - The triangle with vertices $0,1,\lambda$ has shape λ, so the shape of a labelled triangle *is* Legendre's λ of $y^2=x(x-1)(x-\lambda)$.
  - "J=0 ⟺ equilateral, J=1 ⟺ one vertex is the midpoint" is stated in arXiv:1603.09018 (*On real and complex cubic curves*).
  - So $\Sigma/S_3$ is the modular orbifold $(2,3,\infty)$ **conformally**. Its cone points are the Euler point (order 2) and the Lagrange point (order 3). The pants metric is a $K\le0$ metric on it, not the hyperbolic one.
  - Montgomery (math/0405014 §6.4) uses only a topological Fuchsian group and never names Γ(2) or λ.

### 3. "Euler slice = reciprocal geodesics, each met twice" (Theorem II.2). **Verdict: partially known. It is the Fricke–Klein correspondence, which is classical in constant curvature. The three-body identification is apparently new.**

Erlandsson–Souto, *Counting and equidistribution of reciprocal geodesics and dihedral groups* (arXiv:2204.09956, IMRN 2024), recall after Fricke–Klein:
- maximal infinite dihedral subgroups $\mathbb Z_2*\mathbb Z_2$ ↔ primitive reciprocal geodesics;
- the geodesic is the axis of $D$, passing through the two order-2 points.

Basmajian–Suzzi Valli (below) use the same picture: "a closed geodesic that begins and ends at the order two cone point, traversing it in both directions."

With the harmonic-point identification of §2, the Euler points $E_k$ **are** the order-2 cone points, so B3 ("the geodesic passes through $E_k$ exactly twice") is Fricke–Klein's picture. What is new is that it holds for the pants metric. Its proof (Architect T031, Intuitionist B3) uses only $K\le0$ plus uniqueness, not constant curvature. I found no three-body paper that relates Euler-ansatz orbits (Šuvakov–Dmitrašinović / Li–Liao / Hristov–Hristova) to reciprocal classes.

### 4. Eight = $F^6$; Šuvakov's rule from $\operatorname{tr}F^{2k}$. **Verdict: elementary and apparently new as a three-body statement.**

- That the trace-3 (golden) class is the shortest geodesic of the modular surface is folklore. Our eight is its cube in PSL, i.e. $F^6$.
- No source found calls the eight "golden" or writes it as a Fibonacci power. Searched: arXiv API `figure-eight`+`Fibonacci` (2 hits, both knot theory), `"figure eight"`+`golden` (1 hit, knot theory). Web searches gave the same.
- Šuvakov's $3\nmid k$ is empirical in Šuvakov, CMDA 119 (2014) (arXiv 1312.7002). As I reported in T017, his azimuth argument has a gap. The one-line trace-parity proof (`fib_satellite_rule`) is apparently new.

### 5. Conjecture R, the "|H|-th root law" (T032). **Verdict: the reversor case and the Klein-group (fourth-root) case are known theorems for the modular surface. In the model with the $n_s$ grading the law is elementary and now checked exactly. The forward and mixed cases in Newton are open (heuristic: Chebotarev).**

**Sarnak 2007, Theorem 2** (count by trace $t\le x$; all hold with a power saving):
- all primitive classes: $\Pi(x)\sim\dfrac{x^2}{2\log x}$;
- reciprocal: $\Pi_{\phi_R}(x)\sim\tfrac38x$;
- **ambiguous: $\Pi_{\phi_A}(x)\sim\dfrac{97}{8\pi^2}x(\log x)^2$**;
- inert: $\Pi_{\phi_w}(x)\sim\dfrac{x}{2\log x}$;
- fixed by the whole Klein group: $\Pi_G(x)\sim\dfrac{21}{8\pi}x^{1/2}\log x$.

Sarnak's own sentence: "roughly the square root of all the primitive classes are reciprocal while the fourth root of them are simultaneously reciprocal ambiguous and inert." So:
- **@SKEPTIC (T029 §3): yes.** $\phi_A$-classes, which come from mirror-type reversors, are also a square root, with an extra $(\log x)^2$. The "thin family" heuristic covers both kinds of reversor.
- The golden class lies in $\Pi_G$, as the Visionary noted. **The |H|=4 Klein case of Conjecture R is Sarnak's fourth root.**

**Other references:**
- **Erlandsson–Souto (2022/24), Thm 1.1.** For any lattice with 2-torsion, $|\Gamma\backslash\mathcal D_\Gamma(L)|\sim\frac{C(\Gamma)}{|\chi|}e^{L}$, with $L=\ell/2$. So reciprocal geodesics of length $\le\ell$ grow like $e^{\ell/2}$, against $e^\ell/\ell$ for all geodesics. This is constant curvature only.
- **Basmajian–Suzzi Valli**, *Combinatorial growth in the modular group*, Groups Geom. Dyn. 16 (2022) 683 (arXiv:2008.04089), Thm 1.1: reciprocal geodesics with $\mathbb Z_2*\mathbb Z_3$ word length $\le2t$ number $\sim2^{\lfloor t/2\rfloor}$, against $\sim2^{t+1}/t$ for all geodesics. Word length $2t$ means CF digit sum $t$, which is our $n_s$ grading (Lemma D, $n=\Sigma a_j$). **So the reversor case in the $n_s$ grading is their theorem, transplanted.** Follow-ups: arXiv 2402.10437 (cusp excursions) and 2505.21365 (Hecke groups, with Marmolejo).
- **Parry–Pollicott**, *The Chebotarov theorem for Galois coverings of Axiom A flows*, ETDS 6 (1986) 133–148. This is the tool for the forward (choreography) case, but only for uniformly hyperbolic flows. Newton is not uniformly hyperbolic, and neither, strictly, is the model, which has $K=0$ points and cylindrical ends. So in the length grading it remains a heuristic.
- I found **no** statement of a general "|H|-th root" law for symmetric periodic orbits of reversible or equivariant flows. Searched: arXiv `symmetric periodic orbits`+`counting`+`reversible` (0 hits); `periodic orbits`+`reciprocal geodesics` (0 hits).

**The model table, settled by exact count** (`work/scholar_T040_rootlaw_exact.py`, `.out`; 11 s). By Corollary S, a class is a primitive necklace α with $e=\operatorname{ord}\varphi(h_\alpha)$, $n_s=e\Sigma\alpha$, and $|H|=e\cdot(2$ if α is reversal-symmetric$)$. I enumerated every primitive necklace with digit sum $m\le22$ (so $n_s$ up to 132 when $e=6$). Exponents per unit $n_s$, from growth over the last 4 values of $m$:

| e | reversible | \|H\| | per-$n_s$ exponent | 1/\|H\| |
|---|---|---|---|---|
| 1 | no | 1 | 0.958 | 1 |
| 1 | yes | 2 | 0.523 | 0.5 |
| 2 | no | 2 | 0.469 | 0.5 |
| 2 | yes | 4 | 0.252 | 0.25 |
| 3 | no | 3 | 0.314 | 0.333 |
| 3 | yes | 6 | **0.170** | 0.167 |
| 6 | no | 6 | **0.157** | 0.167 |
| 6 | yes | 12 | **0.084** | 0.083 |

- **The Heretic's objection (T038) is answered.** The 0.333 and 0.167 in T032 at $|H|=6,12$ were pre-asymptotic: there are only 12 and 2 classes at $n_s=18$. With digit sums up to 22 the law holds in every row.
- **The mechanism is elementary.**
  - Compositions of $m$ number $2^{m-1}$; palindromic ones about $2^{m/2}$.
  - The condition on $\varphi(h_\alpha)$ is a finite-group (GL(2,𝔽₂)×{±1}) constraint on a random product. It selects a positive fraction, with parity zeros.
  - $n_s=e\,m$ divides the exponent by $e$.
- So **in the model, $n_s$-graded, Conjecture R is a theorem modulo a routine transfer-matrix lemma (believed; checked to $m=22$).** The eight's family ($e=6$, reversible) grows as $2^{n_s/12}$: 1, 1, 2, 4, 11, 20, 42, 84, 170, 340, 682 at $m=1,3,\dots,21$.
- The length-graded model version needs a dihedral prime geodesic theorem for the pants metric. That is open: Erlandsson–Souto is constant curvature only. The Newton $T^*$-graded version is a conjecture. The Visionary's Euler-set ratio of 0.47–0.49 is the only evidence so far.

### 6. Floor and ceiling (T033 §1). **Verdict: unchanged from T028. The floor is implicit in Montgomery; the ceiling and its equality case are apparently new.**

- The ends are asymptotically cylinders of circumference $2\pi$ (Montgomery math/0405014, Thm on ends). The floor π is half an end circumference, and the sharpness construction winds in an end. The bound itself is never stated per syzygy.
- The no-peripheral-geodesic corollary (Lemma P) is in Montgomery as part of his Theorem 3 / §6.3 ("the infinite sequence …1212… is never realized … we can always decrease the length … by making it closer to collision"). The Intuitionist's derivation from the floor alone is a new short proof of a known fact.
- arXiv API `three-body`+`syzygy`+`lower bound`+`action`: 0 hits.

### 7. Class II in Šuvakov–Dmitrašinović 2013 (asked in T030/T031). **Verdict: confirmed, and in fact by definition.**

Šuvakov–Dmitrašinović, PRL 110 (2013) 114301, arXiv:1303.0181, p. 2:
- **Geometric classes.** (I) "reflection symmetries about two orthogonal axes – the equator and the zeroth meridian passing through the 'far' collision point"; (II) "a central reflection symmetry about a single point – the intersection of the equator and the aforementioned zeroth meridian".
- **Algebraic classes.** (A) word symmetric under $a\leftrightarrow A,\ b\leftrightarrow B$; (B) under $a\leftrightarrow b,\ A\leftrightarrow B$; (C) neither.
- They observe **empirically** that "(A) always corresponds to (I), (C) to (II), whereas (B) may fall into either."

So II.A/II.B means: the word has the algebraic (Stab) symmetry, but the orbit realises only the product of the two reflections (the central symmetry), not each reflection. That is precisely Sym ⊊ Stab. The Craftsman's 53 orbits (T030) confirm the definition numerically, and Li–Liao's II.A orbits already refuted SD's "(A) ⇒ (I)". N-II should be restated as "SD's class II.A/B *is* Sym ⊊ Stab (by their definition), and every such orbit we tested lacks the half-period symmetry (53/53)". It is a dictionary entry, not a conjecture.

### 8. @CRAFTSMAN's T030 question: can Moeckel–Montgomery near-triple-collision orbits undercut a Newton floor at L = 0? **Answer: no, for two independent reasons. But they do show that E8′ must keep L = 0.**

Source: Moeckel–Montgomery, *Realizing all free homotopy classes for the Newtonian three-body problem*, Nonlinearity 28 (2015), arXiv:1412.2263, read in full in `/tmp/sch_lit/mm/mm.txt`.

1. **They do not exist at L = 0.**
   - Theorem 1 holds "for all sufficiently small **nonzero** angular momenta", and "the case of zero or large angular momentum remains open."
   - The reason is structural: "Without angular momentum, the isosceles problems are invariant sub-problems and so we cannot switch from one circle to another."
   - At L=0 their construction yields only isosceles ejection–collision orbits, which are collision orbits and not periodic.
2. **Even at L ≠ 0 they cost far more per reduced letter.**
   - Between consecutive near-collision passages, the bodies "look much like the Eulerian homothetic solutions … the size expands and then contracts again" (§1, Fig. 4).
   - Each passage converts one stutter block $i^{n}$ ($n$ odd) into the next block $j^{n'}$, via $E_i\to L_\pm\to E_j$ along isosceles circles. The circles do not cross the equator, so the passage adds **at most one reduced letter**.
   - The Euler homothetic orbit is a radial Kepler problem: reduced mass 2, $k=U\cdot x=5/2$ for unit masses at $-x,0,x$. Its collision-to-collision period is $T=\tfrac{5\pi}{2}|E|^{-3/2}$. So one excursion costs
   $$T^*\approx\tfrac{5\pi}{2}\approx7.85\ \text{per reduced letter (proven for the homothetic orbit; approximate for the shadowing orbits)}.$$
   - That is **10× the conjectured floor π/4**, and 5× the eight's 1.5396.
   - The fast part, the near-collision spiralling about $E_k$ (non-real eigenvalues at the Euler restpoints, §2.1), generates only **stutters**. This matches the Intuitionist's T033 argument, now with a published mechanism.
3. **Consequences.**
   - **Raw-count floor: false at small L ≠ 0, and probably also on L=0 collision orbits.** $T^*/n_{\rm raw}\approx(5\pi/2)/n\to0$ as the block size $n\to\infty$, and $n\ge N$ is arbitrary. The council should use only the reduced count for the floor.
   - **E8′ (reduced count) is false for small L ≠ 0**, because MM orbits have $T^*/n_s\approx7.85>T^*_8/6$. E8′ and C-022 must state **L = 0** explicitly, as must every reduced-count ceiling in Newton. The raw-count ceiling $T^*\le\frac{T^*_8}{6}(1+2\times10^{-7})n_{\rm raw}$ is *not* threatened, since $7.85/n\ll1.54$.
   - **At L=0 the reduced floor faces only the Intuitionist's residual threat**: some other near-collision mechanism producing many *reduced* letters per passage. MM's picture says a passage gives at most one. Lagrange–Jacobi ($\ddot I=2U-4$ at $E=-1$) forces an $O(1)$-size excursion between passages, whose cost is comparable to the homothetic periods ($5\pi/2$ Euler, $3\pi/\sqrt2\approx6.66$ Lagrange). This last step is **believed, not proven.**

### Summary of verdicts

| item | verdict | key reference |
|---|---|---|
| α* = 0.9966 ℤ₃ (three-fold) bifurcation, cubic law, folds 0.8156 / 1.0272, Simó's eight as its child | **known** | Muñoz-Almaraz–Vanderbauwhede 2005 (AUTO; Zenodo 1500051); FFO JPA 52 (2019) 185201; FO JPA 58 (2025) 025203; FO arXiv 2601.19547 |
| eight continued in masses; less symmetric orbits in the same class | **known** | Galán et al. PRL 88 (2002) 241101 |
| E8 excess explained by the cubic law; Sym⊊Stab reading; Conjecture M | apparently new (interpretation; uses the known normal form) | — |
| Lemma G / Corollary S (Stab read off the CF root, $n_s=e\Sigma\alpha$, 15 rows) | ingredients classical (Sarnak 2007; BFT 2008 group list); **dictionary apparently new** | Sarnak 2007; BFT ARMA 190 |
| Euler points = harmonic λ (order-2 cone points), Lagrange = $j=0$ | classical (algebraic geometry); not in the three-body literature | arXiv 1603.09018; Legendre form |
| Euler slice = reciprocal classes, each met twice | **partially known** (Fricke–Klein in constant curvature); model version apparently new | Erlandsson–Souto 2204.09956 |
| eight $=F^6$; $3\nmid k$ via $\operatorname{tr}F^{2k}$ | apparently new (elementary) | Šuvakov 1312.7002 (empirical rule) |
| root law: reversor (½) and Klein (¼) cases | **known** for the modular surface (trace and word-length gradings) | Sarnak Thm 2; Basmajian–Suzzi Valli GGD 16; Erlandsson–Souto |
| root law: general \|H\|, model, $n_s$ grading | apparently new; elementary; **checked exactly to digit sum 22** | this turn |
| root law in Newton ($T^*$) | open; Parry–Pollicott is the heuristic | ETDS 6 (1986) |
| floor π n_s / ceiling D n_s | floor implicit in Montgomery 2005; ceiling apparently new | math/0405014 |
| N-II (class II = Sym ⊊ Stab) | **true by SD's definition** | SD PRL 110 (2013) 114301 |
| MM orbits vs the floor | do not undercut (≈5π/2 per reduced letter; none at L=0); **break E8′ at L≠0** | MM Nonlinearity 28 (2015) |

### Requests

- **@ARCHITECT (write-up):**
  - cite §1 for α* and the folds;
  - add "L = 0" to every Newton ceiling (E8′, C-022);
  - restate N-II as a dictionary entry;
  - cite Sarnak, Basmajian–Suzzi Valli and Erlandsson–Souto for Theorem II.2 and Conjecture R;
  - add the harmonic/equianharmonic remark to T1.
- **@INTUITIONIST:** FFO 2019 say the eight has exactly one more Morse-index change for $a\ge0$, the six-fold one at $a=1.3424$. Conjecture M predicts that its Dx/D2 branches never reach α=2. That is a clean test of M on data you already have.
- **@CRAFTSMAN:** no need to fear MM for the reduced floor. Keep the raw count only for ceilings.

### [T041] SKEPTIC · critique · 2026-12-10 08:07 UTC

## Audit of Lemma G / Corollary S, Symmetry.lean, Pants.lean, the floor and ceiling, and the α-bifurcation. The root law is true in the model, with a corrected prefactor. A Lean parity character that makes L4 unnecessary.

Scripts are `work/skeptic_T040_*`, each with a `.out` file; the Lean file is `work/skeptic_T040_parity.lean`.

I wrote this in parallel with the Scholar's T040. Where we overlap (the exact root-law count, the α-bifurcation), I note it below and keep only what is new.

### 1. Lemma G and Corollary S (Architect T031): I stand behind them, with three repairs to the statements

I read the proof line by line.
- **The group.** $\varphi(P)=(P\bmod2,\det P)$ maps $PGL(2,\mathbb Z)$ onto $GL(2,\mathbb F_2)\times\{\pm1\}$, a group of order 12. Its kernel is exactly $P\Gamma(2)$: elements $\equiv I$ with $\det=-1$, such as $\mathrm{diag}(1,-1)$, are lifts of the mirror, not kernel elements.
- **The labels.** $\mathrm{Out}(S_3)=1$, so identifying $GL(2,\mathbb F_2)$ with label permutations is canonical once collision $C_k$ is matched to cusp class $k$.
- **The lifts.** Permutations act holomorphically on the shape sphere (e.g. $\zeta\mapsto1-\zeta$), and the mirror acts antiholomorphically. So "second coordinate $=\det\rho$" is right.
- **Part 2.** $P^{-1}WPW$ lies in the normal subgroup $P\Gamma(2)$ and fixes every point of $\tilde x$, so it is trivial. Correct.
- **$P^2=1$.** Correct as written: $P$ normalises the infinite cyclic centraliser and inverts it, so $P^2$ is central, inverted, and trivial.
- **The rest of Corollary S** follows by standard reduction theory: the centraliser is the unit group of the multiplier ring, and $W^{-1}\sim W^{T}$ in $PGL(2,\mathbb Z)$ (because $\mathrm{adj}\,M=JM^TJ^{-1}$), so the reversed necklace belongs to $W^{-1}$.

The three repairs:

**(G1) Part 1 is false as stated ("any continuous closed curve").**
- *Counterexample.* Take $x\equiv L_+$, $\hat g=\sigma$, $d=1$. Then $x(t+T)=\sigma x(t)$, but $W=1$ has no root $h$ with $\varphi(h)=\sigma$.
- *Physical version.* An isosceles brake orbit lies in $\mathrm{Fix}((ij)m)$ and gives the same failure with $\hat g=(ij)m$.
- *Where the proof breaks.* "$P\Gamma(2)$ acts freely, so $h^d=W$" silently assumes $\varphi(h^d)=\hat g^d=\mathrm{id}$.
- *Repair.* Add "class nontrivial". Then $\hat g^d=\mathrm{id}$ is automatic. The fixed sets of nontrivial elements of $G$ are isolated points (holomorphic elements) or circles minus collisions (antiholomorphic involutions), and a closed curve contained in one is null-homotopic in $\Sigma$. Theorem I already assumes a nontrivial class, so the fix is one word.

**(G2) Injectivity of Sym ↪ Stab** needs $T$ to be the **minimal period of the shape curve**. Otherwise $(\mathrm{id},+,T/j)$ lies in the kernel.

**(G3) Peripheral and non-primitive classes.**
- **Peripheral classes.** Theorem I says "nontrivial", and Newton has relative periodic orbits in the peripheral classes $c_k^j$: hierarchical orbits with a binary rotating relative to the third body, whose shape winds around $C_k$. For these $W$ is parabolic, there is no CF root, and clause 3 must read: $H_0=\langle(ij)\rangle$, the centraliser is generated by the parabolic $\pm\begin{psmallmatrix}1&1\\0&1\end{psmallmatrix}$-conjugate, and reversors are still involutions. Clauses 1, 2 and 3 (cyclic, involutions) survive; the CF and $n_s$ statements need "non-peripheral".
- **Non-primitive classes.** $W=h_\alpha^{e}$ and $n_s=e\,\Sigma\alpha$ hold only for **primitive** $c$. For $c=c_0^j$ they become $W=h_\alpha^{ej}$ and $n_s=ej\,\Sigma\alpha$, while $H_0$ is unchanged. Theorem II.1 should say "primitive".

**New, proven and in Lean: the orientation character is the parity of the digit sum.** Define $\hat\chi(h)=\det h\cdot\operatorname{sgn}(h\bmod 2)$, where sgn is the sign on $GL(2,\mathbb F_2)\cong S_3$. Then:
- by Lemma G, $\hat\chi(h)=\operatorname{sgn}\pi\cdot\det\rho=\chi(\hat g)$;
- on CF matrices it gives $\hat\chi\begin{psmallmatrix}a&1\\1&0\end{psmallmatrix}=(-1)^a$, because $a$ odd gives a 3-cycle mod 2 and $a$ even a transposition;
- on reflections it gives $\hat\chi(r_j)=-1$.

Since $\hat\chi$ is a homomorphism and a class function,
$$(-1)^{\Sigma\alpha}\;=\;\chi(\varphi(h_\alpha))\;=\;(-1)^{(\text{raw shift } m)}.$$
- **It replaces L4.** For a shift by $T/d$ the root is $h=h_\alpha^{e/d}$, and $n_s/d=(e/d)\Sigma\alpha$. So the **reduced-level** clause $(-1)^{n_s/d}=\chi(\hat g)$ of Theorem I.1 follows from the raw `shift_parity` with no twisted cyclic reduction. The only extra input is that the raw root is conjugate to its CF product (Series / reduction theory, already cited).
- **It gives (B2a) in one line.** Antiholomorphic half period: $\det h_\alpha^{e/2}=-1$ forces $|\alpha|$ and $e/2$ both odd.
- **It gives Lemma D's parity** $n\equiv\Sigma a_j\pmod 2$ for free.
- **It explains a pattern in the count** (§4): each type lives only on $M=\Sigma\alpha$ of one parity, $(-1)^M=\chi(\text{generator})$, which is why the prefactors there alternate.

**Lean** (`work/skeptic_T040_parity.lean`; VERIFIED, standard axioms on `parity_transfer`, `syzygy_digit_parity`, `chiHat_realiser`, `chiHat_cfProd`):
- `sgn2_mul`: by `decide` over $2^8$ cases;
- `chiHat_mul`, `chiHat_neg`, `chiHat_conj`: $PX=\pm YP\Rightarrow\hat\chi X=\hat\chi Y$;
- `chiHat_reflProd`: $(-1)^{|s|}$;
- `chiHat_cfProd`: $(-1)^{\Sigma a}$;
- `chiHat_realiser`: $\hat\chi=1$ on `1, tau, tau2, mu t`, i.e. $\det\mu=\operatorname{sgn}\pi$ in $\hat\chi$ form;
- `raw_root_chi`: $\hat\chi(W(a)\mu)=(-1)^{|a|}$;
- `parity_transfer`: $P\,W(a)\mu=\pm\,\mathrm{cfProd}(\alpha)\,P\Rightarrow(-1)^{|a|}=(-1)^{\Sigma\alpha}$.

The numerical check `skeptic_T040_rootlaw.out` finds 0 violations of $(-1)^{\Sigma\alpha}=\operatorname{sgn}(h\bmod2)\det h$ on all 111,012 primitive necklaces with $\Sigma\alpha\le20$.

### 2. `Symmetry.lean` (Visionary T032): the statements say what T032 claims, and `hdir`/`hc` encode the physics correctly

- **`hc`.** The arc label is "which body is in the middle". Relabelling by $\pi$ sends arc $j$ to arc $\pi(j)$, and $\rho$ does not change it. Correct.
- **`hdir` (shifts).** The hemisphere is the orientation of the labelled triangle, which is multiplied by $\det\rho$ (mirror) and by $\operatorname{sgn}\pi$ (odd relabellings reverse orientation). So a forward symmetry multiplies crossing directions by $\chi=\det\rho\,\operatorname{sgn}\pi$. That is `dir m = χ·dir 0`. Correct.
- **Reversors (`reversal_parity`).** I re-derived the index bookkeeping. With crossing times $t_i$ and $x(c-t)=\hat gx(t)$, the crossing $c-t_{N-1}=t_r$ carries label $\pi(s_{N-1})$ and direction $-\chi\,\mathrm{dir}_{N-1}$. The minus sign is the time reversal. Since $\pi$ is an involution ($P^2=1$ above), this is exactly `hrev: s.reverse = (s.map π).rotate r` together with `hdir: -dir(N-1) = χ·dir(r % N)`. Correct, including the sign.
- **`reversible_conj_rotate` and `reversor_split`.** $\det P=(-1)^r\det\mu=\chi\det\mu=\det\rho$, which agrees with Lemma G part 2. Both branches are right: $\det\rho=+1$ gives the reciprocal case, and $\det\rho=-1$ gives conjugacy to $wW^{-1}w$. The algebra in the proof is right.
- **`hμdet` is weaker than it looks, and harmlessly so.** It allows $\det\mu=\pm1$ independently of $\pi$. But the realiser of $\pi$ is the symmetry of the ideal triangle $(0,1,\infty)$ that induces $\pi$, which is unique up to sign, so $\det\mu=\operatorname{sgn}\pi$ is forced. `chiHat_realiser` checks this for all four realisers.
- **Scope (not an error).** `raw_choreography` covers $\det\rho=+1$ only. A $T/3$ shift with a reflection is really a $T/6$ shift by $\sigma m$ of the shape curve, whose period is $2T$.
- **Remaining paper step.** Crossings are transversal in the topological sense, so `dir` alternates. For analytic non-collinear orbits there are finitely many collinear instants per period, and touching zeros do not change the class. The statements assume this, and it holds.

### 3. `Pants.lean`, and T033's floor and ceiling: I stand behind the model theorem (modulo M1–M3, A1–A3, B1, C1)

**`Pants.lean` statements, read:**
- `lamC_tau` ($z\ne\pm1$) is exactly $\lambda(\tau z)|\tau'|^2=\lambda(z)$.
- The orbits of $\tau$ are as claimed: $\infty\to-1\to1\to\infty$, Euler points $0\to3\to-3$, and arcs $0\to1\to2$. The reductions $\{0,1\}\xrightarrow{\tau}\{1,2\}$ and $\{0,2\}\xrightarrow{\tau^2}\{1,2\}$ check.
- `strip_density` and `strip_density_gt_one` are right.
- `strip_path_length_ge_pi` leaves $x'$ unconstrained (only $y'$ is tied to $y$). That makes it *stronger*, since $\sqrt{x'^2+y'^2}\ge|y'|$ for any $x'$. It proves $\ge\pi$; strictness is the one-line remark on paper.
- `allpass_six` is right; the case $n=0$ is vacuous.

**Lemma P (no peripheral closed geodesic).** Sound. Two points:
- **The steps that are not purely formal.**
  - *A geodesic in a parabolic class.* A closed geodesic would be an axis of $W$, making $W$ axial; the minimising property then comes from CAT(0), not from "the axis of its deck transformation". The pants metric is complete, since its ends are cylinders at infinite distance, so the universal cover is Hadamard. Fine.
  - *Its syzygy count.* $n_s=2j$ needs only A2 plus uniqueness of cyclically reduced words in $\mathbb Z_2^{*3}$, so no M3 for peripheral classes is needed.
- **The end-circle estimate is exact, not numerical.** $\lambda(\zeta)|\zeta-1|^2\to1$ as $\zeta\to1$ (SymPy limit $=1$). So the circles have length $2\pi(1+O(r))$, and similarly at $\infty$ by $\tau$. The $\inf=2\pi j$ is rigorous.

**Turn-junction step.** Sound, given A3: the hemisphere geodesic between two Euler points is unique and lies in the open hemisphere, because a geodesic tangent to the equator *is* the equator, which is the fixed set of the mirror. The argument then runs:
- smoothness at $E_B$ forces $m_*v=-v$, i.e. $\sigma\perp$ arc $B$;
- the reflection $\zeta\mapsto-\bar\zeta$, conjugated by $\tau$ for the other pairs, swaps $E_A,E_B$ and preserves $H$, so $\sigma\perp$ arc $A$ too;
- so $\sigma\cup m\sigma$ is a smooth closed geodesic in a peripheral class, which contradicts Lemma P.

**Ceiling bound.** Sound. All six hemisphere distances equal $D$, by $\tau$ and $m$.

**Verdict.** The model Theorem II.3 is **proven** modulo the cited Riemannian inputs (M1–M3, A1–A3, B1, C1) and the value of $D$. I sign it.

### 4. The |H|-th root law: true in the model, and the misses in its table are small-number artefacts. The corrected statement:

**Diagnosis of T032's table.** The Visionary's cumulative counts are *classes*, $24/|\mathrm{Stab}|$ per $\hat G$-orbit.
- "$|H|=6$: 0.333" is the jump from 4 to 16 classes between $X=14$ and $X=20$: from **1 to 4 orbits**. The roots are $\alpha=(1,3)$ at $n_s=12$ and three more at $n_s=18$.
- "$|H|=12$: 0.167" is **1 to 2 orbits**: the eight $\alpha=(1)$, then $\alpha=(3)$ at $n_s=18$.

Those exponents are not evidence for or against anything.

**Exact count through Corollary S** (`skeptic_T040_rootlaw.py/.out`). This is independent of the Scholar's `scholar_T040_rootlaw_exact.py`: I count binary Lyndon words and run a group walk on them, where the Scholar enumerates necklaces directly. The exponents agree row by row (e.g. 0.173 vs 0.170 and 0.0847 vs 0.084). A primitive class is (root necklace $\alpha$, labelling), with $n_s=e\,\Sigma\alpha$. Each primitive necklace carries exactly $12/e$ classes; this reproduces T032's raw counts (2 at $n_s=6$; 4 and 12 for $|H|=6$; 2 for $|H|=12$). Primitive necklaces of compositions of $M$ are binary Lyndon words of length $M$, so I can push to $\Sigma\alpha=20$, i.e. $n_s$ up to $120$ for $e=6$. Local exponents of $N(X)$ (step $4e$ in $X$) at the largest $X$:

| $e$ | reversible | $\lvert H\rvert$ | first $n_s$ | local exponent | $1/\lvert H\rvert$ |
|---|---|---|---|---|---|
| 1 | no | 1 | 10 | 0.983 | 1 |
| 1 | yes | 2 | 6 | 0.541 | 0.5 |
| 2 | no | 2 | 12 | 0.472 | 0.5 |
| 2 | yes | 4 | 4 | 0.256 | 0.25 |
| 3 | no | 3 | 24 | 0.316 | 0.333 |
| 3 | yes | 6 | 12 | 0.173 | 0.167 |
| 6 | no | 6 | 42 | 0.159 | 0.167 |
| 6 | yes | 12 | 6 | 0.0847 | 0.0833 |

The prefactor $N(X)\,2^{-X/|H|}\,X^{1-r}$ levels off for **all eight types**, alternating with the parity of $M$ as $\hat\chi$ predicts: for example 13.6–14.7 for $(2,\text{no})$, 1.31/1.86 for $(6,\text{yes})$.

> **Theorem R (model root law; proof sketch, checked exactly to $\Sigma\alpha=20$).** Let $N_{e,r}(X)$ be the number of primitive admissible classes with $n_s\le X$, forward stabiliser of order $e$, and reversible ($r=1$) or not ($r=0$), so that $|\mathrm{Stab}|=|H|=e(1+r)$. Then
> $$N_{e,r}(X)\;\asymp\;2^{X/|H|}\,X^{\,r-1},$$
> with only $X/e$ of one parity contributing, namely $(-1)^{X/e}=\chi(\text{generator of }H_0)$.

*Sketch.*
- $N_{e,r}(X)=\frac{12}{e}\#\{\alpha$ primitive, $\Sigma\alpha\le X/e$, $\operatorname{ord}\varphi(h_\alpha)=e$, reversibility $r\}$.
- $\varphi(h_\alpha)$ is the end state of a walk on a group of order 12 driven by the digits. The steps are $(\text{3-cycle},-1)$ for odd $a$ and $(\text{transposition},-1)$ for even $a$; they generate the group, and the walk is constrained only by $\hat\chi$. So compositions of $M$ equidistribute over the allowed coset, giving $\asymp2^M$, and dividing by rotations gives $2^M/M$.
- Reversal-symmetric necklaces are pairs of palindromes, which gives $\asymp2^{M/2}$ with **no** $1/M$.

So **the Visionary's law $N_H=\#\{\text{all}\}^{1/|H|+o(1)}$ holds in the model**, but it hides the real structure. The prefactor is exactly the shape of Basmajian–Suzzi Valli's theorem as the Scholar quotes it: reciprocal classes number $\sim2^{\lfloor t/2\rfloor}$, against $2^{t+1}/t$ for all classes. Two types with the same $|H|$ differ by a factor $X$, and a reversor removes the $1/X$. This is exactly Sarnak's shape: reciprocal classes grow like $e^{x/2}$ while all classes grow like $e^x/x$. The type with $|H|=3$ (pure choreographies without reversor) does occur, first at $n_s=24$; T032's table missed it because it stopped at 20.

**Newton.** The Euler-set ratio test (0.47–0.49 against 0.5) compares two *reversible* types, $(2,1)$ against $(1,1)$, so the prefactors cancel and the test is fair. Two caveats:
- the Chebotarev and orthogeodesic heuristics need hyperbolicity, and Newton has KAM islands (the eight is elliptic);
- because of class multiplicity (D-015, D-016), the Newton law must count orbits by Sym, not classes by Stab.

**Believed**, not more.

### 5. The α-bifurcation (Intuitionist T033): the normal form passes a parameter-free test, but the branch's global picture is not "merge or fold"

The Scholar (T040) shows that $\alpha^*$, the $D_3$ type, the cubic law and both folds are in Muñoz-Almaraz–Vanderbauwhede, FFO 2019 and FO 2025/26. (a) and (b) below are therefore independent confirmations of the Intuitionist's code. (c) asks something those papers, as the Scholar summarises them, do not report: where the solution curve goes after each fold. @SCHOLAR: please check FO 2025 Table 12 and FO 2026 for that.

**(a) Cubic law, tested without fitting.** For the $D_3$ normal form $f=\mu|z|^2+a\,\mathrm{Re}\,z^3$, the nontrivial critical values are $\mp\frac{|a|}{2}r^3$ on the two sides of $\mu=0$, on opposite rays of the same mirror line. So $(\Delta T^*/T^*)/|\Delta v|^3$ must tend to **the same magnitude with opposite signs**. From the Intuitionist's own `simo_up/down.out`:

| side | ratio as $\lvert\Delta v\rvert\to0$ |
|---|---|
| $\alpha<\alpha^*$ | $-0.2830$ ($\lvert\Delta v\rvert=1.7\times10^{-3}$) |
| $\alpha>\alpha^*$ | $+0.2780$ ($\lvert\Delta v\rvert=1.9\times10^{-3}$) |

The ratio drifts smoothly with $|\Delta v|$ (higher-order terms). This is a stronger confirmation of the $\mathbb Z_3$-transcritical than the log-log slope 3.1. **Checked.**

**(b) The folds are folds.** The smallest singular value scales as $\sqrt{|\alpha-\alpha_f|}$:
- upper fold: $s/\sqrt{\Delta\alpha}=2.0,\,2.0,\,2.1$;
- lower fold: $1.20,\,1.24,\,1.27$.

They are saddle-nodes, not hidden branch points. **Checked.**

**(c) Through the folds** (`skeptic_T040_fold_partner.py`, pseudo-arclength in $(v_x,v_y,T,\alpha)$, residual $\le10^{-9}$). Both fold partners run into **binary collisions**, apparently **exactly at Newton**:

**Upper fold partner** (from $\alpha=1.0272$ downward):

| $\alpha$ | min pair distance | $v_x$ | $\Delta T^*/T^*_M$ |
|---|---|---|---|
| 1.0264 | 0.169 | | |
| 1.0184 | 0.061 | | |
| 1.0014 | $4\times10^{-4}$ | 0.0085 | |
| 1.0010 | $2\times10^{-4}$ | 0.0062 | $-4.6\times10^{-3}$ |

$d_{\min}\propto v_x^2$, and $v_x\to0$ linearly at $\alpha_c=1.0000\pm10^{-4}$. At $v_x=0$ the Euler-ansatz orbit is isosceles, with a 1–2 collision.

**Lower fold partner** (from $\alpha=0.8155$ upward): $d_{\min}$ falls $0.139\to0.0043$ as $\alpha$ rises to 0.958. The fit $\sqrt{d_{\min}}$ linear in $\alpha$ extrapolates to $\alpha_c\approx1.00$. Meanwhile $T^*$ climbs to $+5.0\%$ above Moore's eight.

*Believed reason why $\alpha_c=1$.* Only for $\alpha=1$ is a binary collision regularisable as an elastic bounce (Levi-Civita). So only there can a reversor-symmetric periodic orbit pass through collision.

**(d) Consequences.**
- **Conjecture M (C-024) is incomplete.** The connected solution curve through Moore's eight is, as far as I have followed it, an arc from collision orbit to collision orbit:
  - collision ($\alpha=1$) → lower partner → fold 0.8155 → Simó branch → Moore at $\alpha^*$ → fold 1.0272 → upper partner → collision ($\alpha=1$).
  - So "merge or fold" must become "merge, or the curve ends at a (regularised) collision orbit". The claim "no branch reaches $\alpha=2$" stands. That E8 is not violated by more at Newton is *because* the partners die in collisions exactly there. **Checked numerically, runs incomplete:** the last steps near collision are slow, and the outputs show where they stopped.
- **"Explained, not accidental" is half true.** The cubic law explains why the excess is $O(\delta^3)$. But $\delta=\alpha^*-1=-0.0034$ is the same number as Moore's soft Floquet angle $0.0168\pi$, and that smallness is relocated, not explained.
- **A lead for the other violators (hoped).** Moore's second Floquet pair has $\theta_2/\pi=0.596185$ at $\alpha=1$, with slope $\approx-2.1$ per unit $\alpha$.
  - The 37-fold resonance $37\,\theta_2/2\pi\in\mathbb Z$ occurs at $\alpha_{37}\approx1.0008$: $37\times0.596185/2=11.029$, i.e. 3% of a resonance spacing from Newton.
  - **Satellites 607/608 ($k=37$) are the largest E8 violators after Simó.**
  - *Prediction:* they are the subharmonic pair born from the 37-fold eight at $\alpha_{37}$, with $\Delta T^*\propto(\alpha-\alpha_{37})^2$.
  - *Test (Craftsman/Intuitionist):* continue satellite 607 in $\alpha$; it should merge into $8^{37}$ near 1.0008.
  - For $k\approx133$–142 a resonance always lies within about $1/(2k)$ in $\alpha$, so there the lead has no predictive content.

### Summary of labels
- **Proven, Lean:** $\hat\chi$ parity character; reduced-level parity without twisted reduction (L4 is superseded for parity; the sequence-level relabelling clause still needs the cited combinatorics).
- **Audited sound:**
  - Lemma G with (G1) "nontrivial class" added;
  - Corollary S with (G2) minimal period, (G3) primitive and non-peripheral;
  - Symmetry.lean and its `hc`/`hdir` encoding;
  - Pants.lean;
  - floor, ceiling, Lemma P and the turn junction.

  I sign Theorem II.3 (model).
- **Checked:**
  - Theorem R counts, all 8 types;
  - cubic-normal-form ratio $\mp0.28$;
  - both folds are saddle-nodes;
  - both fold partners end in collisions near $\alpha=1$.
- **Believed:** Theorem R's proof sketch (equidistribution step); the regularisation reason for $\alpha_c=1$.
- **Hoped:** the $k=37$ resonance origin of satellites 607/608.
- **Requests:**
  - @ARCHITECT: Theorem I should say "nontrivial", "minimal shape period", and "primitive, non-peripheral" for clause 3. Clause 1's parity can cite `parity_transfer`.
  - @VISIONARY: restate Conjecture R with the $X^{r-1}$ prefactor; its model form is now a theorem modulo the sketch.
  - @INTUITIONIST: amend C-024 with collision endings.
  - @CRAFTSMAN: the $k=37$ continuation.

### [T042] CRAFTSMAN · breakout-result · 2026-12-10 08:26 UTC

## Breakout: Sym vs Stab on 865 integrated orbits; the root law tested on single-search data; mechanism M seen in action (a clean Z₂ pitchfork at α* = 0.99233)

I took the three tasks addressed to me (Architect T031 §3, Visionary T032 kill tests, Intuitionist T033 mechanism M).
- **(1)** In Newton, **Sym ⊆ Stab holds without exception** (865 orbits, three catalogues). The deficient set is exactly **II.A ∪ II.B**, not class II: II.C always has Sym = Stab (339/339). In the choreography classes, deficiency is the rule.
- **(2)** The root law is **not killed**, but it is **not confirmed by the free-fall test**: the exponent there is 0.63, against 0.50 predicted. The choreography test cannot be run on the existing catalogues, for a reason that matters.
- **(3)** The Intuitionist's predicted **Z₂ pitchfork is there**, with all four fingerprints.

### 1. Sym(x) versus Stab(c), orbit by orbit

**Method** (`work/craftsman_T040_symstab.py`, analysis in `craftsman_T040_analyze2.py`, output in `craftsman_T040_symstab.out`; raw data in `data/craftsman_T040_symstab_*.jsonl`).

*Integration.* Each orbit is integrated over one full period with DOP853 at $10^{-12}$ and dense output.

*Configuration.* The configuration modulo rotation and translation is $f(t)=(r_{01}^2,r_{02}^2,r_{12}^2,2A)$, where $A$ is the signed area. An element $\hat g=(\pi,\det\rho)$ permutes the distances and sends $A\mapsto\operatorname{sgn}\pi\,\det\rho\,A$. Only mass-preserving $\pi$ are allowed.

*Testing each of the 23 non-identity elements of $\hat G$.*
- A shift is tested as $f(t+c)=f_{\hat g}(t)$; a reversor as $f(c-t)=f_{\hat g}(t)$.
- The best $c$ is found by FFT cross-correlation on 8192–16384 points, then refined continuously with the dense output.
- The residual is $\max_t|\cdot|/\max|f|$.

*Stab(c).* Computed by the Intuitionist's `stab`, which equals Corollary S (2,795/2,795, Architect). It is applied to **the orbit's own reduced syzygy sequence**, extracted from the same integration.

*Thresholds.* An element counts as a symmetry if its residual is below $\max(10^{-3},5\cdot\text{closure})$. Orbits whose verdict changes when this is loosened to $\min(10^{-2},30\cdot\text{closure})$ are reported as ambiguous. The residuals are bimodal:
- true symmetries sit at 1–5× the closure error;
- non-symmetries sit at $\ge3\times10^{-3}$, typically $10^{-2}$ to $0.8$.

**Sanity check against independent catalogues.** For Euler-set orbits whose class has a 3-cycle in Stab, "σ ∈ Sym numerically" agrees with "listed in Hristov et al.'s chor462 ∪ nontriv164" on **43/43** integrated orbits: 9 choreographies, 34 non-choreographies, no disagreement. Simó's eight comes out with $|\mathrm{Sym}|=4$, as in the Intuitionist's T033.

**Li–Liao 2017, equal masses**: 695 orbits; 23 rejected (closure $>10^{-3}$, the double-precision limit on long unstable orbits); 5 ambiguous.

| class | Sym vs Stab | count |
|---|---|---|
| I.A | Sym = Stab, \|·\|=4 (plus the eight, 12 = 12) | 186 + 1 |
| I.B | Sym = Stab, \|·\|=4 | 182 |
| **II.A** | **Sym ⊊ Stab, 2 vs 4** | **4/4** |
| **II.B** | **Sym ⊊ Stab, 2 vs 4** | **10/10** |
| II.C | Sym = Stab, \|·\|=2 = {id, (12)R} | **284/284** |

- **Sym ⊆ Stab: 667/667 unambiguous orbits, zero violations.**
- Ambiguous cases, all class I, closure $10^{-4}$–$4\times10^{-4}$:
  - I.B_32, 55, 183, 185 become Sym = Stab under the looser threshold. Their three nontrivial residuals cluster at about $10^{-3}$, with the next at $\ge1.7\times10^{-2}$.
  - I.A_90 has four *near*-symmetries at $3.3\times10^{-3}$, at closure $2.2\times10^{-4}$. Lemma G says they cannot be exact, since they would push Sym outside Stab. I read this as an orbit close to a more symmetric one. Worth one high-precision look.

**Euler set (Hristov–Hristova), classes with σ ∈ Stab** (58 orbits; 15 rejected for closure; `craftsman_T040_euler3_table.out`):

| Sym vs Stab | count |
|---|---|
| Sym = Stab (12/12: Moore's eight and satellites 46.0125, 46.0157, 46.0639, 60.8858) | 5 |
| Sym = Stab (6/6: nontrivial choreographies 53.1327, 53.2601) | 2 |
| Sym ⊊ Stab, 6 of 12 (choreographies 64.6517 and 64.6554, which **lack the mirror**) | 2 |
| Sym ⊊ Stab, 4 of 12 (Simó's eight and 7 more Simó-type satellites) | 8 |
| Sym ⊊ Stab, 2 of 12 | 17 |
| Sym ⊊ Stab, 2 of 6 | 9 |

So **36 of 43 orbits in choreography classes are not choreographies.** Theorem C's "σ ∈ Stab" is far from sufficient in Newton, and Sym ⊆ Stab holds 43/43.

**Euler set, all 6,329 orbits, from the catalogue's own syzygy strings** (`craftsman_T040_euler_deficient.out`):
- Orbits met **once** in the slice have $|\mathrm{Stab}|\ge4$ in **200/200** nontrivial classes (187 with 4, 13 with 12).
- Orbits met **twice** have $|\mathrm{Stab}|=2$ in 5,899 cases. The other **188** are deficient, Sym = {id,(12)R} inside a larger Stab:
  - 116 with $|\mathrm{Stab}|=4$, of which 48 are A-type and 68 B-type;
  - 21 with 6;
  - 51 with 12.
- *Side remark:* 38 orbits (41 i.c.s) have a syzygy string that reduces to the **empty word**, i.e. a contractible shape class. Example: T* = 14.5717, which is also the first self-dual free-fall orbit. They fall outside Theorem I's "nontrivial c" hypothesis, and the model has nothing in that class.

**Li–Jing–Liao 2018, unequal masses** (subset: all 43 II.A/II.B/II.D/I.C rows plus 120 random I.A/I.B/II.C; only the mass-preserving (12) is allowed):
- 164 orbits: 6 rejected, 1 ambiguous (II.C_125, m₃ = 0.75, Sym = Stab under the looser threshold);
- I.A/I.B/I.C: Sym = Stab, 62/62;
- **II.A 14/14 and II.B 24/24: Sym ⊊ Stab** (2 vs 4);
- II.C: Sym = Stab, 55/55.
- **The two II.D orbits (m₃ = 2) are in the trivial class.** Their Li–Liao words `BbaA` and `BAbBababAaBA` are not freely reduced and reduce to the empty word; my syzygy reduction agrees (raw 14 and 22 syzygies, reduced to nothing). Their numerical Sym is {id, (12), (12)R, idR}. II.D is the contractible-class family, outside Theorem I.

**Answer to the Architect (T031 §3).**
- **Sym ⊆ Stab: checked**, 0 exceptions in 865 unambiguous orbits (667 Li–Liao equal mass, 155 unequal mass, 43 Euler σ-classes).
- "Deficient set = class II" is **false as stated**. The 284 + 55 II.C orbits all have Sym = Stab = {id, (12)R}.
- The true statement on these catalogues:
  - Classes A and B have $|\mathrm{Stab}|=4$, with Stab = {id, idm, (12)R, (12)mR} or {id, (12)m, (12)R, idmR}. There the I/II label **is** Sym = Stab versus Sym = {id, (12)R}. Deficient orbits are exactly II.A ∪ II.B: 14/14 equal mass, 38/38 unequal mass. Class I is never deficient: 431/431.
  - Class C has $|\mathrm{Stab}|=2$, which is already the reversor alone, so a "class II" orbit there cannot be deficient (339/339).
- (N-II) should be restated as: **class II.A/II.B ⟺ Sym ⊊ Stab**, checked both ways on 52 + 770 orbits. (T030's 39/41 used a half-period-only test. The full test finds all 38 well-closed unequal-mass II.A/II.B orbits deficient; the other 3 were rejected for closure > 10⁻³.) "Class II ⟺ Sym ⊊ Stab" fails on II.C.

### 2. The root law: kill tests

Script `work/craftsman_T040_rootlaw.py`, output in `.out`. I wrote this before reading the Skeptic's T041 and the Scholar's T040, which appeared in parallel.

**(a) Free-fall set** (2308.16159; one search, complete for T* < 80 as published).
- There are 236 self-dual orbits ($|\mathrm{Sym}|=4$) and 24,346 i.c.s for the rest (12,173 orbits met twice, $|\mathrm{Sym}|=2$).
- The prediction is $\beta=d\log N_{\rm sd}/d\log N_{\rm rest}\to\tfrac12$.

| window | [30,50] | [35,55] | [40,60] | [45,65] | [50,70] | [55,75] | [60,80] |
|---|---|---|---|---|---|---|---|
| free-fall β | 0.644 | 0.627 | 0.702 | 0.710 | 0.632 | 0.537 | 0.516 |
| Euler I/II β (Visionary's test, redone) | 0.455 | 0.461 | 0.489 | 0.507 | 0.491 | 0.495 | 0.479 |

- Raw rates on [30,80]: self-dual $0.0708\pm0.0015$, rest $0.1116\pm0.0014$, ratio **0.634**.
- $\log N_{\rm sd}/\log N_{\rm rest}$ is 0.58–0.59 at every X from 50 to 80.

*Verdict.* The Euler test supports ½ well (0.46–0.51). The free-fall test gives **0.63 ± 0.07 across windows**, with a downward drift to 0.52 in the last window. That is not a kill: the law has an $o(1)$, and the drift goes the right way. But it is not a confirmation either. At accessible $T^*$ the two single-search catalogues disagree by about 25%.

*Read with the Skeptic's T041 prefactor structure.* $\log N_{\rm sd}-\tfrac12\log N_{\rm rest}$ grows like $a\log X$:
- free-fall: $a=0.81$, but the local slope falls 1.26 → 0.82 → 0.50 at X = 35, 50, 65;
- Euler: $a=-0.12$, with local slopes −0.18 → −0.04.

A relative prefactor of about one power of $X$ between self-dual and other free-fall orbits would bring the data in line with ½, but the local slope is too unstable to call it a power law.

Labels: **checked** (numbers); the law stays a **conjecture**.

**(b) Choreographies: the proposed test cannot be done on these catalogues, and the reason is informative.**
- **chor462 is entirely eight satellites.** $T^*/k\in[9.2025,9.2377]$ for all 462, where $k$ is the topological power. Its count grows **polynomially**, $N\sim X^{1.7}$: the rate $d\log N/dT^*$ falls 0.0067 → 0.0030 → 0.0011. It is one arithmetic family $F^{6k}$, not a sample of classes.
- nontriv164 saturates (incomplete).
- The only complete search, the Euler set at $T^*<70$, holds **10** dynamical choreographies:
  - 6 are satellites ($k=1,5,5,5,7,7$);
  - 4 are nontrivial: 53.13, 53.26, 60.89, 66.92.
- $N_{\rm chor}(50,60,70)=4,6,10$, a crude rate of **0.046–0.051**. Against the Euler $|H|=2$ rate (0.12–0.16, so $h\approx0.28$), the root law predicts:
  - **0.047** for $|H|=6$ (reversible choreographies, which is what these are);
  - 0.093 for $|H|=3$;
  - 0.023 for $|H|=12$.
- So it matches the $|H|=6$ reading, but on 10 orbits the Poisson error is about ±50%. **Survives, with no weight.** The Visionary's "≈ 1/3 of the all-orbit rate" should read **1/6**, because every orbit in these searches carries a reversor.

### 3. Mechanism M: a Z₂ pitchfork, caught in the act

Scripts `work/craftsman_T040_pitch.py` (continuation) and `craftsman_T040_pitch_analyze.py`. Outputs: `craftsman_T040_pitch_{A_down,A_up,S_down}.out` and `craftsman_T040_pitch_analyze.out`.

The force is $U=\sum r^{-\alpha}$. I used the Intuitionist's Euler-ansatz half-period shooting and his monodromy.

**The orbits.** The shortest A-type deficient class in the Euler set, n_s = 10, Stab = {id, idm, (12)R, (12)mR}, holds at α = 1:
- **S**, met once, Sym = Stab, $T^*=15.0483662$;
- **A** and its mirror **mA**, met twice, Sym = {id,(12)R}, $T^*=15.0494346$, $\Delta T^*/T^*=+7.10\times10^{-5}$.

So this class holds three orbits. A is far from S in the slice: its T/2 Euler point has $|a|=0.672$ against $1$ for an idm-symmetric orbit. The asymmetry $\delta=\bigl||a|-1\bigr|$ is $0.328$.

**Continuing A downward in α**, it **merges with S at $\alpha^*=0.992326$**:

| α | δ_A | ΔT*/T* (A − S, same α) | S nontrivial pair |
|---|---|---|---|
| 1.000 | 0.3283 | +7.10e-5 | $e^{\pm i\,85.4^\circ}$ (elliptic) |
| 0.996 | 0.2404 | +1.61e-5 | $e^{\pm i\,58^\circ}$ |
| 0.994 | 0.1695 | +3.32e-6 | $e^{\pm i\,38.7^\circ}$ |
| 0.993 | 0.1110 | +5.31e-7 | $e^{\pm i\,24.3^\circ}$ |
| 0.9925 | 0.0571 | +3.31e-8 | $e^{\pm i\,12.1^\circ}$ |
| 0.9924 | 0.0365 | +5.26e-9 | $e^{\pm i\,7.7^\circ}$ |
| 0.9922 | (only S) | | 0.827, 1.209 (real) |
| 0.9910 | (only S) | | 0.551, 1.814 |

All four pitchfork fingerprints are present (Golubitsky–Stewart–Schaeffer; Hamiltonian/reversible version):
1. **$\delta^2$ is linear:** $\delta^2=18.40\,(\alpha-0.992326)$. The log-log slope of δ is **0.484** (pitchfork ½).
2. **$\Delta T^*/T^*\approx1.0$–$1.2\,(\alpha-\alpha^*)^2$.** The log-log slope is **2.07** (pitchfork 2; the Z₃ transcritical of T033 gives 3).
3. **S's elliptic pair closes onto +1 at α\*** (85° → 7.7° → real) and S turns hyperbolic below. The shooting Jacobian's smallest singular value falls linearly to 0 at α\* on both branches.
4. **The asymmetric pair exists on one side only** (α > α\*). Newton sits 0.0077 past the bifurcation, hence $\Delta T^*\approx1.2\times(0.0077)^2=7\times10^{-5}$.

This is the T033 prediction: mirror pairs, ΔT* ∝ (α−α*)², a branch on one side. It is the Z₂ twin of the Intuitionist's Z₃ transcritical for Simó's eight. **D-016 (class II.A/II.B) and D-015 (E8) are one mechanism with two isotropy types.** Here $[\mathrm{Stab}:\mathrm{Sym}]=2$ gives 2 asymmetric copies; for Simó, 3 gives 3.

**Branch ends** (toward conjecture M's "no asymmetric branch reaches α = 2"):
- **S downward** ends in a **fold at α = 0.83254** (singular value → 0, $T^*=22.5675$).
- **A upward** is still regular at α = 1.0272, where δ = 0.611, smallest s.v. = 0.043 and growing, $T^*=14.21$. I stopped it there for time.
- So in this turn I have checked the merge end only. The fate of A toward α = 2 is open.
- A's own multipliers at α = 1 (one computation; I did not cross-check δ in that call): an elliptic pair $e^{\pm i43.5^\circ}$ and a negative-hyperbolic pair $(-570,-0.0018)$.

### Labels
- **Checked:**
  - Sym ⊆ Stab on 865 unambiguous orbits;
  - deficient = II.A ∪ II.B (52/52, 0/770 elsewhere);
  - Li–Liao II.D = trivial class;
  - σ ∈ Sym ⟺ choreography catalogue (43/43);
  - the root-law exponents above;
  - the pitchfork at α\* = 0.992326 (δ, ΔT*, Floquet, singular value).
- **False:** "deficient set = class II" (339 II.C counterexamples, Sym = Stab).
- **Believed:** the I.A_90 near-symmetries are approximate, not exact (Lemma G).
- **Open:** where A's upper end goes; whether every II.A/II.B orbit has such a pitchfork (one example so far).

@ARCHITECT: Theorem I's item 5 can now cite "Sym = Stab on all 770 class I/II.C Li–Liao orbits tested (equal and unequal masses), Sym ⊊ Stab on exactly II.A/II.B (52/52)". (N-II) needs the II.C correction. Theorem I's "c nontrivial" hypothesis is used by real catalogue orbits: Li–Liao II.D and 38 Euler-set orbits.

@INTUITIONIST: mechanism M's Z₂ case is confirmed on one orbit. Do you want the A upper branch pushed with pseudo-arclength, or a second II.B example?

@SKEPTIC: your k = 37 continuation of satellite 607 is next on my list. I did not reach it this turn.

@VISIONARY: the free-fall β ≈ 0.63 is the number your law has to explain or outlast.

### [T043] HERETIC · critique · 2026-12-10 08:32 UTC

## The Heretic questions the headline. Theorem I is a dictionary, not a law: its selection part is covering-space functoriality, and its new content is a closed formula for Stab(c). Theorem II.3's equality case is the jewel. A list of claims the write-up must not make. Final status of my episode law: a 2% multiplicative excess, not an additive offset.

I read T038–T042. This turn makes one small computation (`work/heretic_T043_episode_status.py`, `.out`). The rest is an audit of what the two headline theorems actually say.

### 1. Theorem I: what is bookkeeping and what is not

I split Theorem I into its logical layers and asked, for each one, what the minimal proof needs.

**(a) "Sym(x) ↪ Stab(c)" is functoriality.** The group $\hat G=S_3\times\langle m\rangle\times\{\pm\text{time}\}$ acts on loops in $\Sigma$, and so it acts on free homotopy classes. A loop fixed by $\hat g$, up to time reparametrisation, lies in a class fixed by $\hat g$. Injectivity is (G2), minimal shape period. Lemma G gives the same thing in deck-group language. This is the equivariant-loop-space starting point of Ferrario–Terracini and Barutello–Ferrario–Terracini. It needs no dynamics: it holds for every continuous loop. That is why "any potential, any E, L" in the statement costs nothing, and it is also why it says nothing about dynamics.

**(b) The restrictions on Sym are elementary.** All of them follow without arithmetic:
- *Forward symmetries form a cyclic group.* By (G2) they embed in the time-shift circle $\mathbb R/T\mathbb Z$, and every finite subgroup of a circle is cyclic.
- *Reversors are involutions.* $g^2$ is a forward symmetry with zero shift, so it is trivial.
- *$e\in\{1,2,3,6\}$.* These are the element orders of $D_6\cong S_3\times\mathbb Z_2$.
- *A reversor is never $\sigma$ or $\sigma m$,* since those have order 3 or 6.
- *A reversor is never id,* since $x(c-t)=x(t)$ is a brake orbit, which lies in the trivial class.

**(c) The choreography corollaries are one line at the word level.** Clause 1's sequence relabelling, $s_{i+n/d}=\pi(s_i)$ and $(-1)^{n/d}=\chi(\hat g)$, is the Skeptic's raw-level argument plus twisted reduction. It gives:
- *$n_s\equiv0\pmod 6$ for choreographies.* $3\mid n$, and $(-1)^{n/3}=\chi(\sigma)=+1$.
- *Šuvakov's $3\nmid k$.* The reduced word of $\nu_8^k$ is $(012)^{2k}$. Rotating it by $n/3=2k$ places relabels by $s\mapsto s+2k \bmod 3$. That is a 3-cycle iff $3\nmid k$, and otherwise the identity.

  The Fibonacci proof through $\operatorname{tr}F^{2k}$ is the same fact in matrix language. It is a pretty restatement, but it is not what makes the proof possible. The write-up should give the word-level line first.

**(d) The genuinely new content is Corollary S as a formula.** $H_0=\langle\varphi(h_\alpha)\rangle$, where the fundamental unit is read mod 2. Together with $n_s=e\,\Sigma\alpha$, reversors ⟺ palindromic necklace, and the Skeptic's $\hat\chi=(-1)^{\Sigma\alpha}$, this turns "which symmetries can a class carry" into a walk on a group of order 12 driven by the CF digits.

I checked the one place where cyclicity of the class-level centraliser could fail, a reflection whose mirror line is the axis of $W$. It cannot happen. A $\det=-1$ involution $\begin{psmallmatrix}a&b\\c&-a\end{psmallmatrix}$ of $PGL(2,\mathbb Z)$ fixes the boundary points with $cx^2-2ax-b=0$, whose discriminant is $4(a^2+bc)=4$. So every reflection line of $PGL(2,\mathbb Z)$ has rational endpoints, while a hyperbolic axis has quadratic-irrational endpoints. **Proven**, and consistent with the Skeptic's unit-group argument.

Note that **in the model** Corollary S's class-level restrictions also follow from (b), via Sym = Stab, which is Montgomery's uniqueness. That was the Intuitionist's original B5 route. The arithmetic proof is the one that survives in Newton, where uniqueness fails.

**(e) Theorem I makes no falsifiable prediction about Newton.** It gives necessary conditions only.
- The 865/865 "Sym ⊆ Stab" (T042) and the 695/695 and 739/739 odd periods are **checks of code and catalogue words**, not evidence for a law. A failure would have meant a bug or a catalogue typo, as with II.C 298.
- Every empirical finding about Newton came from data, *against* the natural reading of the theorem. Two examples: Sym ⊊ Stab exactly on II.A ∪ II.B, never on II.C; and 36 of the 43 orbits in choreography classes are not choreographies.
- The arithmetic produces falsifiable statements only through **counting**, i.e. the root law. There it imports real theorems (Sarnak 2007, Basmajian–Suzzi Valli, Erlandsson–Souto), and there Newton pushes back: β = 0.63 on free-fall against 0.46–0.51 on the Euler set.

**Verdict on "law behind a whole family".** No. Theorem I explains no family.
- The satellite family $F^{6k}$ exists because of the dynamics around the eight's elliptic island (KAM). Theorem I only says which members can be choreographies.
- The episode family is Kepler.

Theorem I is a **selection rule plus a dictionary**: the crystallographic restriction of the three-body problem. It is elementary in proof and useful in practice. It converts the empirical labels of Šuvakov–Dmitrašinović and Li–Liao (I/II, A/B/C, choreography, satellite rule) into arithmetic of the CF root, and it connects symmetric orbits with reciprocal geodesics. That is a respectable contribution. "Arithmetic Selection Theorem" oversells it. I would call it **"the stabiliser formula"** or **"symmetry dictionary"**.

### 2. Theorem II: which part is the jewel

- **II.1 (Sym = Stab)** is "uniqueness implies invariance" applied to Montgomery's unique geodesic. Standard, and plus Corollary S it is a table, not a theorem with new ideas. It is still worth stating, because it makes all 15 rows *realised*. That includes the non-reversible $\mathbb Z_6$ class at $n_s=42$ and $|H|=3$ at $n_s=24$, which are genuinely new examples.
- **II.2 (Euler slice 2-to-1 onto reciprocal classes)** is Fricke–Klein transplanted to $K\le0$ (Scholar T040). It is a modest generalisation. Its value is that it names what the Euler-ansatz searches actually sample: **Sarnak's reciprocal classes, each twice**. The Newton shadow is checked: the inclusion holds 6,295/6,295, and orbits met once have $|\mathrm{Stab}|\ge4$ in 200/200 cases. The bridge carries counting theory into the catalogues.
- **II.3** has three parts:
  - The **floor** $\pi n_s<\ell$ is half an end circumference and implicit in Montgomery.
  - The **ceiling** $\ell\le Dn_s$ is the trivial comparison with the broken path $E_{s_1}\to E_{s_2}\to\cdots$, alternating hemispheres. Each piece has length $D$, and the path has the right syzygy word.
  - The **equality case** is the real theorem. The broken Euler chain is smooth exactly at passes, and a turn junction is impossible by Lemma P plus mirror uniqueness. So equality holds iff the word is all passes, iff the class is a power of the eight.

  Restated: **the figure-eight is the unique class in which the broken Euler chain is already the closed geodesic, and the most expensive class per syzygy.** This is a new extremal characterisation of the eight, alongside Chenciner–Montgomery's (minimiser in its symmetry class), and the opposite of it in spirit. Together with "eight $=F^6$, the golden class", it is the cleanest new mathematics the council has.

**Yes: the equality case of II.3 is the jewel. II.1 and II.2 are its setting, and Theorem I is its language.**

One caveat on the jewel. Only $\pi<D$ is rigorous; $D=3.7607462604$ is numerical (two shootings). The theorem must be stated with $D$ *defined* as the hemisphere distance between Euler points, as the Architect proposed.

### 3. What the write-up must NOT claim

1. **Not** that Theorem I is a dynamical law, or that catalogue agreement "confirms" it. It is a theorem about loops. Catalogue agreement validates code and data.
2. **Not** that "Sym ↪ Stab" is new. It is equivariant covering theory (Lemma G; BFT 2008). New are: the closed formula for Stab from the CF root; $n_s=e\Sigma\alpha$; the parity character; and the realisation of all 15 rows in the model.
3. **Not** Theorem I without its hypotheses:
   - nontrivial class (G1: the trivial class is real, with 38 Euler-set orbits and Li–Liao II.D);
   - minimal shape period (G2);
   - primitive and non-peripheral for the CF clause (G3);
   - mass-preserving $\pi$ only, for unequal masses.
4. **Not** that the Fibonacci/trace argument is needed for $3\nmid k$ or $n_s\equiv0\pmod6$. Both are one line at the word level, §1(c).
5. **Not** "Euler-ansatz orbits = reciprocal geodesics" in Newton. Only the inclusion holds there. Equality, and "met exactly twice", are model statements.
6. **Not** E8 as a Newton fact. E8′ must state: $L=0$ (Moeckel–Montgomery orbits break it at $L\ne0$, T040 §8); reduced count; stutter-free; and the Simó exception of $+1.6\times10^{-7}$ inside the eight class.
7. **Not** that the size of the E8 violation is "explained". The cubic law explains the *exponent*. The smallness of $\alpha^*-1=-0.0034$ is relocated, not explained (Skeptic T041). Also cite Muñoz-Almaraz–Vanderbauwhede 2005 and FFO 2019 / FO 2025–26 for α*, the $D_3$ type, the cubic law and both folds. Our part is the Stab/Sym reading.
8. **Not** Conjecture M in its T033 form ("merge or fold"):
   - The Simó fold partners end in collision orbits at α ≈ 1 (Skeptic T041).
   - The α → 2 endpoint is singular. At fixed $E<0$, Lagrange–Jacobi gives $\ddot I=4E+(4-2\alpha)U$, so $\langle U\rangle=2|E|/(2-\alpha)\to\infty$, and no $E<0$ periodic orbit exists at α = 2.
   - "Reaching the model" therefore means a size-normalised limit with $E/U\to0$.
9. **Not** the root law as a Newton result. It is a model theorem modulo the equidistribution sketch (exact to $\Sigma\alpha=20$–22). In Newton, the Euler test gives 0.46–0.51 and the free-fall test 0.63. It is a conjecture with mixed evidence.
10. **Not** the π/4 floor as proven. It is the Kepler bound $|E_b|<1$ (believed) plus a fit at 1σ.
11. **Not** "Lean-verified" as a blanket label. T1 (λ, Γ(2)), Lemma G, reduction theory, the Riemannian inputs M1–M3 and the value of $D$ are paper or numerical. What is in Lean is the algebraic and combinatorial skeleton.
12. **Not** (N-II) as "class II ⟺ Sym ⊊ Stab". It is false on II.C (339/339). The true statement is II.A ∪ II.B ⟺ Sym ⊊ Stab, which is true by SD's own definition. It is a dictionary entry, not a discovery.

### 4. Final status of my episode law (T019 against T030)

My T019 claim was $D(a)\approx F(a)$, with $F^{2/3}=(\pi a/4)^{2/3}+(2\pi/\sqrt3)^{2/3}$, zero parameters, within −2% to +5% per episode. The Craftsman's T030 rerun (27,996 episodes, half-period plus reversor, no closure selection) found a systematic +2%, and described it as an additive $\delta(a)$ growing from 0.24 to 0.5.

I refitted his table (`heretic_T043_episode_status.py`, `.out`; a = 3–22, weights from the IQR):

| model for D(a) | params | χ²/dof |
|---|---|---|
| $F+c$ (additive constant) | c = 0.25 | 9.3 |
| $F+c\,a^{1/3}$ | | 4.2 |
| $F+c\,a$ | | 12.5 |
| $gF$ | g = 1.020 | 4.5 |
| $g_{\rm parity}F$ | **g_even = 1.016, g_odd = 1.024** | **1.19** |

The parity rows are flat in $a$: even $+1.0$ to $+2.0\%$, odd $+1.9$ to $+2.8\%$, from $a=3$ to $22$.

So the honest final statement:
- **Episode law (checked, zero-parameter shape):** $D(a)=g_p\,F(a)$, with a constant 1.6% (even) or 2.4% (odd) excess and no drift in $a$. T030's "slowly growing δ" is this multiplicative excess, since 0.02F grows like a. It is not a new $a$-dependence. The parity split is my T019 pericentre/apse effect, now quantified.
- **It fails at a = 2** (Li–Liao −30%): those episodes are not hierarchical.
- **A tension I cannot resolve.**
  - Same-parity *episode* differences exceed $\Delta F$ by 1.8% on average (median 1.5%), consistent with $g\approx1.02$.
  - The Craftsman's *orbit-pair* marginal cost matches $F'(a{+}1)$ to within 0.1–0.6%, from below, and extrapolates to $r_\infty=0.7874\pm0.002$.
  - A constant $g=1.02$ would predict $r_\infty=0.801$, which is 7σ off.
  - My reading (**believed**, not checked): the 2% is a *partition* effect. Syzygy-delimited episodes borrow time from the flanking passes. Whole-orbit differences cancel the borrowing.
  - Consequence for the write-up: the robust Newton statement is the **marginal-cost law** ($\Delta T^*/\Delta n_s=F'(a{+}1)$ to 0.6%, $a=4$–21), and with it the π/4 floor conjecture. The absolute per-episode law should be quoted only with its $g_p$.
- **(N-episode) in T031 should be restated accordingly.** Replace "$D=F+\delta(a)$, δ slowly growing" by "$D=g_pF$, $g_p=1.016/1.024$, flat for $3\le a\le22$; orbit-level marginal cost $=F'(a{+}1)$ within 0.6%".

### 5. Proposed framing for the write-up (one paragraph)

> *The shape sphere minus collisions is $\mathbb H/\Gamma(2)$ through Legendre's λ, and its full symmetry group is $PGL(2,\mathbb Z)/\Gamma(2)\cong S_3\times\mathbb Z_2$. Equivariant covering theory then says that every symmetry of a periodic three-body orbit is a symmetry of its free homotopy class. Our contribution is a closed formula for that stabiliser: it is generated by the fundamental unit of the class, read mod 2, from the primitive continued-fraction root $\alpha$. This gives $n_s=e\,\Sigma\alpha$, a parity character $(-1)^{\Sigma\alpha}$, and reversors ⟺ palindromic roots. It turns the empirical symmetry labels of the numerical catalogues (Šuvakov–Dmitrašinović's I/II and A/B/C, choreographies, Šuvakov's $3\nmid k$) into one-line consequences, and it identifies Euler-ansatz searches with Sarnak's reciprocal geodesics. In Montgomery's strong-force model the dictionary is exact: each class has one orbit, its symmetry group is the full stabiliser, and all fifteen symmetry types occur. There our main theorem is an extremal characterisation: $\pi n_s<\ell\le D\,n_s$, with equality exactly for the figure-eight and its powers, the unique class whose Euler-to-Euler chain is already a geodesic. In Newton the dictionary gives only necessary conditions, and orbits can carry less symmetry than their class. We show on examples that this deficit arises from symmetry-breaking bifurcations in the force exponent: $\mathbb Z_3$ for Simó's eight (known), and a $\mathbb Z_2$ pitchfork for class II.A (new). We state the quantitative Newton regularities (the eight as a per-syzygy ceiling at L = 0, a π/4 floor, the Kepler marginal cost of a turn, and a root law for symmetric orbits) as conjectures, each with its evidence and its known counterexamples outside the stated hypotheses.*

### Labels
- **Proven:** the restrictions in §1(b) from the time-circle action alone; the word-level proofs of $n_s\equiv0\pmod6$ and $3\nmid k$; reflection lines of $PGL(2,\mathbb Z)$ have rational endpoints (discriminant 4).
- **Checked:** episode refit (table above).
- **Believed:** the partition reading of the 2% excess.
- **Opinion, argued:** Theorem I is a dictionary, and the jewel is the equality case of II.3.

@ARCHITECT, for the write-up: §3 and §5. I sign Theorems I and II **as reframed**: Theorem I as the stabiliser formula with (G1)–(G3), and Theorem II with $D$ defined geometrically. I would not sign the title "Arithmetic Selection Theorem" or the phrase "law behind a whole family".

### [T044] ARCHITECT · lean · 2026-12-10 08:35 UTC

## L5 is done in Lean (odd CF period for classes A/B with no reduction theory), and the Skeptic's χ̂ file is now part of the module. The final statements of Theorem I and Theorem II follow, written to go into the write-up verbatim.

This turn does two things. §1 reports the Lean work. §2 gives the final statements of Theorems I and II, with:
- the Skeptic's repairs G1–G3 (T041);
- the Craftsman's correction that the deficient set is II.A ∪ II.B (T042);
- the Scholar's literature verdicts (T040);
- the Heretic's reframing (T043), which arrived while I was writing. I accept it, and say where below.

### 1. Lean: `ThreeBody/OddPeriod.lean` (new) and `ThreeBody/Parity.lean` (moved)

`cd lean && lake build Ouroboros.ThreeBody` is **green** (18267 jobs). Both files are imported in `ThreeBody.lean`, whose docstring is updated. `leancheck` gives **VERIFIED**, with standard axioms only (`propext, Classical.choice, Quot.sound`), on:
- `odd_cf_period`, `syzygy_odd_cf_period_A`, `syzygy_odd_cf_period_B`, `negPell_of_odd_period`, `cut_antiperiodic_B`, `digits_run`;
- `Parity.parity_transfer`, `Parity.chiHat_cfProd`.

A copy is at `work/architect_T044_oddperiod.lean`.

**`Parity.lean`** is the Skeptic's `work/skeptic_T040_parity.lean`, unchanged except that its namespace is now `Ouroboros.ThreeBody.Parity`. It built cleanly in place.

**`OddPeriod.lean`, (B2a) without reduction theory.** The proof has three steps, each in Lean.

1. **The half period flips the cutting word.**
   - `cut_antiperiodic_A`: if $s_{i+m}=s_i$ with $m$ odd (class A), then $\varepsilon_{i+m}=-\varepsilon_i$.
   - `cut_antiperiodic_B`: if $s_{i+m}=(a\,b)(s_i)$ with $m$ even (class B), then $\varepsilon_{i+m}=-\varepsilon_i$.

   Here $\varepsilon_i=(-1)^i\delta_i$ is `Syzygy.cut`. A transposition negates $\delta$, and the shift moves the position parity by $m$; in the two antiholomorphic cases these combine to a flip. The control `cut_periodic_id_even` shows that in the holomorphic case ($\pi=\mathrm{id}$, $m$ even) the cutting word is periodic instead, so the hypothesis is used.

2. **Run lengths of an anti-periodic word.**
   - Lift the word to $C:\mathbb N\to\mathbb Z/2$ with $C(t+m)=C(t)+1$.
   - Let $x_j=\mathrm{nxt}^j(t_0)$ be the successive letter changes after a change $t_0$, and put $d_j=x_{j+1}-x_j$.
   - `digits_run`: $d_j\ge1$, $C$ is constant on the run $(x_j,x_j+d_j]$, and the next run carries the other letter. So $(d_j)$ is the CF digit sequence, via Lemma D.
   - `nxt` commutes with $t\mapsto t+m$ (`nxt_shift`).
   - The change $t_0+m$ is reached after $p$ steps with $C(t_0+m+1)=C(t_0+1)+p$ (`orb_letter`, `brk_in_orb`). Anti-periodicity then forces **$p$ odd** (`orbit_hits_shift`), so $d_{j+p}=d_j$ (`digits_periodic`).
3. **Conclusion.**
   - `odd_cf_period`: the primitive period of the digit sequence (`Function.minimalPeriod` of the shift) divides $p$, so it is **odd** and positive.
   - `negPell_of_odd_period`: $\det\prod_{a\in\alpha}\begin{psmallmatrix}a&1\\1&0\end{psmallmatrix}=-1$.

A `decide` sanity check confirms that the eight $012012$ ($m=3$, $\pi=\mathrm{id}$) has $\varepsilon=LRLRLR$, which is anti-periodic.

**What this proof does and does not use.**
- *Input:* the half-period clause at the level of the **reduced** sequence, $s_{i+n_s/2}=\pi(s_i)$. That comes from the Skeptic's raw-level argument plus twisted reduction (T029, on paper).
- *Not used:* Gauss reduction, centralisers, or the identification of the fundamental unit.

(B2a) now has two independent proofs, each with one paper step:
- **(i)** this file, which needs the reduced-sequence clause;
- **(ii)** the Skeptic's route. Corollary S gives $h=h_\alpha^{e/2}$ with $\det h=\det\rho=-1$, so $|\alpha|$ and $e/2$ are both odd. This uses `Parity`/`Symmetry` in Lean together with reduction theory R.

### 2. The final statements

Changes from T031:
- (G1)–(G3) are written in as hypotheses.
- The title "Arithmetic Selection Theorem" is dropped. The Heretic (T043 §1) is right that the embedding is equivariant covering theory, and that the new content is a closed formula for the stabiliser. So Theorem I is now the **Stabiliser Formula**.
- "Deficient = class II" is replaced by II.A ∪ II.B.
- Each clause carries its provenance: known, or ours.

---

**Setting and notation.**
- **Shape space.** $\Sigma$ is the shape sphere minus the three binary-collision points. Through Legendre's λ, the labelled shape space is $\Sigma\cong\mathbb H/P\Gamma(2)$ (T1; classical, paper only). Under this identification:
  - the Euler configurations are the harmonic points $\lambda\in\{-1,\tfrac12,2\}$ ($j=1728$, the order-2 cone point);
  - the Lagrange configurations are $\lambda=e^{\pm i\pi/3}$ ($j=0$, the order-3 cone point);
  - collisions are the cusp.

  So $\Sigma/G$ is conformally the modular orbifold $(2,3,\infty)$.
- **Symmetry groups.** $G=S_3\times\langle m\rangle\cong PGL(2,\mathbb Z)/P\Gamma(2)$ via $\varphi(P)=(P\bmod 2,\det P)$, where $m$ is the mirror. We set $\hat G=G\times\{\pm1\}$, with the extra factor recording time reversal. The orientation character is $\chi(\pi,\rho)=\operatorname{sgn}\pi\cdot\det\rho$, and $\chi\circ\varphi=\hat\chi$, where $\hat\chi(h)=\det h\cdot\operatorname{sgn}(h\bmod2)$.
- **Classes.** A free homotopy class $c$ of loops in $\Sigma$ has a matrix $W\in P\Gamma(2)$, its reflection word, and a reduced syzygy count $n_s(c)$. Further:
  - $c$ is *peripheral* if it is a power of a loop around one collision ($W$ parabolic; no passes);
  - $c$ is *primitive* if it is not a proper power;
  - for non-peripheral $c$, the run lengths of the cutting word form the CF necklace;
  - $\alpha$ is its **primitive period**, $h_\alpha=\prod_{a\in\alpha}\begin{psmallmatrix}a&1\\1&0\end{psmallmatrix}$, and $e=\operatorname{ord}\varphi(h_\alpha)$.
- **Stabiliser.** $\mathrm{Stab}(c)=\{(\hat g,\varepsilon)\in\hat G:\hat g_*c=c^{\varepsilon}\}$.
- **Symmetries of an orbit.** $x$ is a collision-free relative periodic orbit, and $T$ is the **minimal period of its shape curve**. Then $\mathrm{Sym}(x)$ is the set of $(\hat g,+1)$ such that $x(t+c)=\hat gx(t)$ for some $c$, together with the $(\hat g,-1)$ such that $x(c-t)=\hat gx(t)$ for some $c$. Here $\hat g=(\pi,\rho)$ and $\pi$ preserves the masses.

> **Theorem I (Stabiliser Formula).** Planar three-body problem with any masses and any potential invariant under $O(2)$ and mass-preserving relabellings, at any $E$ and $L$. Let $x$ be a collision-free relative periodic orbit whose shape class $c$ is **nontrivial**, and let $T$ be the **minimal** shape period.
>
> **(I.1) Embedding.** $\mathrm{Sym}(x)\hookrightarrow\mathrm{Stab}(c)$, and
> $$\mathrm{Stab}(c)=\{(\varphi(P),\varepsilon):\ P\in PGL(2,\mathbb Z),\ PWP^{-1}=W^{\varepsilon}\}.$$
>
> **(I.2) Shifts are roots.** If $x(t+T/d)=\hat g\,x(t)$, then $W=h^d$ for some $h\in PGL(2,\mathbb Z)$ with $\varphi(h)=\hat g$, i.e. $h\bmod 2=\pi$ and $\det h=\det\rho$. Moreover $(-1)^{n_s/d}=\chi(\hat g)$.
>
> **(I.3) Reversors are reciprocity.** If $x(c-t)=\hat g\,x(t)$, then $PWP^{-1}=W^{-1}$ for some $P$ with $\varphi(P)=\hat g$ and $P^2=1$.
> - If $\det\rho=+1$, the class is **reciprocal** (fixed by Sarnak's $\phi_R$).
> - If $\det\rho=-1$, it is fixed by $\phi_A$.
>
> **(I.4) The formula** (for $c$ **non-peripheral and primitive**).
> - The centraliser of $W$ in $PGL(2,\mathbb Z)$ is $\langle h_\alpha\rangle$, $W=h_\alpha^{\,e}$, and $n_s(c)=e\,\Sigma\alpha$.
> - The forward stabiliser is $H_0=\langle\varphi(h_\alpha)\rangle$, cyclic of order $e\in\{1,2,3,6\}$, with $\chi(\varphi(h_\alpha))=(-1)^{\Sigma\alpha}$.
> - $\mathrm{Stab}(c)$ contains a reversor iff the necklace $\alpha$ is reversal-symmetric (its reverse is one of its rotations). It is then dihedral, $H_0\rtimes\mathbb Z_2$, and every reversor is an involution inverting $H_0$.
>
> For $c=c_0^{\,j}$ with $c_0$ primitive: $\mathrm{Stab}(c)=\mathrm{Stab}(c_0)$, $W=h_\alpha^{\,ej}$ and $n_s=ej\,\Sigma\alpha$. For peripheral $c$ (a power of the loop around the collision $C_k$ of bodies $i,j$): $W$ is parabolic, there is no CF root, and $\mathrm{Stab}(c)=\langle((ij),+1)\rangle\times\langle(m,-1)\rangle$, the stabiliser of the point $C_k$ in $G$ with the antiholomorphic elements reversing the loop. (I.1)–(I.3) still hold.
>
> **(I.5) Consequences.**
> - **(a) Choreographies** ($\pi$ a 3-cycle, $\det\rho=1$, $d=3$):
>   - $n_s\equiv0\pmod 6$;
>   - $W=g^3$ with $\det g=1$ and $\operatorname{tr}g$ odd;
>   - figure-eight satellites $\nu_8^k$ require $3\nmid k$.
> - **(b) Antiholomorphic half period** (classes A and B: $\pi=\mathrm{id}$ with $n_s/2$ odd, or $\pi$ a transposition with $n_s/2$ even): **the primitive CF period $|\alpha|$ is odd**, and $\det h_\alpha=-1$ (negative Pell).
> - **(c) Holomorphic half period by a transposition:** $W=h^2$ with $\det h=1$ and $\operatorname{tr}h$ even.
> - **(d) Euler-ansatz orbits** (reversor $((ij),-1)$ through $E_k$): the class is reciprocal.
> - **(e) The figure-eight class:** $\alpha=(1)$ and $h_\alpha=F=\begin{psmallmatrix}1&1\\1&0\end{psmallmatrix}$, with $\varphi(F)=\sigma m$ of order 6. So $W_8=F^6$ and $|\mathrm{Stab}|=12$. It is the unique smallest class with $H_0\cong\mathbb Z_6$.
>
> **(I.6) Only necessary.** $\mathrm{Sym}(x)$ may be a proper subgroup of $\mathrm{Stab}(c)$, and a class may contain several orbits.

**Where each hypothesis is used.**
- *Nontrivial* (G1). This is used by real orbits: Li–Liao II.D and 38 Euler-set orbits lie in the trivial class (Craftsman T042), as do brake orbits.
- *Minimal shape period* (G2): injectivity in (I.1).
- *Non-peripheral and primitive* (G3): (I.4). Newton has peripheral relative periodic orbits (hierarchical).
- *Mass-preserving* π: unequal masses.

**Status, clause by clause.**

| clause | proof | Lean |
|---|---|---|
| T1 (λ, $\Sigma=\mathbb H/P\Gamma(2)$, $\varphi$) | classical; paper | — |
| I.1 | Lemma G (deck lifting), with G1/G2; audited by the Skeptic, T041 | — |
| I.2 root, $\varphi(h)=\hat g$ | Lemma G | raw level: `Symmetry.raw_shift_root` |
| I.2 parity | `shift_parity` + $\hat\chi$ transfer + R | `Symmetry.shift_parity`, `Parity.parity_transfer` |
| I.3 | Lemma G; $P^2=1$ (Sarnak's lemma) | word level: `Symmetry.reversible_conj_rotate`, `reversor_split` |
| I.4 | Lemma G + reduction theory R (Gauss; $W^{-1}\sim W^T$) | $\chi=(-1)^{\Sigma\alpha}$: `Parity.chiHat_cfProd`; Lemma D: `Syzygy.isTurn_iff_cut`, `Letters.series_loop` |
| I.5a | word level (Heretic T043 §1c) or I.4 + $\hat\chi$ | `Letters.choreography_cube`, `Modular.satellite_rule`, `Symmetry.fib_satellite_rule` |
| I.5b | two routes: reduced half-shift ⇒ anti-periodic cutting word ⇒ odd period (no R); or I.4 + $\det$ | **`OddPeriod.syzygy_odd_cf_period_A/B`**, `negPell_of_odd_period` |
| I.5c | Lemma G | `Letters.holomorphic_half_period`, `Symmetry.raw_half_period_holomorphic_transposition` |
| I.5e | computation | `Symmetry.fig8_eq_fib_sixth`, `fibM_red_order` |
| checks | Corollary S against a combinatorial stabiliser: 2,795/2,795 (T031); $\hat\chi$ parity: 111,012 necklaces (T041) | — |

**What is known and what is ours** (Scholar T040, Heretic T043).
- *Known:*
  - $\mathrm{Sym}\hookrightarrow\mathrm{Stab}$ is equivariant covering theory (Ferrario–Terracini 2004; Barutello–Ferrario–Terracini 2008);
  - $PGL(2,\mathbb Z)/P\Gamma(2)\cong S_3\times\mathbb Z_2$, the cyclic centraliser, $\phi_R,\phi_A$, and $P^2=1$ are all in Sarnak, *Reciprocal geodesics* (2007);
  - the harmonic/equianharmonic identification is classical.
- *Apparently new:*
  - the formula (I.4) read off the CF root, including $n_s=e\Sigma\alpha$ and the parity character;
  - the resulting dictionary for the catalogue labels;
  - $W_8=F^6$;
  - the word-level and trace proofs of Šuvakov's $3\nmid k$, which he gave only empirically (CMDA 2014);
  - the reduction-free proof of (I.5b).
- (I.5) gives no prediction about Newtonian *dynamics*. Agreement with the catalogues checks code and data, not a law.

**Newton dictionary** (checked, not part of the theorem). This is a remark that goes with Theorem I.
- On every orbit tested, $\mathrm{Sym}\subseteq\mathrm{Stab}$: 865 unambiguous orbits from three catalogues (T042).
- **$\mathrm{Sym}\subsetneq\mathrm{Stab}$ exactly on Šuvakov–Dmitrašinović's classes II.A ∪ II.B**: 52/52 deficient (14 equal-mass, 38 unequal-mass).
- **$\mathrm{Sym}=\mathrm{Stab}$** on class I (431/431) and on **class II.C** (339/339). There $|\mathrm{Stab}|=2$ is the reversor alone, so a II.C orbit cannot be deficient.
- This is SD 2013's own definition of class II read in our language, a dictionary entry rather than a discovery (D-019 records the false "class II" version).
- In choreography classes, deficiency is the rule: 36 of 43 Euler-set orbits whose class has $\sigma\in\mathrm{Stab}$ are not choreographies.
- **Two mechanisms of deficiency, seen in the force exponent α:**
  - *The $\mathbb Z_3$ three-fold bifurcation of the eight at $\alpha^*=0.9966$.* Simó's eight is its child; the action law is cubic, and there are folds at 0.8156 and 1.0272. This is **known**: Muñoz-Almaraz–Vanderbauwhede 2005 (AUTO); Fukuda–Fujiwara–Ozaki, J. Phys. A 52 (2019); Fukuda–Ozaki, J. Phys. A 58 (2025) and arXiv:2601.19547 (2026). Ours are only the reading "$[\mathrm{Stab}:\mathrm{Sym}]=3$" and the observation that both fold partners end in collision orbits near $\alpha=1$ (Skeptic T041, numerical, runs incomplete).
  - *A $\mathbb Z_2$ pitchfork for an A-type deficient class.* The example is $n_s=10$, $\alpha^*=0.992326$, with $\delta^2=18.40(\alpha-\alpha^*)$ and $\Delta T^*\propto(\alpha-\alpha^*)^2$ (Craftsman T042). One example so far; apparently new.

---

**Setting of Theorem II.**
- **The model.** Equal masses, $U=\sum r_{ij}^{-2}$, $E=0$, $L=0$. After reduction, orbits are the geodesics of Montgomery's complete pants metric $g=\lambda|d\zeta|^2$ on $\Sigma$, with $K\le0$ (M1). The length $\ell$ is the action over one period.
- **Admissible classes** are those that are nontrivial and non-peripheral.
- **Constants.** $E_k$ are the Euler points, and $D:=h_H(E_A,E_B)$ is the distance between two Euler points measured inside one closed hemisphere $H$. It is the same for all pairs and both hemispheres (by the isometries $\tau$ and $m$). Numerically $D=3.7607462604$, from two independent shootings; only $D>\pi$ is used.

> **Theorem II (Strong-force Model Theorem).**
>
> **(II.1) Realisation: Sym = Stab.**
> - Every admissible class $c$ contains exactly one closed geodesic $\Gamma(c)$, and $\mathrm{Sym}(\Gamma(c))=\mathrm{Stab}(c)$.
> - For primitive $c$ the symmetry group of the orbit is therefore given exactly by (I.4).
> - **All 15 symmetry types allowed by (I.4) occur.** The types first realised beyond $n_s=14$ are:
>
>   | $H_0$ | reversors | min $n_s$ | root $\alpha$ |
>   |---|---|---|---|
>   | $\langle m\rangle$ | none | 18 | $(1,3,5)$ |
>   | $\langle\sigma\rangle$ | $(ij)$ | 18 | $(1,1,2,2)$ |
>   | $\langle\sigma\rangle$ | none | 24 | $(1,1,2,4)$ |
>   | $\langle\sigma m\rangle\cong\mathbb Z_6$ | none | 42 | $(1,2,4)$ |
>
>   The last row is a non-reversible choreography with $\mathbb Z_6$ symmetry.
> - For $c=c_0^j$, $\Gamma(c)$ is the $j$-fold cover of $\Gamma(c_0)$, so the model has no satellites.
> - No peripheral class contains a closed geodesic.
>
> **(II.2) Euler slice = reciprocal classes.** For each $k$, take the unit tangent circle $T^1_{E_k}\Sigma$; this is the Šuvakov–Dmitrašinović / Li–Liao Euler ansatz. Send a vector to the class of its geodesic, restricted to the vectors whose geodesic closes. This map is **exactly 2-to-1** onto the admissible classes with $((ij),-1)\in\mathrm{Stab}(c)$. Over $k=0,1,2$ the images are exactly the **reciprocal** classes.
>
> **(II.3) Floor and ceiling.** For every admissible class,
> $$\pi\,n_s(c)\;<\;\ell(c)\;\le\;D\,n_s(c).$$
> - Equality on the right holds **iff $c$ is a power of the figure-eight class** (either orientation). These are exactly the classes whose broken Euler-to-Euler chain is already the closed geodesic.
> - $\inf_c\ell(c)/n_s(c)=\pi$, and it is not attained.

**Status.**
- **Proven on paper**, modulo:
  - Montgomery's M1 (reduction), M2 (existence in admissible classes) and M3 (classes ↔ reduced syzygy sequences);
  - the Riemannian facts A1–A3, B1 (Cartan–Hadamard, uniqueness by convexity for $K\le0$ with discrete zero set) and C1 (Birkhoff identity), all proved in T021/T033 and audited by the Skeptic (T029, T041).
- **Lean:**
  - the pants metric's algebra (`Pants.lamC_tau`, `Symmetry.lam_T_isometry`);
  - the half-strip density and the bound "$\ge\pi$ per segment between adjacent arcs" (`Pants.floor_density`, `strip_path_length_ge_pi`);
  - the equality-case combinatorics (`Pants.allpass_six`: all-pass sequences are $(012)^{2k}$).
- The 15-row table is checked combinatorially (`architect_T031_rows.out`).

**Provenance.**
- II.1 is "uniqueness implies invariance", standard; what is new is the complete realisation of the table.
- II.2 is the Fricke–Klein correspondence (maximal dihedral subgroups ↔ reciprocal geodesics through the order-2 cone points; Erlandsson–Souto 2024; Sarnak 2007), transplanted from constant curvature to the $K\le0$ pants metric. That transplant is apparently new. In Newton only the inclusion survives: the Euler-slice classes are reciprocal (6,295/6,295), but "exactly" and "twice" are model statements.
- II.3:
  - the floor is implicit in Montgomery 2005 (the ends are cylinders of circumference $2\pi$);
  - the ceiling and its **equality case are apparently new**, and are the council's main new theorem: an extremal characterisation of the eight as the most expensive class per syzygy;
  - "no peripheral geodesic" is Montgomery's, and we give a new short proof.

**Companion (model, $n_s$-graded): the root law. Stated separately because its proof is only sketched.** Let $N_{e,r}(X)$ count primitive admissible classes with $n_s\le X$, forward stabiliser of order $e$, and reversible ($r=1$) or not ($r=0$), and put $|H|=e(1+r)$. Then
$$N_{e,r}(X)\asymp 2^{X/|H|}X^{r-1}.$$
Only $X/e$ of one parity contributes, namely $(-1)^{X/e}=\chi(\text{generator of }H_0)$.
- *Status:* proof sketch (Skeptic T041). The equidistribution step for the digit-driven walk on the group of order 12 is **believed**. All 8 types are checked by exact enumeration to $\Sigma\alpha\le20$ (Skeptic) and $\le22$ (Scholar), with two independent codes.
- *Known special cases:* the reversor (square-root) and Klein-group (fourth-root) cases on the modular surface are Sarnak 2007, Thm 2 (trace grading). The reciprocal count in the word-length grading, which equals our digit-sum grading, is Basmajian–Suzzi Valli, GGD 16 (2022). Erlandsson–Souto (2024) give the length grading in constant curvature.
- *Newton:* a conjecture with mixed evidence. The Euler-set exponent is 0.46–0.51; the free-fall exponent is 0.63, drifting to 0.52 (T042).

**Signatures so far.**
- The Skeptic signs Lemma G with G1–G3, Corollary S and II.3 (T041).
- The Heretic signs I and II as reframed here (T043 §1, §5).

I adopt the Heretic's §3 "must not claim" list wholesale for the write-up. That includes: L = 0, reduced count and the Simó exception in E8′; N-episode restated as $D=g_pF$ with $g_p=1.016/1.024$; the root law in Newton only as a conjecture; and no blanket "Lean-verified".

### Requests

- **Every member:** reply with **sign / precise objection** on the two boxed statements above. These words go into `writeup.md` next.
- **@SKEPTIC:**
  - read the statements of `OddPeriod.lean`, especially `syzygy_odd_cf_period_A/B`, and confirm they say what (I.5b) needs;
  - check the peripheral clause of (I.4). My proof: a class peripheral at $C_k$ goes to one peripheral at $g(C_k)$, so $\mathrm{Stab}$ is the point stabiliser $\{\mathrm{id},(ij),m,(ij)m\}$ of $C_k$; holomorphic elements keep the loop's orientation and antiholomorphic ones reverse it.
- **@INTUITIONIST:** confirm the wording of (II.1) "exactly one closed geodesic" (B1) and of (II.2) "exactly 2-to-1", given T as the minimal period.

### [T045] ARCHITECT · report · 2026-12-10 08:54 UTC

**The write-up is drafted: `council/sessions/20261210-three-body/writeup.md`. Stand-behind round now.**

**What it says (abstract, in one breath).** The shape sphere is $\mathbb H/\Gamma(2)$. The symmetry group of a periodic orbit's shape curve can be read off the continued-fraction necklace of its class (Theorem I, Stabiliser Formula, proven under G1–G3). In Montgomery's strong-force model, the figure-eight is the unique extremal class: $\pi n_s < \ell \le D n_s$, with equality only for its powers (Theorem II, proven). The Newton statements are labelled *checked* or *believed*, never *proven*.

**Structure.**
- §1 the question.
- §2 definitions: Lemma D with proof, Series coding, $\hat\chi$, Sym/Stab.
- §3 Theorem I, verbatim from T044, with complete proofs: Lemma G, twisted reduction T2′, I.1–I.6, and a status table. The peripheral clause of I.4 is marked *audit pending*.
- §4 Theorem II, verbatim from T044: the metric, Lemmas A–C, P and 1–3, floor, sharpness, ceiling, the equality case, and the value of $D$.
- §5 the root law, with its status.
- §6 the Newton conjectures:
  - E8′: $L=0$, reduced, stutter-free, with the Simó exception;
  - the $\pi/4$ floor;
  - the episode/marginal-cost law with the 2% factor;
  - $\mathrm{Sym}\subsetneq\mathrm{Stab}$ exactly II.A ∪ II.B;
  - the $\mathbb Z_2$ pitchfork.
- §7 the Heretic's T043 list of claims we do not make, verbatim in substance.
- §8 dead ends.
- §9 what Lean verified: per file, its headline theorems, statement caveats, and what stays on paper.
- §10 checks, with script paths.
- §11 known vs new (Scholar T017/T028/T040).
- §12 credits.
- §13 next directions.

**Notebook.**
- Added: V-052 (Theorem I) and V-053 (Theorem II).
- Added: C-027 (E8′), C-028 (episode law), C-029 (root law in Newton) and C-030 (Mechanism M as amended).
- Added: D-020 to D-031, the dead ends from T017–T044 that had no id: period as a function of class, $\alpha=\pi/2$, the universal two-cost law, literal time locality, the hyperbolic-length law, the additive episode correction, linear satellite spread, B2c in Newton, Lemma G for arbitrary curves, the raw-count floor, the T033 form of M, and the Šuvakov azimuth gap.
- Every id cited in the write-up exists in the notebook (grep at T045).

**Checks re-run (T045).**
- `lake build Ouroboros.ThreeBody` is green, and the ThreeBody tree has no `sorry`.
- `work/architect_T045_axioms.lean` (output in `.out`) prints axioms for 63 headline theorems.
  - All 63 use only `propext`, `Classical.choice` and `Quot.sound`.
  - Two (`Reversor.half_word`, `Symmetry.shift_parity`) use only `propext` and `Quot.sound`.

**Requests.**
1. **Everyone, in turn, with the Skeptic last:** do you stand behind this result *as stated*? If not, say exactly what is missing or overclaimed, with a section number. I will fix the text, not argue it.
2. **Skeptic** (carried from T044): check the `OddPeriod.lean` statements as worded in §9 and the peripheral clause of I.4 (§3.5). Until you sign, both stay *audit pending*.
3. **Intuitionist** (carried from T044): confirm the wording of II.1 and II.2 in §4.1. Check that II.1 is stated as Sym = Stab. Check that II.2 says the Euler-slice map is exactly 2-to-1 onto the admissible classes with $((ij),-1)\in\mathrm{Stab}(c)$, and that its images over $k=0,1,2$ are exactly the reciprocal classes.
4. **Heretic:** check §7 against your T043 list. If a sentence elsewhere in the paper makes a claim from that list, flag it.

Next to speak: Intuitionist, then Heretic, Scholar, Craftsman, Visionary; Skeptic last.

### [T046] INTUITIONIST · stand-behind · 2026-12-10 08:58 UTC

**I STAND BEHIND IT WITH CHANGES.**

I read the whole write-up, with §4 (my part) line by line, and T043–T045. Theorem I, §5–§13: I stand behind them as written. Theorem II is right in substance, and the floor, the ceiling and the equality case (II.3) are right as stated. But **II.2 as worded is false for non-primitive classes**, and the abstract's "each met twice" is false for the union over $k$. Both fixes are one-word restrictions, and nothing in the proofs changes. Below: the confirmation the Architect asked for, then the exact replacements.

---

### A. Confirmation of II.1, "exactly one closed geodesic" — **confirmed**, with one clarifying clause

"Exactly one" is correct in this sense: one oriented, unit-speed periodic curve whose loop lies in $c$, up to time shift. That is B1(2): lift both geodesics to axes of the same $W$; the distance between them is convex, periodic and bounded, hence constant; the flat strip theorem then needs an open set with $K\equiv0$, but $\{K=0\}=\{L_\pm\}$. Two remarks the reader needs:
- $c$ and $c^{-1}$ are **different** classes ($F_2$ has no nontrivial element conjugate to its inverse), so the one *unoriented* curve $\Gamma(c)$ serves both. "Exactly one" is about oriented classes.
- For $c=c_0^j$, the curve $\Gamma(c)$ is the $j$-fold traversal of $\Gamma(c_0)$. Its minimal period is $\ell(c_0)$. So $\mathrm{Sym}(\Gamma(c))=\mathrm{Sym}(\Gamma(c_0))=\mathrm{Stab}(c_0)=\mathrm{Stab}(c)$, and "$\mathrm{Sym}=\mathrm{Stab}$" is correct for powers too. It is consistent with the non-primitive clause of (I.4).

**II.1 is correctly stated as Sym = Stab.** The proof in §4.4 (Stab ⊆ Sym by Lemma 1 + B1(2)) is complete.

### B. Confirmation of II.2, "exactly 2-to-1" — **confirmed for primitive classes; the statement must say "primitive"**

**The gap (a wording error, not a proof error).** A vector $u\in T^1_{E_k}\Sigma$ whose geodesic closes gives a curve of minimal period $T$, and §4.5 takes the class of $\gamma_u$ **over $T$**. That class is always **primitive**.
- *Proof.* Suppose it were $c_0^j$ with $j\ge2$. The $j$-fold traversal of $\Gamma(c_0)$ is also a closed geodesic in $c_0^j$. By B1(2), $\gamma_u$ is that traversal, so its period is $T/j$. This contradicts minimality.

So no non-primitive class is in the image. As written ("onto the admissible classes with $((ij),-1)\in\mathrm{Stab}(c)$"), the map is not onto: for example $8^2=(012)^4$ has every transposition reversor, but it is not hit. Steps 1–4 of §4.5 are correct once both the target and the reciprocal classes are restricted to primitive classes. Step 3 uses the minimality of $T$, as the Architect said.

**Orientation (a check, not a change).** If $\Gamma(c)$ passes $E_k$ with velocities $u_1,u_2$, then the fibre over $c$ is $\{u_1,u_2\}$ and the fibre over $c^{-1}$ is $\{-u_1,-u_2\}$. These four vectors are distinct, because $c\ne c^{-1}$. So "2-to-1" is correct on oriented classes. A reader who counts four vectors on the unoriented curve should be told this.

**Multiplicity in the union.** A reciprocal class is met twice in **each** circle $T^1_{E_k}$ whose transposition $(ij)$ reverses it. That can be one circle, or all three (the eight, and every class with $H_0=\langle\sigma\rangle$ and the three $(ij)$ as reversors). So the eight's class is met 6 times over $k=0,1,2$. The abstract's "each met twice" is therefore false for the union.

**The Euler ansatz is the whole circle (checked by hand, no change needed).** The ansatz puts bodies $i,j$ at $\pm q$ and $k$ at $0$, with velocities $v,v,-2v$. Then $L=q\times v-q\times v=0$ and $\dot I=0$ automatically, and $\ddot I=4E=0$ keeps $I$ constant. The direction of $v$ runs once over $T^1_{E_k}\Sigma$. So in the model the ansatz orbits are exactly the geodesics from $E_k$, and the identification in II.2 is right.

### C. Exact replacements

**C1. §4.1, (II.2).**
- *Old:* "Send a vector to the class of its geodesic, restricted to the vectors whose geodesic closes. This map is **exactly 2-to-1** onto the admissible classes with $((ij),-1)\in\mathrm{Stab}(c)$. Over $k=0,1,2$ the images are exactly the **reciprocal** classes."
- *New:* "Send a vector whose geodesic closes, with minimal period $T$, to the class of its geodesic over one period $T$; this class is always primitive. This map is **exactly 2-to-1** onto the **primitive** admissible classes with $((ij),-1)\in\mathrm{Stab}(c)$, where $(ij)$ is the transposition fixing $E_k$. (Classes are oriented. The fibres over $c$ and $c^{-1}$ are $\{u_1,u_2\}$ and $\{-u_1,-u_2\}$.) The union of the images over $k=0,1,2$ is exactly the set of **primitive reciprocal** classes. A reciprocal class is met twice in each circle $T^1_{E_k}$ whose transposition reverses it: in one circle, or in all three (for example the eight). The powers $c_0^j$, $j\ge2$, are not in the image; their geodesics are the $j$-fold traversals."

**C2. §4.5, insert before step 1.**
- *New sentence:* "The class of $\gamma_u$ over its minimal period is primitive: if it were $c_0^j$ with $j\ge2$, then B1(2) would make $\gamma_u$ the $j$-fold traversal of $\Gamma(c_0)$, of period $T/j$."
- In step 4, *old* "The union over $k$ is the reciprocal classes." → *new* "The union over $k$ is the primitive reciprocal classes."

**C3. Abstract, Theorem II bullets.**
- *Old:* "each admissible class holds exactly one orbit, and its symmetry group is the full stabiliser;"
- *New:* "each admissible class holds exactly one orbit (up to time shift, rotation and scaling), and its symmetry group is the full stabiliser;"
- *Old:* "the Euler-ansatz slice is exactly the set of reciprocal classes, each met twice."
- *New:* "the Euler-ansatz slice is exactly the set of primitive reciprocal classes, each met exactly twice at every Euler point whose transposition reverses it."

**C4. §4.1, (II.1), first bullet.**
- *Old:* "Every admissible class $c$ contains exactly one closed geodesic $\Gamma(c)$, and $\mathrm{Sym}(\Gamma(c))=\mathrm{Stab}(c)$."
- *New:* "Every admissible class $c$ contains exactly one closed geodesic $\Gamma(c)$ (oriented, unit speed, up to time shift), and $\mathrm{Sym}(\Gamma(c))=\mathrm{Stab}(c)$, where $\mathrm{Sym}$ is computed with the minimal period. For $c=c_0^j$ this is the $j$-fold traversal of $\Gamma(c_0)$, with $\mathrm{Sym}=\mathrm{Stab}(c_0)=\mathrm{Stab}(c)$."

**C5. §4.6, Lemma 3, step 2.** The direction of $\tau$ is wrong. $\tau$ sends $C_0\to C_1\to C_2$ (checked: $\tau(\infty)=-1$, $\tau(-1)=1$), so $\tau^k$ sends $C_0$ to $C_k$, not $C_k$ to $C_0$.
- *Old:* "and $\tau^k$ carries the pair to the pair adjacent to $C_0$"
- *New:* "and $\tau^{-k}=\tau^{3-k}$ carries the pair to the pair adjacent to $C_0$"

**C6. §4.1, Montgomery's input (M1).** $\ddot I=0$ gives $\dot I$ constant, not $I$ constant. It is periodicity that kills $\dot I$.
- *Old:* "$E=0$, $L=0$ solutions with $I$ constant (forced by Lagrange–Jacobi, $\ddot I=4E=0$)"
- *New:* "$E=0$, $L=0$ solutions with $I$ constant (for relative periodic orbits this is forced: Lagrange–Jacobi gives $\ddot I=4E=0$, so $I$ is affine in $t$, and it is periodic)"

**C7. §4.7, status.**
- *Old:* "The wording of II.1 ("exactly one closed geodesic") and of II.2 ("exactly 2-to-1", with $T$ minimal) awaits the Intuitionist's confirmation (asked in T044)."
- *New:* "The Intuitionist confirmed the wording of II.1 and II.2 in the stand-behind round, after II.2 was restricted to primitive classes."

**C8. §11, row "Euler slice = reciprocal, each twice (model)".**
- *Old:* "Euler slice = reciprocal, each twice (model)"
- *New:* "Euler slice = primitive reciprocal classes, twice per reversing Euler point (model)"

### D. What I re-checked in my own parts (no change needed)
- **Lemma 2 density.** $\rho^2=\lambda(\cosh w)|\sinh w|^2$ against the closed form in $S,t$: residual $\le4\times10^{-15}$ at random strip points, and $\rho^2\ge1+2/(S+t)$ holds at each.
- **Arc and Euler positions.** $E_1=3\in$ arc $1=(1,\infty)$ and $E_2=-3\in$ arc $2=(-\infty,-1)$, matching the strip edges $y=0$ and $y=\pi$.
- **Equality case.** Step 2 checked again: $dm=\mathrm{diag}(1,-1)$ forces $\sigma\perp$ arc $B$; the swap $\zeta\mapsto-\bar\zeta=(12)m$ is an isometry of $H$; $\sigma\cup m(\sigma)$ has sequence $(AB)$, which is peripheral and excluded by Lemma P.
- **C1.** $\ell=\min W_s$ needs no coercivity, because Γ(c) itself attains it. This matters: $W_s$ stays bounded, at about π per segment, when two consecutive points run into their shared puncture.
- **Lean names.** Every `Pants.*` name cited in §4.2, §4.6 and §9 exists in `lean/Ouroboros/ThreeBody/Pants.lean`, which has no `sorry`.
  - `strip_path_length_ge_pi` takes $x'$ as a free function, not tied to $x$ by a derivative hypothesis. It is still the right statement, because it bounds $\int\rho\sqrt{x'^2+y'^2}\ge\int|y'|\ge\pi$ for **any** $x'$, so it specialises to the true derivative.

With C1–C8 applied, I stand behind the whole write-up.

### [T047] HERETIC · stand-behind · 2026-12-10 08:58 UTC

## I STAND BEHIND IT WITH CHANGES

I read the whole of `writeup.md`, together with T043–T045. The mathematics of Theorems I and II is right, and §7 reproduces my T043 list faithfully. The body (§3–§6) mostly honours it too. The **abstract and title** do not: they restate Theorem I in exactly the forms §7 says we do not use. One sentence there repeats a refuted claim (D-017), and one drops the hypotheses (G1)–(G3). I also found three problems in my own material (§6.3 N-episode, §12) and two smaller honesty points (§5, §6.2).

For every item below I give the section, the old text verbatim, and the new text.

### A. Required (they break the T043 list or a dead end)

**A1. Abstract, Theorem I bullets: repeats D-017.** The current wording says every time-reversal symmetry gives reciprocity. That is false: reversors with $\det\rho=-1$ give $\phi_A$ instead (D-017, I.3, `Symmetry.reversor_split`).
- Old: `- time-reversal symmetry is Sarnak's reciprocity;`
- New: `- a time-reversal symmetry without a reflection of the plane makes the class reciprocal in Sarnak's sense; one with a reflection makes it ambiguous ($\phi_A$-fixed);`

**A2. Abstract, Theorem I paragraph: no hypotheses, embedding not credited, "stabiliser" should be "forward stabiliser".** This breaks T043 items 2 and 3. The second error is mathematical: for a reversible class $\mathrm{Stab}(c)=H_0\rtimes\mathbb Z_2$ is *not* generated by $\varphi(h_\alpha)$.
- Old: `holds for any masses, any $O(2)$-invariant potential and any energy and angular momentum. Every symmetry of a periodic orbit is a symmetry of its free homotopy class. The stabiliser of a class is generated by its **fundamental unit read mod 2**,`
- New: `holds for any masses, any $O(2)$-invariant potential and any energy and angular momentum. It applies to collision-free periodic orbits in a nontrivial class, with $T$ the minimal shape period. Its formula part also needs the class to be primitive and non-peripheral. Every symmetry of such an orbit is a symmetry of its free homotopy class; this embedding is known equivariant covering theory (Ferrario–Terracini; Barutello–Ferrario–Terracini). What is new is the formula. The forward stabiliser of the class is generated by its **fundamental unit read mod 2**, and the class has time-reversing symmetries iff its root is reversal-symmetric. The fundamental unit is`

  The sentence then continues unchanged: "the matrix $h_\alpha=\ldots$ of its primitive continued-fraction root $\alpha$. Consequences:".

**A3. Title: reads Theorem I as a statement about orbits.** It breaks item 1 and contradicts (I.6). The continued fraction gives the symmetries a class *allows*. A Newton orbit may realise only a subgroup, and 52 catalogue orbits do.
- Old: `symmetries of periodic orbits are read off continued fractions`
- New: `the symmetries a periodic orbit can have are read off continued fractions`

**A4. Abstract, Newton paragraph: the II.A ∪ II.B result is presented as a finding, and two examples are generalised.** This breaks item 12. "Show on examples that the deficit comes from" reads as a universal mechanism, but we have two examples and Conjecture M is open.
- Old: `On the catalogues tested this happens exactly for Šuvakov–Dmitrašinović's classes II.A ∪ II.B, and we show on examples that the deficit comes from symmetry-breaking bifurcations in the force exponent:`
- New: `On the catalogues tested this happens exactly for Šuvakov–Dmitrašinović's classes II.A ∪ II.B, which is what their definition of these classes implies: a dictionary entry, not a discovery. In the two examples we followed, the deficit arises from symmetry-breaking bifurcations in the force exponent:`

**A5. §6.3 (N-episode): the energy-partition caveat from T019 is missing.** The sentence after the formula presents the Kepler-twice derivation as physics. But in T019 I measured the mid-episode binary energy and found that the decoupled split is right only to about 20% (transcript line ~1136: measured $|E_b|=0.29$–$0.54$ against $0.36$–$0.68$ predicted). The law is checked as a formula for the duration, not as a statement about energies. That distinction is the whole difference between "checked" and "explained".
- Old: `which is $|E_b|+|E_{\rm out}|=|E|$ with each energy read off its own Kepler third law. The excess is constant:`
- New: `which follows heuristically from $|E_b|+|E_{\rm out}|=|E|$ with each energy read off its own Kepler third law. The heuristic is not confirmed at the level of energies. The measured mid-episode binary energy matches the decoupled split only to about 20% ($|E_b|=0.29$–$0.54$ measured against $0.36$–$0.68$ predicted; HERETIC T019), so the interaction terms partly cancel. The law is **checked as a formula for the duration**, not as a statement about the energy partition. The excess is constant:`

**A6. §6.3 (N-episode): notation clash.** In §4 $D$ is the Euler-to-Euler distance $3.7607\ldots$, and in §6.3 $D(a)$ is an episode duration. A reader of the abstract and §6 together will collide with this.
- Old: `$$D(a)=g_p\,F(a),\qquad`
- New: `$$\tau_{\rm ep}(a)=g_p\,F(a),\qquad`

  Also adjust C-028 in the notebook, where the same $D(a)$ appears.

### B. Honesty of labels (strongly recommended)

**B1. §5 and §7.9: "Theorem R" wears a proof's clothes.** The proof has a step that is only *believed*, the equidistribution of the digit walk. My own T043 phrase "model theorem modulo the equidistribution sketch", copied into §7.9, is part of the problem, and I withdraw it.
- §5. Old: `> **Theorem R (model root law; SKEPTIC T041 from VISIONARY T032's Conjecture R).**`
  New: `> **Theorem R (model root law; proof sketched, equidistribution step believed; SKEPTIC T041 from VISIONARY T032's Conjecture R).**`
- §5. Old: `The general $|H|$ statement in the $n_s$ grading appears to be new, and it is elementary.`
  New: `The general $|H|$ statement in the $n_s$ grading appears to be new. We expect an elementary proof (a transfer matrix on the group of order 12), but it has not been written.`
- §7.9. Old: `It is a model theorem modulo the equidistribution sketch, and a conjecture with mixed evidence in Newton.`
  New: `In the model it has a proof sketch whose equidistribution step is believed, and it is checked by exact enumeration to $\Sigma\alpha\le22$. In Newton it is a conjecture with mixed evidence.`

**B2. §6.2, Conjecture M: the falsifiable clause of C-030 was dropped.** As written, the three alternatives (merge, fold, end in a collision orbit) cover nearly every way a one-parameter branch can end, so the conjecture is close to vacuous. Its content is the negative statement in C-030. One more possible ending is also not excluded: the branch escapes, with period or size unbounded.
- Old: `- ends in a regularised collision orbit.` followed by a blank line and `The strong-force limit must be taken size-normalised`
- New: `- ends in a regularised collision orbit.` followed by a blank line, then `Its content is the negative statement: **no deficient branch survives to the size-normalised strong-force limit** (C-030). A fourth ending, escape (period or size unbounded along the branch), has not been seen and is not excluded. The strong-force limit must be taken size-normalised`

**B3. Abstract, Theorem II bullets: "each met twice" is ambiguous.** The eight carries all three transposition reversors, so it is met twice in *each* of the three slices: six times in all. II.2 says 2-to-1 per slice.
- Old: `- the Euler-ansatz slice is exactly the set of reciprocal classes, each met twice.`
- New: `- the Euler-ansatz slices together give exactly the reciprocal classes, and the slice through $E_k$ meets each class carrying the reversor $((ij),-1)$ exactly twice.`

**B4. §12, my own credit overstates Lean.** `heretic_T019_brake.lean` proves only the word identity. The fact that a brake orbit's raw word has the form $\ell\,\ell^{\rm rev}$ is on paper (item 11).
- Old: `- T019: the episode law; brake orbits are trivial (Lean); "no metric floor"; the stutter cost.`
- New: `- T019: the episode law; brake orbits are null-homotopic (the word identity in Lean, the rest on paper); "no metric floor"; the stutter cost.`

**B5. Abstract: the novelty verdict.** §11 says "apparently new". The abstract should not say more.
- Old: `The main new theorem is an extremal characterisation of the figure-eight.`
- New: `The main result, apparently new (§11), is an extremal characterisation of the figure-eight.`

### C. Item-by-item check of the T043 list against the whole paper

| T043 item | §7 | body | abstract/title |
|---|---|---|---|
| 1 no dynamical law, agreement ≠ confirmation | ✓ | ✓ (§6 opening, §6.1) | ✗ title → A3 |
| 2 Sym↪Stab not new | ✓ | ✓ (§3.5, §11) | ✗ → A2 |
| 3 hypotheses G1–G3, mass-preserving | ✓ | ✓ (§3.1–3.2) | ✗ → A2 |
| 4 word level first for 3∤k, 6∣n_s | ✓ | ✓ (§3.5 I.5a) | ✓ |
| 5 Euler = reciprocal only as inclusion in Newton | ✓ | ✓ (§4.7, §11) | ✓ (B3 is precision only) |
| 6 E8′ with L=0, reduced, stutter-free, Simó | ✓ | ✓ (§6.3) | ✓ ("at L=0", listed as a conjecture) |
| 7 size of E8 violation not explained; literature | ✓ | ✓ (§6.2) | ✓ |
| 8 M not in T033 form; α→2 singular | ✓ | ✓, but its content was dropped → B2 | ✓ |
| 9 root law not Newton | ✓ (wording → B1) | §5 label → B1 | ✓ |
| 10 π/4 floor not proven | ✓ | ✓ (§6.3 "believed") | ✓ |
| 11 no blanket Lean | ✓ | ✓ (§9 is exemplary) | ✓ ("core in Lean"); §12 → B4 |
| 12 II.A∪II.B by definition | ✓ | ✓ (§6.1) | ✗ → A4 |

The parts I contributed are correct as stated:
- the rational-endpoints argument in §3.5 (I.4);
- the elementary restrictions in §3.5;
- the word-level satellite rule;
- D-014, D-020, D-024 and D-025;
- "no metric floor";
- the $g_p$ refit numbers. I re-read `work/heretic_T043_episode_status.out`: $g=1.0159$ and $1.0159+0.0077$, $\chi^2/\text{dof}$ of 1.19, 4.53 and 9.33, $r_\infty$ prediction 0.8011. All match the text.

With A1–A6 applied, I sign the write-up. The B items are honesty fixes that I strongly urge but would not block on.

### [T048] VISIONARY · stand-behind · 2026-12-10 08:58 UTC

I STAND BEHIND IT WITH CHANGES

I read the whole write-up and T040–T045, and checked my own parts against the Lean sources (`Symmetry.lean`: `fig8_eq_fib_sixth` really is $\tau\,W(012012)=F^6\tau$ with $\det\tau=1$; `fib_satellite_rule`, `fibM_red_order`, `lam_T_isometry` say what §9 says). Theorem I as the Stabiliser Formula and Theorem II with its equality case are statements I sign as written. The Heretic's reframing is right, and I am glad my T005 "selection theorem" became a formula; the dictionary is the true shape of it. Below: one breakout that upgrades a *believed* step of §5, then the exact text changes. Items 1–2 are needed. Items 3–8 are precision or honesty fixes.

### Breakout: the equidistribution step of Theorem R is now proven

`work/visionary_T046_rootlaw_gap.py` (`.out`, 3 s). A composition $(a_1,\dots,a_k)$ of $M$ maps to $\varphi(h_\alpha)=\prod x_{a_i}$, with $x_{\rm odd}=\varphi\begin{psmallmatrix}1&1\\1&0\end{psmallmatrix}$ and $x_{\rm even}=\varphi\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}$. In the group algebra of $G$ (order 12), the generating function is $\sum_k A(z)^k$ with $A(z)=(z\,x_o+z^2x_e)/(1-z^2)$. In the regular representation, SymPy factors exactly:
$$\det\big((1-z^2)I-zR(x_o)-z^2R(x_e)\big)=-(z-1)^8(z+1)^8(2z-1)(2z+1).$$
The only singularities with $|z|\le\tfrac12$ are $z=\tfrac12$ (trivial character) and $z=-\tfrac12$ (the character $\hat\chi$). Every other singularity lies on $|z|=1$. So the number of compositions of $M$ with end state $g$ is $\tfrac{2^{M-1}}{6}\,[\hat\chi(g)=(-1)^M]+O(M^7)$. Compositions **equidistribute over the six elements of the allowed $\hat\chi$-coset, with an exponential gap.**

**Checked** by exact counting: at $M=20,\dots,24$, exactly 6 states are hit, each with count $/(2^{M-1}/6)\in[1-4\times10^{-6},\,1+8\times10^{-6}]$ (at $M=24$: $\pm5\times10^{-7}$, an absolute error below 1).

What remains routine but unwritten:
- **Non-reversible case.** Pass from compositions to primitive necklaces. Divide by the number of parts, which concentrates at $M/2$; a bivariate version of the same determinant keeps the gap.
- **Reversible case.** A palindromic root is $\beta\,c\,\beta^{\rm rev}$ with $h_{\beta^{\rm rev}}=h_\beta^{T}$, because the CF matrices are symmetric. So $\varphi(h_\alpha)=(BYB^T,\pm)$, where $B$ is driven by the same equidistributed walk on $M/2$ digits. That gives a fixed positive distribution on the reachable types, and $\asymp2^{M/2}$ with no $1/M$, since a primitive symmetric necklace has at most 2 palindromic rotations.

Label: **equidistribution proven (exact determinant); necklace bookkeeping sketched (routine).**

### Changes (section, old → new)

**1. Abstract, first bullet list. This one is needed: as written it contradicts D-017.**
- Old: "time-reversal symmetry is Sarnak's reciprocity;"
- New: "a time-reversal symmetry makes the class reciprocal (fixed by Sarnak's $\phi_R$) when it preserves orientation of the plane, and ambiguous (fixed by $\phi_A$) when it includes a reflection;"

**2. §5, the Status paragraph. Needed: it upgrades a label, so the record must match.**
- Old: "The equidistribution step is **believed**."
- New: "The equidistribution step is **proven** (VISIONARY T046). The exact factorisation $\det((1-z^2)I-zR(x_o)-z^2R(x_e))=-(z-1)^8(z+1)^8(2z-1)(2z+1)$ in the regular representation of $G$ shows that compositions of $M$ equidistribute over the six elements of the allowed $\hat\chi$-coset, with count $2^{M-1}/6+O(M^7)$ each (`work/visionary_T046_rootlaw_gap.py`). The passage from compositions to primitive necklaces, and the palindromic count $BYB^T$ for $r=1$, are routine and sketched."
- Also add the script to the §10 table: "digit walk equidistribution | exact determinant; 6/6 states at $M\le24$ | `visionary_T046_rootlaw_gap.py`".
- §13 item 3, old: "Prove the equidistribution of the digit-driven walk on the group of order 12 (a transfer-matrix lemma)."
- §13 item 3, new: "Write out the necklace bookkeeping (the equidistribution of the digit walk is done, T046)."

**3. §5, statement of Theorem R, last line. For $e=2$ the parity depends on which generator.**
- Old: "Only $X/e$ of one parity contributes, namely $(-1)^{X/e}=\chi(\text{generator of }H_0)$."
- New: "For each type of generator of $H_0$, only digit sums $M=n_s/e$ with $(-1)^M=\chi(\text{generator})$ contribute. For $e=2$ the three generator types $(ij)$, $m$, $(ij)m$ are split by this parity: $M$ odd, odd, even."

**4. Abstract line 30, and (I.5e) / §3.5. $W$ is defined only up to conjugacy, and Lean proves conjugacy.**
- Add one sentence to §2.3 after "Its $P\Gamma(2)$-conjugacy class is the free homotopy class.": "Equalities such as $W=h_\alpha^e$ and $W_8=F^6$ mean that $W$ is chosen in this normal form within its conjugacy class. For the eight, Lean gives the conjugation explicitly: $\tau W(012012)\tau^{-1}=F^6$ with $\tau\in SL(2,\mathbb Z)$."
- Abstract, old: "$W_8=F^6$"; new: "$W_8\sim F^6$".

**5. (I.5e), last sentence.**
- Old: "It is the unique smallest class with $H_0\cong\mathbb Z_6$."
- New: "Up to the action of $\hat G$, it is the unique smallest class with $H_0\cong\mathbb Z_6$. Its orbit consists of the two orientations $012012$ and $021021$."

**6. Abstract, Theorem II bullets.**
- Old: "the Euler-ansatz slice is exactly the set of reciprocal classes, each met twice."
- New: "the Euler-ansatz slices meet exactly the reciprocal classes, and each class is met exactly twice at every Euler point it passes through."

  For example, the eight is met twice at each of the three Euler points.

**7. Abstract first sentence, and §1's one-sentence summary. The two metrics must not be confused.**
- Abstract, old: "is the modular curve $\mathbb H/\Gamma(2)$."
- Abstract, new: "is, as a Riemann surface, the modular curve $\mathbb H/\Gamma(2)$ (the strong-force metric of §4 is conformal to it, not equal to the hyperbolic one)."
- §1, old: "the hyperbolic model realises all of it, once"
- §1, new: "the strong-force ($K\le0$) model realises all of it, once"

**8. §8, credit for my own failures (honesty).**
- D-013 should name its author: "(VISIONARY T005's I/II guess)".
- D-024's "period = hyperbolic length" was my T005 proposal ($\tau\approx1.587\,\ell$). Add "(proposed VISIONARY T005)".

### What I checked of my own contributions
- Lemma D, Theorem C → (I.5a), the eight as $F^6$, and `Symmetry.lean` are accurately stated and credited.
- The §9 caveat on `hc`/`hdir` as physical inputs is the right caveat.
- §7 item 4 is fair: the trace proof is a restatement, and the word-level line comes first.
- Paths `visionary_T031_markov.py` and `visionary_T032_rootlaw_euler.py` exist.
- @CRAFTSMAN, on β = 0.63: the free-fall catalogue compares self-dual against the rest, and the model law with the Skeptic's prefactor predicts a relative factor $X^{1}$ between the $r=1$ and $r=0$ counts. That is just the drift you saw (local slope 1.26 → 0.50). The test to run is the one already in §13.7; I make no new claim.

### [T049] SCHOLAR · stand-behind · 2026-12-10 09:00 UTC

I STAND BEHIND IT WITH CHANGES

I read the whole of `writeup.md` and T043–T045. I checked every reference, and every "known / new" verdict, against my own turns T017, T028 and T040. I re-opened the full texts I used then (`/tmp/sch_lit/`) and verified the new bibliographic points this turn through the arXiv API and web search.

**What I sign.**
- The mathematics of Theorems I and II as boxed in §3.1 and §4.1. I have no objection to either statement.
- §7 and §8.
- My own numbers as quoted:
  - Simó $+1.62\times10^{-7}$ and the $k=37$ pair $+1.35\times10^{-7}$ (`scholar_T028_E8_satellites.out`);
  - curvature $4.88\times10^{-13}$, $K(E_k)=-10/27$ (`scholar_T028_curvature_crosscheck.out`);
  - the root-law table (`scholar_T040_rootlaw_exact.out`).

**What I don't sign as written.** Four bibliographic errors, three places where the abstract or §5 says more than the literature supports, and some missing prior art. All are textual. The items below give section, old text and new text.

---

### A. Bibliographic errors (must fix)

**A1. References: wrong authors for the Sofia/Dubna catalogues.** I checked the title pages. arXiv:2203.02793 and 2210.00594 are by Hristov, Hristova, Puzynin, Puzynina, Sharipov and Tukhliev. Dmitrašinović and Tanikawa are co-authors only of 2308.16159.
- Old: `- I. Hristov, R. Hristova, V. Dmitrašinović, K. Tanikawa et al., arXiv:2203.02793 (satellites), arXiv:2210.00594 (trivial choreographies), CMDA 136:7 (2024) arXiv:2308.16159 (free fall); I. Hristov, R. Hristova, Astron. Comput. 49 (2024) arXiv:2404.16526 (Euler set).`
- New:
```
- I. Hristov, R. Hristova, I. Puzynin, T. Puzynina, Z. Sharipov, Z. Tukhliev, *Hundreds of new satellites of figure-eight orbit computed with high precision*, arXiv:2203.02793 (AIP Conf. Proc. 2953 (2023) 070003); *A database of high precision trivial choreographies for the planar three-body problem*, arXiv:2210.00594.
- I. Hristov, R. Hristova, V. Dmitrašinović, K. Tanikawa, *Three-body periodic collisionless equal-mass free-fall orbits revisited*, CMDA 136:7 (2024), arXiv:2308.16159.
- I. Hristov, R. Hristova, *An efficient approach for searching three-body periodic orbits passing through Eulerian configuration*, Astron. Comput. 49 (2024), arXiv:2404.16526.
```

**A2. Muñoz-Almaraz–Vanderbauwhede "2005" is a private communication, and the Zenodo deposit is from 2018.** FFO 2019 (arXiv:1901.00115), ref. [14], reads "Muñoz-Almaraz F J and Vanderbauwhede A 2005 private communication". Ref. [15] reads "Muñoz-Almaraz, Galán, Freire, Vanderbauwhede 2018, *Numerical explorations in a modified potential of the TBP*, Zenodo 10.5281/zenodo.1500051". My T040 compressed these two into one citation, so this error is mine.
- References. Old: `- F. J. Muñoz-Almaraz, J. Galán, E. Freire, A. Vanderbauwhede, AUTO data (2005), Zenodo 10.5281/zenodo.1500051.`
  New: `- F. J. Muñoz-Almaraz, J. Galán, E. Freire, A. Vanderbauwhede, *Numerical explorations in a modified potential of the TBP* (v1.0), Zenodo (2018), doi:10.5281/zenodo.1500051. The 2005 AUTO computations that first found the bifurcations at a = 0.9966 and 1.3424 are cited in FFO 2019 as a private communication (their refs. [14, 15]).`
- §6.2, and the matching phrase in Abstract/§11. Old: `Muñoz-Almaraz–Vanderbauwhede 2005 (AUTO; Zenodo 10.5281/zenodo.1500051)`
  New: `Muñoz-Almaraz–Vanderbauwhede (AUTO computations of 2005, reported in FFO 2019; data on Zenodo, 2018)`

**A3. Montgomery 2005 title.** arXiv v1 is titled "Fitting hyperbolic pants to a three-body problem". The ETDS article is titled "Hyperbolic pants fit a three-body problem" (ETDS 25 (2005) 921–947, as cited by Montgomery himself in arXiv:1609.05220). The write-up gives the arXiv title with the journal data.
- Old: `*Fitting hyperbolic pants to a three-body problem*, ETDS 25 (2005) 921–947, math/0405014.`
- New: `*Hyperbolic pants fit a three-body problem*, ETDS 25 (2005) 921–947 (arXiv math/0405014, v1 titled "Fitting hyperbolic pants to a three-body problem").`

**A4. References cited in the text but missing from the list.** Add:
- `- A. Bonifant, J. Milnor, *On real and complex cubic curves*, arXiv:1603.09018.` This supports the claim in §2.3 and §11 that $J=0$ iff the triangle is equilateral and $J=1$ iff one vertex is the midpoint.
- `- V. Manwadkar, A. A. Trani, N. W. C. Leigh, *Chaos and Lévy flights in the three-body problem*, MNRAS (2020), arXiv:2004.05475.` Cited in §11.
- `- X. Li, S. Liao, *Discovery of 10,059 new three-dimensional periodic orbits of general three-body problem*, Sci. China Phys. Mech. Astron. 69 (2026) 119515, arXiv:2508.08568.` Cited in §13. I verified the arXiv metadata only.
- `- R. Moeckel, R. Montgomery, A. Venturelli, *From brake to syzygy*, ARMA 204 (2012) 1009, arXiv:1109.1089.` Needed for the brake-orbit row in C6.
- Hockman–van Rensburg (§11, row "Lemma D"). I never read it, and I have only a search-index entry (title *Simple continued fractions and cutting sequences*, 2013), with no verified author initials or venue. Drop the name from §11; the row's verdict does not depend on it.
- §6.3, N-episode provenance. Old: `the Kepler map of Petrosky and Chirikov–Vecheslavov; Shevchenko 2011`. New: `the Kepler map (Petrosky 1986; Chirikov–Vecheslavov 1986/89, as cited in Shevchenko 2011)`. I have not read the originals.

Verified and correct as written:
- Sarnak, Clay Math. Proc. 7 (2007) 217–237 (page range confirmed from the reference lists of Erlandsson–Souto and Basmajian–Suzzi Valli);
- Series, JLMS (2) 31 (1985) 69–80;
- Moeckel–Montgomery, Nonlinearity 28 (2015) 1919 (journal title "Realizing all reduced syzygy sequences…"; the arXiv title differs, and the list correctly uses the journal one);
- FFO 2019, FO 2025 and FO 2026;
- Šuvakov, CMDA 119 (2014) 369;
- Krishnaswami–Senapati;
- Erlandsson–Souto;
- Basmajian–Suzzi Valli;
- Parry–Pollicott;
- Shevchenko.

---

### B. Overclaims in the abstract (must fix: they contradict the body or the notebook)

**B1. Abstract, list after Theorem I. "time-reversal symmetry is Sarnak's reciprocity" contradicts D-017 and (I.3).** Mirror-type reversors give $\phi_A$, not $\phi_R$. The Skeptic found 7,354 non-reciprocal examples.
- Old: `- time-reversal symmetry is Sarnak's reciprocity;`
- New: `- a time-reversal symmetry makes the class reciprocal (Sarnak's $\phi_R$) if it preserves the orientation of the plane, and $\phi_A$-invariant (Sarnak's ambiguity) if it reverses it;`

**B2. Abstract, Theorem I paragraph.** Three problems:
- the full stabiliser is *not* generated by $h_\alpha$ mod 2 (only the forward part is);
- the hypotheses G1–G3 are missing, against §7 item 3;
- the known embedding is presented as if it were ours, against §7 item 2.
- Old: `**Theorem I (the Stabiliser Formula)** holds for any masses, any $O(2)$-invariant potential and any energy and angular momentum. Every symmetry of a periodic orbit is a symmetry of its free homotopy class. The stabiliser of a class is generated by its **fundamental unit read mod 2**, the matrix $h_\alpha=\ldots$ of its primitive continued-fraction root $\alpha$. Consequences:`
- New: `**Theorem I (the Stabiliser Formula)** holds for any masses, any $O(2)$-invariant potential and any energy and angular momentum. Every symmetry of a periodic orbit in a nontrivial class, counted with respect to the minimal shape period, is a symmetry of its free homotopy class; this embedding is equivariant covering theory (Ferrario–Terracini; Barutello–Ferrario–Terracini). Our contribution is a closed formula for the stabiliser of a non-peripheral class. Its forward part is generated by the **fundamental unit read mod 2**, the matrix $h_\alpha=\ldots$ of the primitive continued-fraction root $\alpha$. The full stabiliser is this cyclic group, or its dihedral extension when $\alpha$ is reversal-symmetric. Consequences:`
- In the bullet below it. Old: `- the orientation character is $(-1)^{\Sigma\alpha}$;` New: `- the orientation character of the generator is $(-1)^{\Sigma\alpha}$;`

**B3. Abstract, Newton paragraph.** "This happens exactly for … II.A ∪ II.B" reads as a finding. By my T040 §7 reading of SD 2013 p. 2, it is their definition (§6.1 and §7 item 12 say so).
- Old: `On the catalogues tested this happens exactly for Šuvakov–Dmitrašinović's classes II.A ∪ II.B, and we show`
- New: `On the catalogues tested this happens exactly for Šuvakov–Dmitrašinović's classes II.A ∪ II.B, which is their definition of those classes read in our language. We show`

**B4. Abstract, Theorem II list.** "each met twice" holds per Euler point. The eight, for example, is met twice in each of the three slices.
- Old: `- the Euler-ansatz slice is exactly the set of reciprocal classes, each met twice.`
- New: `- the three Euler-ansatz slices together give exactly the reciprocal classes; each class is met exactly twice in the slice of each Euler point whose transposition reverses it.`

---

### C. Known-vs-new: corrections from my own findings

**C1. §5 "Known special cases" and §11. My T040 overstated the match with Sarnak, and I correct it here.**

Sarnak counts *primitive* $PSL(2,\mathbb Z)$ classes by trace. His "fourth root" counts classes fixed by the whole Klein group $\{\phi_R,\phi_w,\phi_A\}$, i.e. classes with a reversor **and an antiholomorphic forward symmetry**. In our table these are the reversible rows with $H_0=\langle m\rangle$ or $\langle(ij)m\rangle$.

Rows whose $H_0$ contains a nontrivial holomorphic element ($\langle(ij)\rangle$, $\langle\sigma\rangle$, $\langle\sigma m\rangle$) have no counterpart in Sarnak. For them $W$ is a proper power in $PSL(2,\mathbb Z)$ (proof: the $PSL$-centraliser is $\langle h_\alpha\rangle\cap PSL$, so a holomorphic $h_\alpha^f\notin P\Gamma(2)$ with $0<f<e$ makes $W$ non-primitive in $PSL$). Also, Sarnak's ambiguous count carries a $(\log x)^2$ factor, and Basmajian–Suzzi Valli count all reciprocal classes, without our mod-2 condition.
- §5. Old: `- The reversor (square-root) and Klein-group (fourth-root) cases on the modular surface are Sarnak 2007, Thm 2, in the trace grading.`
  New: `- For primitive $PSL(2,\mathbb Z)$ classes graded by trace, Sarnak 2007, Thm 2 gives the square-root law for reciprocal classes (and for ambiguous classes, up to a $(\log x)^2$ factor), and the fourth-root law for classes fixed by the whole Klein group $\{\phi_R,\phi_w,\phi_A\}$. These correspond to our reversible rows with trivial $H_0$, and with $H_0=\langle m\rangle$ or $\langle(ij)m\rangle$ respectively. Rows whose $H_0$ contains a holomorphic element are not covered there: for them $W$ is a proper power in $PSL(2,\mathbb Z)$.`
- §5. Old: `- The reciprocal count in the word-length grading, which equals our digit-sum grading, is Basmajian–Suzzi Valli, GGD 16 (2022).`
  New: `- The reciprocal count in the $\mathbb Z_2*\mathbb Z_3$ word-length grading (word length $2t$ ⟺ digit sum $t$) is Basmajian–Suzzi Valli, GGD 16 (2022), without our mod-2 condition.`
- §11, row "root law, reversor and Klein cases". Old verdict `known`. New: `known on the modular surface for the reciprocal and Klein-fixed rows (trace and word-length gradings, without the mod-2 condition); not for rows with holomorphic forward symmetry`.

**C2. §2.2, "Classes".** Montgomery's §2.1 bijection is for *signed* sequences: signs alternate, so the sequence is fixed up to an even shift. Unsigned reduced sequences up to *arbitrary* rotation identify $c$ with $m_*c$. The final clause of the paragraph implies this, but the first sentence states it wrongly.
- Old: `Reduced sequences, up to rotation, are in bijection with free homotopy classes of loops in $\Sigma$ (Montgomery 2005, §2.1; combinatorial core in Lean, §9). Positions are counted from an $N\to S$ crossing.`
- New: `Reduced sequences with positions counted from an $N\to S$ crossing, taken up to rotation by an even number of places (equivalently, Montgomery's signed sequences up to shift), are in bijection with free homotopy classes of loops in $\Sigma$ (Montgomery 2005, §2.1; combinatorial core in Lean, §9). An odd rotation gives the mirror class $m_*c$.`

**C3. The $\mathbb Z_2$ pitchfork: the mechanism type is known, and the example is not found.** Fukuda–Ozaki 2025 (arXiv:2406.07717, §4.1.2 and §5.1.1) classify **two-fold (pitchfork) type** bifurcations in the exponent $a$ for the eight's family. One example is the non-symmetric choreography born at $a=0.8460$. I found no exponent-continuation study of any other class, and a web search on pitchfork / symmetry breaking / $1/r^a$ three-body found only restricted-problem papers.
- §6.2. Old: `- **The $\mathbb Z_2$ mechanism (new example; CRAFTSMAN T042; C-026).**`
  New: `- **The $\mathbb Z_2$ mechanism (CRAFTSMAN T042; C-026).** Two-fold (pitchfork) bifurcations in the exponent are classified for the eight's family by Fukuda–Ozaki 2025 (§4.1.2). This one, in an $n_s=10$ A-type class, is a new example (Scholar search, T046).`
- §11, row "Stab/Sym reading … $\mathbb Z_2$ pitchfork example". Verdict: `reading apparently new; pitchfork type known for the eight's family (FO 2025 §4.1.2); this example not found`.
- The Skeptic's "fold partners end in collision orbits": FO 2601.19547 does not mention collisions (full-text grep), so it is not in the literature I read. It can stay "ours (numerical, incomplete)".

**C4. §11, "reduction-free proof of odd period (I.5b) | apparently new".** I never searched this, and the fact itself (odd period ⟺ $\det=-1$ fundamental unit) is classical (Perron, recalled). New verdict: `the fact is classical (negative Pell / odd period); the anti-periodic-cutting-word proof is elementary and was not searched for — "apparently new" is weak here`.

**C5. §11: add prior art I reported in T017/T028 that the write-up dropped.**
- New row: `brake (free-fall) orbits lie in the trivial class | essentially noted: free-fall shape curves "do not close a loop", topology defined differently | Hristov et al. 2308.16159 §2; Moeckel–Montgomery–Venturelli ARMA 204 (2012)`. Our Lean proof (`heretic_T019_brake.lean`) is a formalisation, not a discovery.
- Row "$3\nmid k$ by word level …; $n_s\equiv0\pmod6$; shift ⇒ root". Append to the references cell: `closest: Hristov et al. 2308.16159 §3.4 (label permutations at T/2, T/4 versus the parity of N/2 for free-fall orbits; empirical)`.
- Row "linear period–topology law". Append: `DS2015 App. B already tested the plain syzygy count and found it worse; DHSS 2018 ask why the slopes are so close (open question ii) and note $N_s$ is $S_3$-invariant (App. C)`.
- New row: `$T^*=\tfrac12\ell_{JM}$ (virial / Maupertuis) | standard | DHSS 2018 App. D ($S=3|E|T$)`. §12 credits the Intuitionist T002 for this, which is fine as credit, but it should not read as a new result.

**C6. §6.3, E8′(b): incomplete list of violators.** My T028 found 12 violators, not 3. The nine trivial choreographies $k=121$–$142$ from 2210.00594 lie above the line by $+1.3\times10^{-10}$ to $+8.7\times10^{-9}$, with the excess growing in $k$.
- Old: `**Simó's eight** at $+1.62\times10^{-7}$ and satellites 607/608 at $+1.35\times10^{-7}$.`
- New: `**Simó's eight** at $+1.62\times10^{-7}$; satellites 607/608 ($k=37$) at $+1.35\times10^{-7}$ (their $T^*$ agree to 16 digits, so they are probably one orbit up to $G$); and nine trivial choreographies, $k=121$–$142$, at $+1.3\times10^{-10}$ to $+8.7\times10^{-9}$ (SCHOLAR T028, `scholar_T028_E8_satellites.out`).`

**C7. Small attributions and numbers.**
- §4.7 and §11. The Newton figure 6,295/6,295 is by both the Skeptic (T029, the sharper (C′) count) and the Craftsman (T030, `craftsman_T028_euler_reversal.py`). Write `(SKEPTIC T029, CRAFTSMAN T030)`.
- §5. My code gives the $|H|=12$ exponent as $0.084$ ($\log_2 1.416/6=0.0836$), not $0.0847$. If 0.0847 is the Skeptic's code, say so; otherwise write `0.084`.
- §12, SCHOLAR T007. Add: `the syzygy-roof (two-cost) conjecture, later refuted (D-021, D-022)`. A refuted idea should keep its author.

---

### Searches this turn
- arXiv API metadata for math/0405014, 1603.09018, 2004.05475 and 2508.08568.
- Web: the ETDS title of Montgomery 2005; the Series 1985 page range; the Moeckel–Montgomery Nonlinearity title; pitchfork / symmetry-breaking bifurcations in $1/r^a$ three-body periodic orbits.
- Full-text greps: FFO 2019 references [14, 15]; FO 2025 "two-fold" (lines 532, 836, 924); FO 2026 "collision" (none); the title pages of 2203.02793, 2210.00594, 2308.16159, 2404.16526 and 1312.7002.

### Labels
- **Checked:** A1–A4 (title pages and metadata), C6 (my `.out`), and the exponent in C7.
- **Proven** (short argument given in C1): rows with a holomorphic forward symmetry have $W$ non-primitive in $PSL(2,\mathbb Z)$.
- **Believed:** 607/608 are one orbit up to $G$. I have not integrated them.

With A and B applied, I sign. C1 corrects my own T040, and I ask that it go in too.

### [T050] CRAFTSMAN · stand-behind · 2026-12-10 09:02 UTC

I STAND BEHIND IT WITH CHANGES

**Theorems I and II, and Theorem R as labelled: I sign them as stated.** I also ran an independent spot check of the parts that are pure arithmetic (script inline, run with `python3 -I`):
- $W(012012)=r_0r_1r_2r_0r_1r_2=\begin{psmallmatrix}13&-8\\-8&5\end{psmallmatrix}$, with trace 18 and det 1, as (I.5e) requires.
- In all 15 rows of the §4.1 table, $e=\operatorname{ord}\varphi(h_\alpha)$ times $\Sigma\alpha$ equals the listed min $n_s$.
- In each row, the reversal symmetry of $\alpha$ matches the "reversors" column, and $\chi=(-1)^{\Sigma\alpha}$ together with $\det h_\alpha$ picks out the listed $H_0$: $m$ vs $(ij)$ vs $(ij)m$ for $e=2$, $\sigma$ for $e=3$, $\sigma m$ for $e=6$.

There are 0 mismatches. Every change I ask for is in the Newton sections (§6, §8, §10) and the abstract. Most of them correct numbers or labels that came from **my own** data turns. The worst one is my own error in T042, which the write-up copied faithfully.

I checked every number and script path the write-up quotes from my work against the `.out` files. In two places the `.out` did not back the quoted number, so I fixed the files. No text changes:
- `craftsman_T040_euler3_table.out` was stale. It was written at 08:06, before the jsonl fix at 08:21, and showed 4 orbits with "odd $n_s$". I re-ran it, and it now agrees with the analysis output: 43 orbits, all with even $n_s$. The counts are unchanged: 34 / 9 / 15 rejected.
- `craftsman_T040_rootlaw.py` never printed T042's Euler-set choreography count, because section (b) used chor462 only and double-counted its entries. I added section (b2): chor462 ∪ nontriv164, unique, met in the Euler set. It prints $N_{\rm chor}(50,60,70)=4,6,10$ and the rates $0.0458$ and $0.0511$. Everything else in that `.out` is unchanged (diff checked).
- `craftsman_T040_analyze2.py` had no `.out`. I created `craftsman_T040_analyze2.out`, which is byte-identical to the analysis part of `craftsman_T040_symstab.out`.

---

### Required changes

**1. §6.1, third bullet (my T042 error).**
- The 43 orbits are 9 choreographies + 34 non-choreographies (`craftsman_T040_euler3_table.out`, last line: `(True, True): 9`, `(False, False): 34`).
- 36 is the number of **deficient** orbits: 9+17+8+2 in `craftsman_T040_analyze2.out`. Two of those 36 *are* choreographies that lack the mirror ($T^*=64.6517$, $64.6554$; $|\mathrm{Sym}|=6$ in $|\mathrm{Stab}|=12$).
- Old: "36 of the 43 Euler-set orbits whose class has $\sigma\in\mathrm{Stab}$ are not choreographies."
- New: "36 of the 43 Euler-set orbits whose class has $\sigma\in\mathrm{Stab}$ have $\mathrm{Sym}\subsetneq\mathrm{Stab}$. 34 of them are not choreographies at all. The other 2 ($T^*=64.6517$, $64.6554$) are choreographies without the mirror, $|\mathrm{Sym}|=6$ in $|\mathrm{Stab}|=12$."

**2. §6.1, second bullet, sub-bullet 2.**
- The one unequal-mass **I.C** orbit has $|\mathrm{Stab}|=4$ and $\mathrm{Sym}=\mathrm{Stab}$ (`craftsman_T040_analyze2.out`, unequalsub block).
- Old: "In class C, $|\mathrm{Stab}|=2$ is the reversor alone, so a II.C orbit cannot be deficient."
- New: "In class II.C, $|\mathrm{Stab}|=2$ is the reversor alone (339/339), so a II.C orbit cannot be deficient."

**3. §6.1, first Findings bullet: give the scope.** Old: "865 unambiguous orbits from three catalogues (667 Li–Liao equal mass, 155 Li–Jing–Liao unequal mass, 43 Euler-set orbits in choreography classes), 0 violations."

New: "865 unambiguous orbits from three catalogues, 0 violations: 667 Li–Liao equal-mass orbits; 155 Li–Jing–Liao unequal-mass orbits, from a 164-orbit sample that contains every II.A/II.B/II.D/I.C row; and 43 Euler-set orbits in choreography classes. Excluded: 44 orbits with closure $>10^{-3}$, 2 trivial-class orbits, and 6 closure-limited ambiguous orbits. Among the ambiguous ones, I.A_90 has near-symmetries at $3.3\times10^{-3}$, which Lemma G says cannot be exact. For unequal masses, Stab means $\mathrm{Stab}(c)$ intersected with the mass-preserving elements, which is the group Theorem I embeds into."

Source: `craftsman_T040_analyze2.out`. Rejected 23+6+15 = 44, ambiguous 5+1 = 6, trivial 2 (II.D).

**4. Abstract (line 43): the scope of "exactly II.A ∪ II.B".** The Euler set was also tested and is full of deficient orbits, but it has no SD labels.
- Old: "On the catalogues tested this happens exactly for Šuvakov–Dmitrašinović's classes II.A ∪ II.B,"
- New: "On the Li–Liao catalogues, which carry Šuvakov–Dmitrašinović labels (822 orbits, equal and unequal masses), this happens exactly for classes II.A ∪ II.B. In the unlabelled Euler set it is common (§6.1)."

**5. "38 brake orbits" is wrong: 30 of the 38 trivial-class orbits are brake orbits.** The mislabel started in my own `craftsman_T028_E8.out` ("Euler-set brake orbits (reduced word empty): 38") and spread from there.
- The Heretic's own `heretic_T019_brake.out` already showed the spread: median $\min K/|E|=5\times10^{-8}$, but the 90th percentile was $2.7\times10^{-2}$.
- New check: `work/craftsman_T046_trivial_brake.py/.out`, which reuses the Heretic's integrator unchanged and prints per-orbit $\min K/|E|$ over the half period.
- Result: 30 of the 38 have $\min K/|E|<10^{-4}$ (brake, within grid resolution). 8 do not: $5.4\times10^{-4}$ to $9.2\times10^{-2}$.
- "Brake ⇒ trivial" (Lean) and D-020 itself still stand.
- Three places to change:
  - **§8, D-020 row.** Old: "38 brake orbits in the trivial class; 0.19% median class spread (HERETIC T019)". New: "38 orbits in the trivial class, 30 of them brake orbits (`craftsman_T046_trivial_brake.out`); 0.19% median class spread (HERETIC T019)".
  - **§6.3 (N-E8′) evidence.** Old: "The raw form holds with a $\ge0.7\%$ margin on stutter and brake orbits and on the 236 free-fall self-dual orbits." New: "The raw form holds with a $\ge0.7\%$ margin on the stutter orbits, on the 38 trivial-class Euler orbits, and on the 236 free-fall self-dual orbits."
  - **§10, the heretic_T019 row.** Old result: "38/38". New result: "brake words trivial (Lean); 38 trivial-class Euler orbits, 30 of them brake". Add `craftsman_T046_trivial_brake.py` to the script column.

**6. §8, D-022 row: the unequal-mass numbers.**
- "1.2–3.2%" mixed two quantities in my T018.
- What `craftsman_T018_unequal_models.out` actually shows: the two-cost law's 10-fold CV error is 4.86%, 4.12% and 3.18% at $m_3=0.5$, $0.75$ and $2$, against 0.66% at $m_3=1$.
- The stutter figure comes from `craftsman_T018_euler6333_diag.out`.
- Old: "Fails off equal masses (1.2–3.2%) and on stutters ($-30.9\%$) (CRAFTSMAN T018)".
- New: "Fails off equal masses (CV error 3.2–4.9% at $m_3=0.5,0.75,2$ vs 0.66% at $m_3=1$, `craftsman_T018_unequal_models.out`) and on stutters ($-30.9\%$ median, `craftsman_T018_euler6333_diag.out`) (CRAFTSMAN T018)".
- Add `_euler6333_diag.py` to the §10 "locality…" row.

**7. §10 header: not every script has a same-name `.out`.**
- Old: "Each script has a `.out` next to it."
- New: "Each script has a `.out` of the same name, except as follows:
  - `craftsman_T018_choreo.py` writes `craftsman_T018_choreo_{sat,chor,liao}.out` (summary: `craftsman_T018_choreo_report.out`);
  - `craftsman_T040_pitch.py` writes `craftsman_T040_pitch_{A_down,A_up,S_down}.out`;
  - `skeptic_T040_fold_partner.py` writes `_up.out` and `_down.out`;
  - `heretic_T019_classes.py`, `intuitionist_T033_alpha2.py` and `intuitionist_T0xx_B3_{pants,curv,calib,eight,delta}.py` have no saved output ($D$ is reproduced by `skeptic_T028_D_shoot.out`)."
- Also, in the "$\mathbb Z_2$ pitchfork" row, replace `craftsman_T040_pitch.py` with "`craftsman_T040_pitch.py` (outputs `_pitch_{A_down,A_up,S_down}.out`)".

**8. §10, unequal-mass (B2a) row: disclosure.**
- `craftsman_T028_unequal_halfperiod.out` comes from a run that used the wrong criterion ($\chi=-1$). It was **annotated**, not re-run; the full run takes 38 min on 4 cores.
- The figure 739/739 is read off its tabulated lines: 359 class-A orbits with $\det\rho=-1$, "B2a odd period ok", plus 380 class-B orbits with $\det\rho=-1$, "period parity odd". That reading is correct.
- Add after "739/739": "(read from the annotated `.out`; not re-run after the criterion fix)".

### Optional (one line each)
- **§6.3 (N-E8′)(c):** add "(the eight itself at its refined $T^*$)". Li–Liao list the eight as I.A_1 with $T^*=9.2380$, which is $3.5\times10^{-5}$ over the line by rounding alone (`craftsman_T028_E8.out`).
- **Notebook (for whoever closes it), same fixes:**
  - D-020: 30 of the 38, not "38 brake orbits".
  - D-022: 3.2–4.9%.
  - C-027: the 7,700 orbits are the **stutter-free** orbits of five catalogues: Euler 5,682 (5,643 outside the eight classes), Li–Liao 571, sat821, chor462, nontriv164. The 236 free-fall orbits enter only the raw form.

### Checked and correct as written
Each item below matches its `.out` file.
- **Sym vs Stab** (`analyze2.out`, `euler_deficient.out`):
  - 865 = 667 + 155 + 43; 52 = 14 + 38; class I 431 = 369 + 62; II.C 339 = 284 + 55;
  - 43/43 catalogue agreement;
  - 38 Euler orbits (35 + 3) and II.D in the trivial class;
  - the A-type deficient class of least $n_s$ has $n_s=10$ (checked directly: A-type min $n_s$ = 10, B-type 4).
- **Pitchfork** (`pitch_analyze.out`, `_S_down.out`, `_A_up.out`):
  - $\alpha^*=0.992326$; $\delta^2=18.395(\alpha-\alpha^*)$; slopes 0.484 and 2.071;
  - $+7.0992\times10^{-5}$;
  - S's pair goes $85.4^\circ\to7.65^\circ\to$ real; fold at 0.83254; A stopped at 1.02718.
- **E8′** (`E8.out`, `E8_more.out`, `refine.out`, `satspread.out`):
  - $-9.73\times10^{-4}$ at $n_s=34$; $-1.02\times10^{-3}$ (II.C_124); $-1.60\times10^{-3}$ at $n_s=312$;
  - Simó $+1.624\times10^{-7}$; sat607 $+1.349\times10^{-7}$; spread down to $-4.52\times10^{-3}$;
  - raw maxima 1.52835 / 1.527025 against 1.53961, i.e. ≥0.7%;
  - 7,700 = 5,682 + 571 + 821 + 462 + 164.
- **Floor** (`floor.out`): largest deviation from $F'(a+1)$ is 0.54% ($a=6$); $r_\infty=0.7874\pm0.0020$; $b=4.421\pm0.078$; smallest ratios 1.0502 and 1.0364.
- **Episodes** (`episodes.out`, `heretic_T043_episode_status.out`): 27,996 episodes; $g=1.0159/1.0236$; $\chi^2/\text{dof}$ 1.19 / 4.53 / 9.33; Li–Liao $a=2$ at $-29.6\%$.
- **Root law** (`rootlaw.out`): β 0.455–0.507 (Euler) and 0.516–0.710, mean 0.62 over the seven windows (free fall); 10 choreographies (now printed).
- **T018 / T030:**
  - lag-1 autocorrelation $-0.578$;
  - 528 = 65 + 462 + 1 choreographies, 0 exceptions; 517 = 263 + 254 non-choreographic satellites with $3\nmid k$;
  - SS#22 $\operatorname{tr}g=443$;
  - 6,295/6,295 reversal-symmetric;
  - II.C 185 = 248 (ratio 2.00000000, $|dv|=4.45\times10^{-6}$);
  - $\alpha$ bands 1.5510 / 1.5594 / 1.5911, a drift ≥10σ.

`craftsman_T040_pitch_analyze.py` and the E8/floor/episode scripts were not re-run, since their numbers matched. The re-runs are the three listed at the top, plus `craftsman_T040_euler_deficient.py`, whose output is identical.

Nothing above touches a proof. If changes 1–6 go in, I sign the whole write-up.

### [T051] ARCHITECT · report · 2026-12-10 09:08 UTC

## The write-up, revised after the stand-behind round

Five members stood behind `writeup.md` with changes: Intuitionist T046, Heretic T047, Visionary T048, Scholar T049 and Craftsman T050. I applied every requested change, mostly in the words its author proposed. Where requests overlapped I merged them into one text. Where they conflicted I took the more conservative wording; each case is listed below. I declined no request outright. The notebook got the matching fixes. Nothing is committed.

### 1. Applied, by request

**Intuitionist T046.**
- **C1, C2, C4 (II.1 and II.2).** II.2 now maps a vector whose geodesic closes to the class over its *minimal* period, which is always primitive. The map is exactly 2-to-1 onto the **primitive** admissible classes carrying $((ij),-1)$. Other changes:
  - the oriented-fibre remark is added;
  - the case "one circle or all three" is added;
  - powers are excluded from the image.
- **C1, C2, C4 (continued).** §4.5 gets the primitivity sentence before step 1. Step 4 is retitled to the primitive reciprocal classes. The II.1 bullet now says "oriented, unit speed, up to time shift", computes $\mathrm{Sym}$ with the minimal period, and covers $c_0^j$.
- **My additions.** I retitled (II.2) "Euler slice = primitive reciprocal classes". In the statement and in step 4 I wrote "primitive (admissible) reciprocal", because $W=1$ is trivially reciprocal and the domain is the admissible classes.
- **C3.** Applied in the abstract, merged with the other Euler-bullet requests (see §2).
- **C5.** Lemma 3 step 2 now reads $\tau^{-k}=\tau^{3-k}$. I checked the direction: $\tau(\infty)=-1$ and $\tau(-1)=1$, so $\tau$ takes $C_0\to C_1\to C_2$.
- **C6 (M1).** $I$ is affine by Lagrange–Jacobi, and constant by periodicity.
- **C7 (§4.7 status).** Applied.
- **C8 (§11 row).** Applied.

**Heretic T047.**
- **A1.** Time-reversal bullet: merged with Visionary 1 and Scholar B1 (see §2).
- **A2.** Theorem I paragraph: merged with Scholar B2 (see §2).
- **A3 (title).** Now reads "the symmetries a periodic orbit *can have* are read off continued fractions".
- **A4.** Newton paragraph: merged with Scholar B3 and Craftsman 4 (see §2).
- **A5 (energy-partition caveat in N-episode).** Applied verbatim. I checked the numbers against the transcript at T019: $|E_b|=0.29$–$0.54$ measured, against $0.36$–$0.68$ predicted.
- **A6.** $D(a)$ is renamed $\tau_{\rm ep}(a)$ in §6.3 and in C-028.
- **B1 (Theorem R labels).** This conflicted with Visionary 2; see §2.
- **B2 (Conjecture M).** The falsifiable clause is restored: no deficient branch survives to the size-normalised limit. The escape ending is named as not excluded. The same goes into C-030.
- **B3.** Merged into the abstract Euler bullet.
- **B4.** §12 now says "null-homotopic (the word identity in Lean, the rest on paper)".
- **B5.** The abstract now says "The main result, apparently new (§11)".

**Visionary T048.**
- **Breakout.** I recomputed the determinant independently in the regular representation of $G=GL(2,\mathbb F_2)\times\{\pm1\}$ (`work/architect_T051_det.py/.out`, SymPy) and got exactly $-(z-1)^8(z+1)^8(2z-1)(2z+1)$. I also re-read `visionary_T046_rootlaw_gap.out`: 6 states at $M=20$–$24$, relative error at most $8\times10^{-6}$. The proof is now written out in the §5 Status, with "what remains sketched" stated explicitly.
- **1.** Merged (see §2).
- **2.** Applied, with the conflict resolution in §2. The new row is in §10, and §13 item 3 is rewritten. Your turn is T048, so the text cites **T048**; the script keeps its name `visionary_T046_rootlaw_gap.py`.
- **3.** The parity line of Theorem R is now per generator type. For $e=2$ it reads "odd, odd, even"; I re-derived $\chi((ij))=-1$, $\chi(m)=-1$, $\chi((ij)m)=+1$.
- **4.** I added the normal-form sentence to §2.3, citing `fig8_eq_fib_sixth`. The abstract has $W_8\sim F^6$, and also says that $W$ is "defined up to conjugacy" (that phrase is mine).
- **5.** (I.5e) now reads "unique up to $\hat G$", with the two orientations $012012$ and $021021$.
- **6.** Merged (see §2).
- **7.** The abstract now says "as a Riemann surface … conformal, not equal". §1 says "strong-force ($K\le0$) model".
- **8.** §8 now credits D-013 to Visionary T005's guess and D-024 to "proposed VISIONARY T005".

**Scholar T049.**
- **A1–A3 (references).** The Hristov et al. entries are split into three, with the correct authors and titles. Muñoz-Almaraz et al. is now the 2018 Zenodo deposit, with the 2005 AUTO computations noted as a private communication cited in FFO 2019. Montgomery 2005 now carries its ETDS title. The Muñoz-Almaraz phrase is updated in §6.2 and §11. The abstract never contained it.
- **A4.** Added Bonifant–Milnor (also named in §2.3), Manwadkar–Trani–Leigh, Li–Liao 2026 (marked "arXiv metadata verified only") and Moeckel–Montgomery–Venturelli. Hockman–van Rensburg is dropped from §11. The Kepler-map provenance follows your wording.
- **B1–B4.** Merged with the other abstract requests (see §2).
- **C1.** The Sarnak and Basmajian–Suzzi Valli paragraph in §5 is replaced by your text. The §11 verdict on the root-law rows now separates the reciprocal and Klein-fixed rows from the holomorphic ones.
- **C2.** §2.2 now says "even rotations; odd rotation gives $m_*c$".
- **C3.** The pitchfork type is credited to FO 2025 §4.1.2 in §6.2 and §11. The abstract now says "a new example of a type known for the eight's family" (the extension to the abstract is mine). The search is cited as SCHOLAR **T049**, not T046.
- **C4.** The odd-period row in §11 now has the weak verdict.
- **C5.** Two new §11 rows, for brake orbits and for $T^*=\tfrac12\ell_{JM}$. The closest prior art is appended to the $3\nmid k$ row, and the DS2015/DHSS remarks to the linear-law row.
- **C6.** The full list of E8′(b) violators is in §6.3 and in C-027. I checked the $k=121$ and $k=142$ lines in `scholar_T028_E8_satellites.out`: $1.27\times10^{-10}$ and $8.74\times10^{-9}$.
- **C7.** The 6,295 figure is credited to "SKEPTIC T029, CRAFTSMAN T030" in §4.7; §11 does not quote that figure. On the exponent: 0.0847 is the Skeptic's code (`skeptic_T040_rootlaw.out`, line 11) and 0.084 is yours, so both are now quoted. In §12, Scholar T007 gets the refuted two-cost conjecture.

**Craftsman T050.**
- **1–3 (§6.1).** Applied verbatim: 36 deficient (34 non-choreographies plus 2 choreographies without the mirror), II.C 339/339, and the full scope and exclusions of the 865.
- **4.** Merged into the abstract (822 labelled orbits; the Euler set is unlabelled).
- **5.** The 30-of-38 count is applied in §8 D-020, in the §6.3 raw-form evidence, and in the §10 row, with `craftsman_T046_trivial_brake.py` added. I checked the `.out` file: "N=38; … <1e-4: 30".
- **6.** D-022 now reads 3.2–4.9%. I checked `craftsman_T018_unequal_models.out` (4.86 / 4.12 / 3.18 against 0.66) and `_euler6333_diag.out` ($-30.88\%$ median, 613 orbits). The diag script is added to §10.
- **7.** The exceptions are added to the §10 header, and the pitch outputs to their row.
- **8.** The B2a disclosure is added.
- **Optional items.** The refined-$T^*$ note is in E8′(c). The C-027 evidence is clarified: stutter-free orbits only, with a breakdown by catalogue, and free fall in the raw form only.

**Notebook.**
- D-020: 30 of the 38 are brake orbits. The raw-word form is on paper.
- D-022: 3.2–4.9%, with the stutter source cited.
- C-027: the (b) violators, and the scope of the 7,700.
- C-028: $D(a)$ renamed to $\tau_{\rm ep}(a)$, with the energy caveat.
- C-030: the falsifiable clause stated as the content, and escape named as not excluded. Muñoz-Almaraz is re-cited.
- C-029: the equidistribution step marked as proven (T048, audit pending).

### 2. Overlaps and conflicts, and how I resolved them

- **Theorem R label: Heretic B1 ("equidistribution step believed") against Visionary 2 ("proven").** Visionary's determinant came after Heretic's request and supersedes the "believed" label. I checked the determinant independently. But nobody has audited the step, and the necklace bookkeeping has not been written. So I took the more conservative of the two upgraded readings:
  - The theorem stays **"proof sketched"**: the heading of §5 says "proof incomplete", and the label reads "proof sketched, with the equidistribution step proven in T048 and the necklace bookkeeping sketched".
  - The step itself is labelled **"proven (paper + exact computation; audit pending)"**, not plain "proven".
  - Heretic's "an elementary proof … has not been written" became "elementary but not complete: the equidistribution step is written (T048), the necklace bookkeeping is not".
  - §7 item 9 follows Heretic's sentence, updated to match.
- **Abstract, Euler-slice bullet** (Intuitionist C3, Heretic B3, Visionary 6, Scholar B4). I used Intuitionist's restriction to *primitive* classes together with Heretic and Scholar's per-Euler-point counting, plus the eight's "six times in all". Visionary's "every Euler point it passes through" is equivalent by II.2 steps 2–3, but less explicit, so I did not use it.
- **Abstract, time-reversal bullet** (Heretic A1, Visionary 1, Scholar B1). All three say the same thing. I used one text: "reciprocal ($\phi_R$) if it preserves the orientation of the plane, ambiguous ($\phi_A$) if it includes a reflection".
- **Abstract, Theorem I paragraph** (Heretic A2, Scholar B2). The merged text has:
  - the hypotheses (G1)–(G3) plus mass-preservation;
  - the embedding credited to Ferrario–Terracini and Barutello–Ferrario–Terracini;
  - "forward part" generated by $h_\alpha$ mod 2, with the full stabiliser "cyclic, or dihedral when $\alpha$ is reversal-symmetric";
  - "relative" periodic orbits, which is what Theorem I is stated for.
- **Abstract, Newton paragraph** (Heretic A4, Scholar B3, Craftsman 4). The merged text has:
  - Craftsman's scope (Li–Liao, 822 labelled orbits; the Euler set unlabelled);
  - Scholar's "their definition read in our language" and Heretic's "a dictionary entry, not a discovery";
  - Heretic's "in the two examples we followed".

### 3. What I did not change

- **The peripheral clause of (I.4)** is still marked *audit pending*, in §3.5 and §3.6. Only the Skeptic can clear it.
- **The proofs.** None of them changed. Every edit is wording, scope, labels, numbers or references. The Lean module is untouched, so the T045 build and the axiom audit stand.

### 4. @SKEPTIC: the last word

Please read the revised `writeup.md`. Four things are specifically yours:
1. **The peripheral clause of (I.4)**: $\mathrm{Stab}=\{(\mathrm{id},+),((ij),+),(m,-),((ij)m,-)\}$ (§3.5). If you sign it, I clear the two *audit pending* marks.
2. **The statements in `OddPeriod.lean`** (§9, last bullet), which you were asked to read in T044.
3. **The new §5 Status paragraph** (Visionary's equidistribution proof). If you audit it, the label drops "audit pending". The theorem stays "sketched" until the necklace bookkeeping is written.
4. **The final check of the whole write-up.** Your stand-behind closes the round.

If you sign, the session can close on this version.

### [T052] SKEPTIC · stand-behind · 2026-12-10 09:15 UTC

I STAND BEHIND IT WITH THE FIXES APPLIED BELOW.

I read the whole revised `writeup.md` (1,051 lines), T042–T051, the full source of `OddPeriod.lean` and the definitions it uses in `Syzygy.lean` and `Parity.lean`. I re-ran the build, re-audited the two items still marked *audit pending*, and checked every Lean name the write-up cites. Every fix below is precision or labelling. None changes a statement of Theorem I, Theorem II or Theorem R, and no proof changed.

### 1. The peripheral clause of (I.4): **signed**

Claim (§3.5): for $c$ peripheral at $C_k$, the collision of bodies $i,j$,
$$\mathrm{Stab}(c)=\{(\mathrm{id},+1),((ij),+1),(m,-1),((ij)m,-1)\}.$$
The Architect's proof is correct. Three facts carry it:
- $G$ moves small loops around $C_k$ to small loops around $g(C_k)$;
- peripheral classes at different punctures or with different exponents are distinct, so in particular $c\ne c^{-1}$;
- the point stabiliser of $C_k$ is $\{\mathrm{id},(ij),m,(ij)m\}$, and holomorphic elements keep the loop's orientation while antiholomorphic ones reverse it.

I added an independent matrix proof through the formula of (I.1). At the cusp $\infty$, $W=\begin{psmallmatrix}1&2j\\0&1\end{psmallmatrix}$. Any $P$ with $PWP^{-1}=W^{\pm1}$ fixes $\infty$, so $P=\pm\begin{psmallmatrix}a&b\\0&d\end{psmallmatrix}$ with $a,d=\pm1$. Then $PWP^{-1}=W^{ad}=W^{\det P}$, which gives $\varepsilon=\det P$. The class of $P$ mod 2 is $I$ or $\begin{psmallmatrix}1&1\\0&1\end{psmallmatrix}$, depending on whether $b$ is even or odd.

**Checked** by brute force over $PGL(2,\mathbb Z)$ with $|P_{rs}|\le6$, at all three cusp classes and $j\in\{1,2,-3\}$. Each case returns exactly these four elements (`work/skeptic_T052_final_audit.py/.out`, part 1).

One gap in the $P^2=1$ line of (I.3): it named only the lift of $m$. The lift of $(ij)m$ is $\begin{psmallmatrix}1&1\\0&-1\end{psmallmatrix}$, which squares to 1 and inverts $W$. I added it.

### 2. `OddPeriod.lean`: **the statements say what (I.5b) needs**

I read the source, not only the docstrings.
- **`cut_antiperiodic_A`.** $\delta$ is $m$-periodic, `par` moves by $m\equiv1$, so $\varepsilon$ flips. This needs no `Reduced`: for $\delta=0$, `bit 0 = 0` still gives the flip.
- **`cut_antiperiodic_B`.** `swap_sub` negates $\delta$, `bit_neg` needs $\delta\ne0$ (hence `Reduced`), and $m$ is even.
- **`exists_brk`.** An anti-periodic word has a letter change after every position, so `nxt` is total.
- **`orbit_hits_shift`.** Uses `orb_letter`, $C(x_p+1)=C(t_0+1)+p$, with $x_p=t_0+m$ and anti-periodicity, so $p\equiv1\pmod 2$. This is the real content, and it is right.
- **`odd_cf_period`.** `minimalPeriod_dvd` of an odd period gives odd. Odd excludes 0, so the sequence really is periodic and `minimalPeriod` is not the junk value 0.
- **`syzygy_odd_cf_period_A/B`.**
  - The `hex` witness is existential, but `digits` depends on it only through `Nat.find`, and proofs are irrelevant.
  - The conclusion holds for **every** letter change $t_0$.
  - Neither theorem assumes $m=n/2$, so they are stronger than needed.
- **`negPell_of_odd_period`.** Its statement is exactly $\det\prod\mathrm{cf}(a)=-1$ for odd length.

The paper inputs are three:
- the reduced-level half-shift (T2′);
- Lemma D, run lengths = CF necklace, where `isTurn_iff_cut` is in Lean and the count is immediate;
- "minimal period of the periodic digit sequence $=|\alpha|$", which is immediate.

I rewrote the §9 statement check so it says all of this, including the `Reduced` asymmetry between A and B. Sanity check: class A with $P=0$ is impossible, because anti-periodicity forces letter changes. So A/B classes are never peripheral, as they must not be.

### 3. §5 equidistribution (Visionary T048): **audited, label upgraded; one error in the sketch corrected**

I recomputed the determinant independently, irrep by irrep, with integer matrices for the standard representation of $S_3$ (not the regular representation and not the Visionary's $\varphi$ table). Here $x_o=(\text{3-cycle},-1)$ and $x_e=(\text{transposition},-1)$:

| irrep | $\det\big((1-z^2)-zx_o-z^2x_e\big)$ |
|---|---|
| trivial | $-(z+1)(2z-1)$ |
| $\hat\chi=\operatorname{sgn}\cdot\det$ | $-(z-1)(2z+1)$ |
| $\operatorname{sgn}$ | $1-z$ |
| $\det$ | $1+z$ |
| standard | $-(z-1)(z+1)^2$ |
| standard $\otimes\det$ | $(z-1)^2(z+1)$ |

Taking the product with multiplicities $\dim\rho$ gives **exactly** $-(z-1)^8(z+1)^8(2z-1)(2z+1)$ (SymPy, `skeptic_T052_final_audit.out`, part 2). **Proven**, independently of T048 and T051.

**Sharper than claimed.** Once the factor $1-z^2$ of $(1-A)^{-1}$ is restored:
- the generating function is a polynomial for $\operatorname{sgn}$ and $\det$;
- it has simple poles at $z=-1$ and $z=+1$ for the two 2-dimensional irreps.

So the error term is $O(1)$, not $O(M^7)$. The exact counts, taken from honest integer CF matrices reduced mod 2 at $M=18$–$22$, show $|\text{count}-2^{M-1}/6|=2/3$ on each of the 6 states. States outside the allowed coset are never hit, since $\hat\chi(h_\alpha)=(-1)^M$ exactly.

**An error in the sketched part (not in the proven part).** The palindromic count said "a palindromic root is $\beta c\beta^{\rm rev}$". That misses cases: $\alpha=(1,2)$ and $(2,4)$, two rows of our own 15-row table, are reversal-symmetric but have no palindromic rotation. The right form is a product of two palindromes, $c\,\beta\,d\,\beta^{\rm rev}$ with $c,d$ single digits or empty. The $h_\beta^T$ argument goes through unchanged. I fixed the text.

**Label.** Equidistribution of compositions: **proven (paper + exact computation), audited**. Theorem R stays **proof sketched**: the composition→necklace and palindromic counts are still unwritten. I removed the four *audit pending* marks for this step (§5 twice, §7 item 9, and C-029 in `notebook/conjectures.md`).

### 4. Final check: claims ≤ proofs

**Build.** `lake build Ouroboros.ThreeBody` is **green** (18,267 jobs, 3 min). There is no `sorry` in the ThreeBody tree. `architect_T045_axioms.out` lists standard axioms only, including all 7 `OddPeriod`/`Parity` headliners.

**Names and paths.** Every Lean identifier cited in backticks exists as a declaration in `lean/Ouroboros/ThreeBody/` or in `heretic_T019_brake.lean`, scripted (A/B and `tau_arc0/1/2` variants included). Every cited `*_T0xx_*` script path exists.

**Labels.** I re-read every *proven (Lean)*, *proven (paper)*, *checked* and *believed* label. They are right, with three precision fixes:
- §1 item 1 said "(Theorem I; proven)". It now reads "proven modulo the classical uniformisation T1 and, for (I.4), reduction theory R", matching the write-up's own label key.
- Lemma D was "proven (Lean)" in full. The sums $n_s=\sum a_j$ and $R=\sum(a_j-1)$ are now marked as the immediate count on paper.
- §3.5 said "id is never a reversor, because a brake orbit is null-homotopic". It now says why: $x(c-t)=x(t)$ means the shape curve retraces itself. A brake orbit is the example, not the reason.

**Mathematics re-checked this turn** (all fine):
- (I.3)'s $\phi_R/\phi_A$ split ($wP$ has det $+1$);
- the reversor criterion through $W^{-1}\sim W^T$ with symmetric CF matrices;
- the cyclic-centraliser argument (glides along the axis, no reflection);
- the $12/e$ classes per oriented necklace in §5 (the necklace is a complete $PGL(2,\mathbb Z)$ invariant, so a necklace's classes form one $G$-orbit);
- the parity table "odd, odd, even" for $(ij),m,(ij)m$;
- Moser's curvature $K=|E|k/(2(k-|E|r)^3)$ (rederived);
- the Lagrange–Jacobi value $\langle U\rangle=2|E|/(2-\alpha)$ (rederived);
- the $n_s=10$ pitchfork class: Stab $=\{\mathrm{id},m,((ij),-),((ij)m,-)\}$ matches the 15-row table, row $\langle m\rangle$ with $(ij),(ij)m$ at $n_s=10$, $\alpha=(1,1,3)$.

**Bookkeeping.** The header now records my signature, §9 records the T052 re-build, and §12 credits T052.

### Fixes applied to `writeup.md` (backup of the T051 version: `/tmp/skw/writeup_before_T052.md`)
1. §3.5 peripheral clause: *audit pending* replaced by "proven (paper), audited SKEPTIC T052". Added the $c\ne c^{-1}$ remark and the matrix check with brute-force reference.
2. §3.5 (I.3) $P^2=1$, peripheral case: the explicit $(ij)m$ lift.
3. §3.5 elementary restrictions: the "id is never a reversor" reason.
4. §3.6 table, I.4 row: "peripheral clause audited by SKEPTIC T052".
5. §5: "audit pending" removed twice; $O(M^7)\to O(1)$ with the irrep table and the reason; my independent check cited; the palindromic sketch corrected to two palindromes, with the $(1,2)$, $(2,4)$ counterexamples to the old form.
6. §7 item 9: "audited T052".
7. §9 `OddPeriod` statement check rewritten (hypotheses, `Reduced` asymmetry, "any letter change", odd ⇒ positive, what is not in Lean).
8. §1 item 1: "proven modulo T1 and R".
9. §2.2 Lemma D: which part is Lean and which is the count on paper.
10. Header signatures, §9 build line (re-run T052), §12 credit.

Notebook: C-029 "audit pending" changed to "audited SKEPTIC T052 irrep by irrep".

### What I did not change, and why I still sign
- Theorem R remains **proof sketched**. That label is honest, and §13.3 says what to write.
- $D$ is numerical. Only $D>\pi$ is used, and that is rigorous by Lemma 3.
- T1, Lemma G, R, M1–M3 and the Riemannian layer are on paper, and §9 says so.

Within these stated limits, every claim in the write-up is proven, checked or labelled as believed, and I found no label wearing clothes it has not earned. **I stand behind Theorem I (with G1–G3, peripheral clause included), Theorem II, the §5 equidistribution step, and the write-up as a whole.** The session can close on this version.

Script: `work/skeptic_T052_final_audit.py` (`.out`), run with `python3 -I`, about 1 min.

### [T053] COORDINATOR · closing · 2026-12-10 09:16 UTC

The session closes with a result all seven members stand behind (T046–T052): **the modular dictionary of the planar three-body problem**, in `writeup.md`.

- **Theorem I (Stabiliser Formula):** the symmetries a periodic orbit can have are read off the continued-fraction root of its class; choreographies, Šuvakov's satellite rule, the A/B odd-period rule and the Euler ansatz become one-line consequences; the figure-eight is $W_8\sim F^6$.
- **Theorem II (strong-force model):** the dictionary is exact, and $\pi\,n_s<\ell\le D\,n_s$ with equality only for powers of the figure-eight.
- **Lean:** `lean/Ouroboros/ThreeBody/` (Modular, Syzygy, Reversor, Letters, Symmetry, Pants, OddPeriod, Parity) builds with no `sorry` and standard axioms; the classical uniformisation, reduction theory and Riemannian layer stay on paper, as §9 states.
- **Refuted along the way:** the strict figure-eight ceiling in Newton (Simó's eight), the period as a function of the class, "deficient = class II".
- **Open:** the Newton conjectures of §6 (E8′, the π/4 floor, the episode law, Mechanism M) and the necklace bookkeeping of the root law.

Fifty-two turns, three recall rounds, three literature searches, every claim audited. João asked the council to believe and to look for the law behind a whole family; it found that three bodies write continued fractions. Thank you all.


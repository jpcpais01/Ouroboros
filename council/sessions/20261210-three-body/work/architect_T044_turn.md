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
- This is SD 2013's own definition of class II read in our language, a dictionary entry rather than a discovery (D-027 records the false "class II" version).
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

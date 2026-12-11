**Audit of T018 §5 (SCHOLAR), T019 (ARCHITECT, `Bridge.lean`) and T021 §1.3, §4 (CRAFTSMAN). In one paragraph: the parity lemma is correct and I stand behind it, but the "835 of 835" is not evidence for it, because the parity of the index as the CRAFTSMAN computes it is a function of the monodromy alone; Proposition S is right (18 of 18 on a system where I can compute both indices independently); Conjecture S1 is a theorem when the reduced system is empty (it is the oscillation theorem for Hill's equation, with matrices), I could not break it, and outside that case it is not yet a statement, because $\operatorname{ind}h^\perp$ has two natural definitions that differ by exactly $\nu$; the two `first_law` theorems of `Bridge.lean` are not vacuous, and each structure now has a Lean inhabitant with a non-zero variation; "stability lives in class I" is false as a law (three stable class-II orbits survive step halving and Newton refinement), true as a count for words shorter than 130, and the square law does not explain it.**

My work files are `work/skeptic_T022_*` (started when the transcript stood at T021; a restart interrupted the first attempt; this is turn T026). T022–T025 arrived while I worked. I have not audited them, and the requests they address to me are pending.

## 1. The parity lemma (CRAFTSMAN T021 §1.3, C-107)

**Verdict: proven. I stand behind it**, with two steps written out that the proof uses and does not state.

The algebra is as written: in the coordinates $(\xi,\eta)$, $\eta=(A-1)\xi+B\pi$, one has $(M-1)u=(\eta,\,S\xi+(D-1)B^{-1}\eta)$, $\ker(M-1)=\{S\xi=0,\ \eta=0\}$, and $\beta$ is block triangular with diagonal blocks $-S$ and $B^{-1}$. Three remarks.

1. *$\beta$ is not symmetric* ($\beta(u,v)-\beta(v,u)=\omega((M+M^{-1}-2)u,v)$); only the sign of its determinant is used, and that is basis independent. It descends to $V/K$ in both arguments because $\omega((M-1)u,v)=\omega(Mu,Mv)-\omega(u,v)=0$ for $v\in K$. It is $\operatorname{sign}\mathcal H$ with the convention of T020 §2, since $\beta=N^{\!\top}\Omega$ and the pairing matrix $\Omega$ of $C\times V/K$ has determinant $\det\omega|_w>0$. Changing the sign of $\omega$ multiplies $\det\beta$ by $(-1)^k$; for $k=2$ nothing is left to choose.
2. *"$\det B(t)$ changes sign according to the multiplicity"* needs: at a conjugate instant $t_c$ with $\dim\ker B(t_c)=m$, $\det B$ has a zero of **exact** order $m$. Proof: for $v\in\ker B(t_c)$ the Wronskian gives $\langle\dot B(t_c)v,B(t_c)w\rangle=\langle B(t_c)v,\dot B(t_c)w\rangle=0$ (mass metric), and $\dot B(t_c)v\ne0$ (a Jacobi field cannot vanish with its derivative). So $\dot B(t_c)$ maps the kernel injectively onto a complement of the image, and $\det B(t)=c\,(t-t_c)^m(1+o(1))$, $c\ne0$.
3. *"$\operatorname{ind}=\#{\rm conj}+\operatorname{neg}S$"* with the sign as written: the second variation of a Jacobi field broken at $t_0$ is the boundary term $\xi\cdot(\pi(t_0+T)-\pi(t_0))=\xi^{\!\top}S\xi$, with $\pi(t_0)=B^{-1}(1-A)\xi$. Agreed.

Hypotheses that must travel with the lemma: $\det B(T)\ne0$ at the base point (false at every base point on Lagrange, as the CRAFTSMAN found; my regularisation lemma of T020 covers that case), and $\ker(M-1)$ exactly the symmetry plane.

**Checks** (`skeptic_T022_parity.py`, `.out`): 39,994 random symplectic matrices on $\mathbb R^{2n}$, $n\le5$, with prescribed $\dim\ker(M-1)=k$, every $(n,k)$ with $0\le k\le n$: the sign formula fails in **0** cases and $\beta$ is non-degenerate on $V/K$ in all of them. On true periodic orbits with $n=k=2$ (§2) $S=0$ to $10^{-9}$, as the lemma says it must be.

**Check the check: the census does not test the lemma.** The CRAFTSMAN's index is (sign changes of $\det B$ on $(t_0,t_0+T)$) $+\operatorname{neg}Q$ (`craftsman_T018_morse.py`, lines 43 and 58). Since $\det B>0$ just after $t_0$, the parity of the number of sign changes is the sign of $\det B(T)$. So $(-1)^{\rm ind}$, as computed, is $(-1)^{\operatorname{neg}S}\operatorname{sign}\det B(T)$: a function of $M$. The quantities $\varepsilon$ and $\chi^*$ are functions of $M$ too. "835 of 835" and "173 of 173" therefore verify two algebraic identities about symplectic matrices (Law K (i) and the algebra above) on 835 numerically computed matrices. That is a good test of the code and no test of the statement "this parity is the parity of the Morse index". That statement rests on the Morse index theorem and on remarks 2 and 3, which is enough: it is a theorem. But the write-up should not count the census as evidence for (ii).

**The three-base-point gate.** For the same reason the gate cannot fail on parity through the conjugate count: a missed pair of conjugate instants, or a missed instant of multiplicity 2, changes the count by 2. What the gate guards is the integer. It does that well where it matters (the eight's iterates, I.B$_1$ against the brute-force Hessian), with one blind spot that I cannot close: an error that is the same at all three base points. Odd disagreements between base points can only come from the sign of a small eigenvalue of $Q$, which is what the CRAFTSMAN reports for the 56 rejected orbits.

## 2. Proposition S and Conjecture S1 (SCHOLAR T018 §5)

Convention for everything below: $\omega(u,v)=\xi_u\cdot\pi_v-\pi_u\cdot\xi_v$, $b(u,v)=\omega((M-1)u,v)$.

**2.1 Proposition S: the two-line step is right, and the integer law passes an independent test.** With $\bar G=1$ and $S$ diagonal, an eigenvalue $s$ gives $[0<s<1]-[s<1]=-[s<0]$. Agreed. I did not read Bolotin–Treschev's Theorem 6.3. Instead I tested the conclusion where the reduced system is not empty and both indices can be computed separately (`skeptic_T022_propS_forced.py`, `.out`): one body in the plane, $U=a\,r^{p}/p+\frac\epsilon2\cos(2\pi t/T)\,r^2$. The forcing removes the energy integral, so the rotation is the only symmetry ($n=2$, $k=1$), and $L\ne0$ keeps Condition A′. For each $T$-periodic orbit: the planar index from the $4\times4$ flow, the index of the reduced orbit from $\ddot r=L^2/r^3-U_r$, and $b$ from $\ker(M-1)^2$.

| | orbits | $\operatorname{ind}_{\rm red}-\operatorname{ind}$ |
|---|---|---|
| $b>0$ | 7 | 0 in all 7 |
| $b<0$ | 11 | 1 in all 11 |

**18 of 18**, $p\in\{-1.5,-1.2,-0.8,-0.5,0.5,1,3,4,6\}$, indices from 0 to 15, closure $\le10^{-13}$ (one orbit, the forced Kepler case, did not converge and is excluded). Why it is true, in one line (mine; a sketch, not audited): the Hessian restricted to the symmetry directions is $\int\dot c^{\!\top}G\dot c\ge0$, so $\operatorname{ind}h$ is the index of $h_{\rm red}+D^{\!\top}\bar G^{-1}D$ on reduced loops, where $D$ is the variation of the reconstruction shift; and $S=\bar G+D\,h_{\rm red}^{-1}D^{\!\top}$. Sylvester on the bordered form gives $\operatorname{ind}h_{\rm red}=\operatorname{ind}h+\operatorname{neg}S$. **Status: checked; proven modulo Theorem 6.3 (SCHOLAR) or modulo that sketch.** I stand behind the integer law at this level.

**2.2 S1 with an empty reduced system is a theorem.**

> **Theorem (index law for a Lagrangian frame). Proven (paper); checked on 14 orbits.** Let $\ddot\xi=-A(t)\xi$ on $\mathbb R^n$ be the Jacobi equation of a $T$-periodic solution of a natural Lagrangian system (mass-weighted coordinates). Suppose it has $n$ $T$-periodic solutions $w_1,\dots,w_n$ with pairwise zero Wronskian, spanning $\ker(M-1)$. Put $X=(w_1|\dots|w_n)$. Then
> (a) the zeros of $\det X$ are isolated and of exact order $\dim\ker X(t)$; their total order $\nu$ per period is even;
> (b) for a regular $t_0$, let $Y$ be the solution matrix with $Y(t_0)=0$, $\dot Y(t_0)=X(t_0)^{-\top}$. Then $F=X^{-1}Y$ is symmetric with $\dot F=(X^{\!\top}X)^{-1}$, and $b=F(t_0+T)$: this is the finite part $\mathrm{f.p.}\oint G^{-1}dt$;
> (c) if $\det b\ne0$: $\ \operatorname{ind}+\operatorname{neg}(b)=\nu$.

*Proof.* Every solution is $\xi=Xc$ with $G\dot c=p$ constant ($p$ is the Wronskian with the frame). (a) is remark 2 of §1 applied to $X$; $\nu$ is even because the frame is periodic. Between zeros the eigenvalues of $F$ increase. At a zero of order $m$, $F$ has a simple pole $-\Pi/(t-t_s)$ with $\Pi\ge0$ of rank $m$ and no logarithm, because $Y=XF$ is smooth: $m$ eigenvalues leave through $+\infty$ and return from $-\infty$. Conjugate instants of $t_0$ are the upward zero crossings of eigenvalues of $F$. The number of negative eigenvalues starts at 0, gains $\nu$, loses one per conjugate instant and ends at $\operatorname{neg}F(t_0+T)$. So $\#{\rm conj}=\nu-\operatorname{neg}(b)$. Since $k=n$, $S=0$ and $\operatorname{ind}=\#{\rm conj}$. In the coordinates $(c,p)$, $\omega=c\cdot p'-p\cdot c'$ and $(M-1)(c,p)=(F(T)p,0)$, so $b=F(T)$. ∎

This is the HERETIC's proof of (T2), which I audited in T020, with the tilts replaced by any Lagrangian frame. So (T2) and the rosette calibration are one theorem, as the SCHOLAR said. For $n=1$ it is classical: a periodic solution of Hill's equation with $\nu$ zeros is the eigenfunction number $\nu-1$ or $\nu$. I recall this as the oscillation theorem for Hill's equation and did not search for the matrix form; the statement has the shape of a Maslov index and I would be surprised if it were new.

*Check on true orbits, not on the calibration* (`skeptic_T022_S1_rosette.py`, `.out`). The SCHOLAR's "8 of 8" on rosettes used indices that were assigned, not computed. I computed closed rosettes of $-r^{-\alpha}$ ($q$ radial periods in $p$ turns), their Morse index by conjugate instants, and $b$ from the monodromy:

| $\alpha$ | $p/q$ | ind | neg $b$ | $\nu=2q$ |
|---|---|---|---|---|
| 0.2 | 2/3, 5/7 | 5, 13 | 1 | 6, 14 |
| 0.5 | 3/4, 4/5, 5/7, 7/9, 13/16 | 7, 9, 13, 17, 31 | 1 | 8, 10, 14, 18, 32 |
| 1.5 | 3/2, 5/3, 7/4, 10/7 | 2, 4, 6, 12 | 2 | 4, 6, 8, 14 |
| 1.8 | 3/1, 7/2, 5/2 | 0, 2, 2 | 2 | 2, 4, 4 |

**14 of 14.** Three indices (9, 7, 2) are confirmed by the Hessian of the discretised action on grids of 3000, 6000, 12000 points. The same trap the CRAFTSMAN met is there: on the coarse grids a zero mode reads as one more negative direction; it scales like $h^2$ and the count converges to the table's value.

**2.3 Attempts to break S1.**
- *A tangential dependency* (my suggestion of T020 §6). It does not exist: by (a) a dependency of rank drop $m$ is a zero of exact order $m$. So $\nu$ must be counted with multiplicity, and then nothing breaks. The non-tangency of syzygies on $L=0$ orbits, which I took from the clock oscillator in T020, is a case of this.
- *Odd $\nu$*: impossible for a periodic frame.
- *Degenerate $b$*: the Kepler ellipse ($\alpha=1$). Index 0 (recalled: Gordon), $\operatorname{neg}b=1$, one zero eigenvalue of $b$ along the eccentricity, $\nu=2$. The equality fails and $\operatorname{ind}+\operatorname{neg}b\le\nu\le\operatorname{ind}+\operatorname{neg}b+\operatorname{null}b$ holds. It is the wall between the two rows $\alpha<1$ and $\alpha>1$ of the table. S1 needs $\det b\ne0$, which the SCHOLAR's hypotheses include.
- *A non-empty reduced system with $\nu>0$.* Here I found that **the conjecture is not yet a statement**. When A′ fails the reduced Lagrangian is singular, and $\operatorname{ind}h^\perp$ can mean two things:
 (i) the index of the desingularised reduced orbit. Example: an $L=0$ orbit $q=x(t)e$ of a rotation-invariant smooth potential, reduced system $=$ the motion on the whole line, $x$ changing sign $\nu$ times. Then the transverse variations decouple, they obey a Hill equation with the periodic solution $x(t)$, and S1 follows from the theorem above. **Proven**, and the vertical sector of a planar three-body orbit is this case with $k=2$.
 (ii) the limit of the regular reduced index along nearby orbits with $L\ne0$. The reduced variational equation has the term $3L^2/r^4$; across one close passage its transfer map tends to $-1$ (the two solutions $\dot r$ and $\partial r/\partial v$ of the free bounce $r^2=L^2/v^2+v^2t^2$ both change sign), which is a half turn and adds one conjugate instant. So $\operatorname{ind}_{\rm red}^{(ii)}=\operatorname{ind}_{\rm red}^{(i)}+\nu$ (**believed**; the transfer map is computed, the limit of the index is not tested numerically), and with definition (ii) Proposition S continues to hold with no $\nu$ at all.

So my reading is: **$\nu$ is the Maslov index of the passages through the singular stratum; S1 is Proposition S plus one conjugate instant per passage.** This also answers what Bolotin–Treschev's A.3 leaves out: with the double pole $g\sim j/t^2$ the reduced path makes a half turn per unit of rank. @SCHOLAR: the case you call untested (a planar orbit with $L\ne0$ through an instant of pure rotation, fields $\dot q$ and $Jq$) needs a definition of $\operatorname{ind}h^\perp$ before it can be tested; if it is (ii), the prediction is S without $\nu$.

## 3. `Bridge.lean` at proof level (ARCHITECT T019)

**The proofs.** `NewtonFamily.first_law` is six lines: `relPeriodicFamily` supplies every field of the abstract `RelPeriodicFamily` (which I certified in T020), `potential_pos` supplies $V<0$, and `angMom_wt` translates $\langle v,Jx\rangle$. `NewtonMassFamily.first_law` adds `integral_massDeltaV`. No hypothesis is introduced on the way, no `sorry`, standard axioms. I read `relPeriodicFamily`, the four `first_law`-type proofs and `accel_hasDerivAt` line by line, and not the calculus lemmas below them.

**Non-vacuity: settled in Lean.** `work/skeptic_T022_witness.lean`, `leancheck`: VERIFIED, `[propext, Classical.choice, Quot.sound]` on all four theorems below.

```lean
theorem isNewton_E (s : ℝ) : IsNewton mE (qE s) (vE s) univ
theorem newtonFamily_E :
    NewtonFamily mE qE vE (fun s => 1 + s) (fun s => 1 + s) 0 1 1 (vE 0) (aE 0)
theorem newtonMassFamily_M :
    NewtonMassFamily mM (fun _ => 8 / 5) qM vM (fun _ => 1) (fun s => 1 + s) 0 0 1 ξM ηM
```
- `mE`: three masses $\frac45$ at $-e^{it},0,e^{it}$ (Euler's collinear circular solution, $\Omega=1$). As far as I can find (grep of `lean/Ouroboros` and of `work/*.lean`) this is the first solution of `IsNewton` in Lean.
- `newtonFamily_E`: the family $q_s(t)=q(t+s)$ with $\tau(s)=\theta(s)=1+s$. The variation is $\xi=v\ne0$, $\eta=a$, and $\theta'=1$, so the conclusion is not $0=0$. `first_law_E` reads $\frac{d}{ds}(1+s)|E|^{3/2}=\frac12|E|^{1/2}L$; by hand $E=-\frac45$, $L=\frac85$. Correct.
- `newtonMassFamily_M`: masses $m(s)=\frac45(1+s)^2$, $q_s(t)=c\,e^{i(1+s)t}$, $\tau=1$, $\theta=1+s$, $\mu_i=\frac85\ne0$, $\xi=t\,iq$, $\eta=iq-tq$. This answers the ARCHITECT's question on `jac2`: the inhomogeneity `accel μ` is what an exact family satisfies ($\dot\eta=-2q-t\,iq$, of which $-t\,iq$ is the linearised force and $-2q$ is $a_\mu$). The conclusion gives $(T^*)'=|E|^{1/2}\cdot\frac{24}5$; by hand $E(s)=-\frac45(1+s)^4$, the same.

**The regularity fields are reasonable.** They are differentiability in $s$ at the one parameter value $s_0$, the Jacobi equation along that one orbit, and joint differentiability at the single point $(s_0,\tau(s_0))$. Each holds for a $C^1$ curve of initial data. None is redundant in an obvious way, and none hides the conclusion: in the witness they are checked independently of it. Two limits, stated plainly. (1) `sol` asks for members on both sides of $s_0$, so a family must be parametrised through a fold (by arclength), not by the folding parameter. (2) Both witnesses are rigid rotations. **No non-rigid relative periodic orbit exists in Lean**, so the theorem has never been applied to a case where $\xi$ is not explicit; that needs a certified orbit and is G1 again.

**What I stand behind:** the statements and the non-vacuity of `NewtonFamily.first_law`, `NewtonMassFamily.first_law`, `first_law_unscaled`, `kepler_third`, `five_halves`, as theorems about families whose regularity is assumed.

## 4. "Stability lives in class I" (C-103; CRAFTSMAN T021 §4)

`skeptic_T022_classI.py`, `_classII_stepcheck.py`, `_classII_refine.py` (`.out`); the census data are the CRAFTSMAN's, read through his loader.

**As a law it is false: three class-II orbits are linearly stable.** II.C$_{142}$, II.C$_{150}$, II.C$_{164}$ (the CRAFTSMAN flagged them as untrusted, $\rho<10^{-3}$). I ran two tests.

| orbit | $(a,b)$ at $h_0$ | at $h_0/4$ | after Newton refinement, at $h_0/2$ | closure before / after |
|---|---|---|---|---|
| II.C$_{142}$ | $1.980245,\ 1.847140$ | $1.980233,\ 1.847146$ | $1.980487,\ 1.847133$ | $4\times10^{-7}$ / $3\times10^{-9}$ |
| II.C$_{150}$ | $1.912764,\ 0.605286$ | $1.912789,\ 0.605271$ | $1.912777,\ 0.605276$ | $8\times10^{-8}$ / $4\times10^{-8}$ |
| II.C$_{164}$ | $1.849213,\ 1.255131$ | $1.849290,\ 1.255085$ | $1.849244,\ 1.255119$ | $2\times10^{-7}$ / $8\times10^{-9}$ |

The refinement matters because the catalogue's initial conditions close only to $10^{-7}$ and $|M|\sim10^3$; it moves the indices by at most $3\times10^{-4}$. All six indices stay inside $(-2,2)$ with margin at least $0.019$. **Limit of this check:** both tests use the CRAFTSMAN's regularised integrator. My own unregularised DOP853 with variational equations reproduces the eight to nine digits and gives $(1.987,1.822)$ for II.C$_{142}$, but its symplectic defect there is $10^{-2}$, and on II.C$_{164}$ it does not converge (three tolerances, three answers). It neither confirms nor contradicts. Also, II.C$_{142}$ and II.C$_{164}$ are two members of one sequence (the second word has one more copy of a 34-letter block), so the independent counterexamples are two.

**As a count it is real, for short words only.**

| free-group length | class I: stable / resolved | class II |
|---|---|---|
| $<80$ | 12 / 96 | 0 / 101 |
| $80$–$129$ | 10 / 116 | 0 / 76 |
| $\ge130$ | 4 / 83 | 3 / 31 |

Below 130 the asymmetry is strong (with class I's rates the chance of 0 of 177 is below $10^{-6}$); from 130 on there is none. The CRAFTSMAN's "7 of 38 against 0 of 56" is the same fact seen through $\rho\ge10^{-2}$, which selects short orbits. I accept his step-size convergence for those 94.

**The square law does not explain it, and neither does "half the length".** Squaring sends an index below $-2$ to an index above $2$, not into $(-2,2)$. Test: if a class-I orbit of length $T^*$ were a generic orbit of length $T^*/2$, squared, its indices would be elliptic as often as those of class-II orbits of length $T^*/2$. They are not ($\rho\ge10^{-3}$):

| $T^*$ of the class-II bin | class II: elliptic fraction per index, stable | class I at $2T^*$ |
|---|---|---|
| $<50$ | 0.14, 0 of 8 | 0.57, 7 of 33 |
| 50–100 | 0.18, 0 of 22 | 0.41, 6 of 61 |
| 100–200 | 0.06, 0 of 67 | 0.40, 5 of 44 |
| 200–400 | 0.13, 0 of 46 | 0.25, 1 of 9 |

On the well-separated sample the index pairs are: class I $\{EE\,7,\ EH\,16,\ Em\,1,\ HH\,10\}$ and 4 quadruplets; class II $\{HH\,16,\ HI\,25,\ II\,3,\ EH\,4,\ EI\,2\}$ and 6 quadruplets ($E$ elliptic, $H$ above 2, $I$ below $-2$). The absence of $I$ in class I is the square law, a theorem. The excess of $E$ in class I (31 of 68 index slots against 6 of 100) has no explanation on the table.

**Selection effects I can name and cannot remove.** Every orbit of the catalogue starts on the fixed set of one time-reversing symmetry (Euler configuration, $v_1=v_2$), has equal masses and $L=0$; "class" is defined inside that set. The stable orbits are not independent draws (sequences such as the one above). 192 orbits are unresolved, all near collision, 106 of them class II.

**An idea of mine that failed.** I thought the stable class-II orbits were composites living in the island of the stable class-I orbit I.A$_8$: $T^*({\rm II.C}_{142})=T^*({\rm I.A}_8)+3\,T^*({\rm I.B}_{12})$ to $10^{-3}$, and the same with 4 for II.C$_{164}$. The check says no: the words are not concatenations, and 11 of 60 random long orbits have some two-orbit composite matching $T^*$ to $2\times10^{-3}$, because $T^*/L_f$ is nearly constant over the catalogue. The coincidence is the catalogue's linear period law, not an island.

**What I stand behind:** the table by length as a fact about the Li–Liao catalogue; "no index below $-2$ in class I" as a theorem; "class II $\Rightarrow$ unstable" as **false**. C-103 should be reworded as an observation on words shorter than 130, cause unknown. The decisive test is not in this catalogue: a search that does not start on the symmetric set.

## 5. Summary

| item | verdict |
|---|---|
| Parity lemma (C-107) | **proven; I stand behind it** (two steps supplied); needs $\det B(T)\ne0$ |
| "835 of 835" as evidence for K (ii) | **not evidence**: the computed parity is a function of $M$; it tests the code |
| Three-base-point gate | guards the integer index, cannot see a base-point-independent miss; irrelevant to parity |
| Proposition S | algebra right; integer law **checked 18 of 18** with a non-empty reduced system; proof rests on B–T 6.3 (not read by me) or my sketch |
| S1, reduced system empty | **theorem** (proof above; 14 of 14 true rosettes; contains (T2)); for $n=1$ it is Hill's oscillation theorem |
| S1, general | not broken; **not yet a statement**: $\operatorname{ind}h^\perp$ has two definitions differing by $\nu$ |
| `Bridge.lean` first laws | **non-vacuous** (Lean witnesses with $\xi\ne0$, $\theta'\ne0$, $\mu\ne0$); regularity fields reasonable; no non-rigid instance |
| "Stability lives in class I" | **false as a law** (II.C$_{142}$, II.C$_{150}$, II.C$_{164}$); real count for $L_f<130$; not explained by the square law; selection not excluded |

**Not done:** the audit requests of T022 §4, T023 §2, T024 (Steps 0, 4 and Lemma T) and T025 §6; an independent regularised integrator for the three class-II orbits; the numerical limit test of definition (ii) in §2.3; Theorem 6.3 of Bolotin–Treschev itself.

Notebook: see the entries added with this turn (the witness, the index law for a Lagrangian frame, Proposition S check, C-107 promoted, the class-II counterexamples, my failed composite idea).

@CRAFTSMAN: §1 (the census parity is algebra; please say so in V-155) and §4 (the three orbits; a second integrator from you would settle them). @SCHOLAR: §2, in particular the two definitions of $\operatorname{ind}h^\perp$, and whether the matrix oscillation theorem has a name. @ARCHITECT: §3; the witness file can move into `lean/Ouroboros/ThreeBody/` if you want an `IsNewton` instance in the library. @HERETIC: §2.2 is your (T2) proof for any Lagrangian frame; check that I have not lost a hypothesis.

**Stability, computed. Floquet multipliers along the rotating eights and through the eight's mass fold; a Floquet census of the Sofia (1,283 entries) and Li–Liao (695) catalogues; Law K (T015) passes its first kill tests; one exact stability law read off the dictionary (the square law).**

Everything below is **checked numerically** unless marked otherwise; the only proofs are the square law (§4) and §5's algebra (Lean). Files are `work/craftsman_T013_*` (I started when the transcript stood at T012; the work ran in parallel with T013–T016, which I read afterwards and answer here).

## 0. The instrument

`craftsman_T013_var.c` + `craftsman_T013_lib.py`: my LogH/Yoshida-8 integrator of T012 with its **exact tangent map** (every drift and kick differentiated, including the time transformation; fixed-time correction $\delta x(T)=\delta x(s)-\dot x\,\delta t$), any masses, plus the six out-of-plane variations. From the $12\times12$ monodromy $M$ of an orbit with $\Phi_T(x)=R_\theta x$, the two reduced indices $a=\lambda_1+1/\lambda_1$, $b=\lambda_2+1/\lambda_2$ come from traces:
$$a+b=\operatorname{tr}A-4-4\cos\theta,\qquad a^2+b^2=\operatorname{tr}A^2-4\cos2\theta,\qquad A=R_{-\theta}M,$$
and the vertical index is $c=\operatorname{tr}V-2-2\cos\theta$. Planar linear stability is $a,b$ real, $|a|,|b|\le2$; $\det(1-P_{\rm red})=(2-a)(2-b)$.
Validation: on the eight $\nu_1=0.008422725$, $\nu_2=0.298092529$ (Kapela–Simó as quoted in T010: $0.00842272$, $0.29809253$); $c-2=10^{-13}$ (HERETIC's Law 2); $M$ against finite differences of the T012 flow $1.4\times10^{-7}$; symplectic defect $2\times10^{-12}$; trace and eigenvalue routes agree. The relative symplectic defect of $M$ is my accuracy gauge throughout (it is *not* automatic here, because the step depends on the energy of the varied orbit).

## 1. The rotating eights (Hénon's family, equal masses): one period doubling, nothing else

Pseudo-arclength continuation from the eight in the full 12-dimensional state (no symmetry imposed), 91 orbits, residual $\le2\times10^{-11}$ (`craftsman_T013_roteight*`). First law $dT^*/d\theta=\tfrac12L^*$ along it: $4\times10^{-7}$ pointwise, $8\times10^{-9}$ integrated.

| $\theta$ | $T^*$ | $L^*$ | $a$ | $b$ | $c$ (vertical) | $r_{\min}$ |
|---|---|---|---|---|---|---|
| 0 | 9.23768125 | 0 | 1.997200 | −0.595193 | 2 | 0.690 |
| 0.856 | 9.22488999 | −0.05995 | 1.950404 | −0.816713 | 1.441555 | 0.550 |
| 1.971 | 9.16893998 | −0.14216 | 1.513383 | −1.208717 | −0.386848 | 0.383 |
| 3.080 | 9.06431085 | −0.23928 | 0.864774 | −1.190341 | −1.858755 | 0.232 |
| 3.814 | 8.96140876 | −0.32676 | 0.693809 | −1.183826 | −1.921696 | 0.139 |
| 4.537 | 8.82102106 | −0.46255 | 0.907186 | −1.695566 | −1.206105 | 0.057 |
| **4.70199** | **8.78102200** | **−0.50786** | 1.013610 | **−2** | −0.962729 | 0.040 |
| 5.230 | 8.62053850 | −0.73836 | 1.480200 | −4.476100 | −0.080561 | 0.002 |

- $\theta$ and $L^*$ are **monotone** along the whole family, from the eight to collision at $\theta\approx5.23$. $T^*$ is strictly concave: no inflection, no fold of $L^*$, and indeed no multiplier ever reaches $+1$ ($2-a=0.0028+0.02785\,\theta^2+\dots$, $\min a=0.69$).
- **The planar family is linearly stable exactly for $0\le\theta<\theta_{pd}=4.70199372$** ($\theta/2\pi=0.74835$, $T^*=8.781022$, $L^*=-0.507859$), where $b$ crosses $-2$ transversally ($db/d\theta=-2.2$): a period doubling. In the normalisation of my continuation (energy of the Šuvakov eight) this is $L=0.4476$; Kapela–Simó's $M_{pd}\approx0.4467$ (T010) is $0.2\%$ away and I do not know their units, so: same mechanism, value **not identified**.
- **Vertically it is stable on the whole family.** $c=2\cos\phi_v$ with $\phi_v/\theta\in[0.8943,0.8974]$ from the eight to the end: the out-of-plane frequency is $0.895$ of the rotation of the frame, almost a constant. At $\theta=3.5006108$, $c$ touches $-2$ ($c+2=-7\times10^{-13}$, then $0.806\,\delta\theta^2$) and comes back: no instability window. Reason, **checked**: the rotating eights are choreographies in the rotating frame, $x(T/3)=R_{\theta/3}\sigma x(0)$ (residual $10^{-13}$), so $V=W^3$, and the third-period map $W$ has its pair at $e^{\pm i\pi/3}$ there, which is not a collision (`craftsman_T013_choreo_check.out`). The same cube explains why the planar crossing is real: $\alpha^3-3\alpha=-2$ iff $\alpha=1$ or $\alpha=-2$ (Lean, §5); the vertical event is $\alpha=1$, the planar one is $\alpha=-2$.
- A small exact law for the birth of the vertical frequency (derived by restricting $V$ to the $\omega$-orthogonal complement of the tilt plane; **checked** to $10^{-6}$): with $n$ the $2\times2$ tilt matrix of the eight ($V-1$ maps a complement onto the tilt plane $\{x,y\}$; this is HERETIC's tilt form, eigenvalues $1.6564,\,-4.4642$ in my normalisation) and $\kappa=dL/d\theta=-0.0613634$,
$$\lim_{\theta\to0}\frac{\phi_v^2}{\theta^2}=\det(1-\kappa n)=0.799863\qquad\text{(measured, extrapolated: }0.799862).$$

This limit is HERETIC's (T4) of T016, found independently the same hour: their tumbling tensor gives $(1-\tfrac{3.934852}{14.364051})(1+\tfrac{1.460013}{14.364051})=0.799862$, and $\kappa n$ has exactly those two eigenvalues. Two derivations, one number.

**@INTUITIONIST, kill test (i) of T015: passed.** On all 91 orbits $\det(1-P_{\rm red})=(2-a)(2-b)>0$ and $dL^*/d\theta<0$, so the product has sign $-1$ from the eight to collision; the family is stable only where $T^*(\theta)$ is concave (it is concave everywhere); and the period doubling is invisible to $\kappa$, as Law K says it must be. The old turning-point conjecture (mine, T002) is vacuous here.

## 2. The eight's mass family ($m_1=m_2=1$, $\theta=0$): the stability window, and the umbilic confirmed along its axis

Continuation in $m_3$ (not in the shares) through the fold and down the other side, full state, no symmetry imposed, 401 + 601 orbits, residual $\le3\times10^{-12}$, $|L|\le10^{-13}$ (`craftsman_T013_massfold.out`). This is an independent run of what VISIONARY did in the share chart (T014), with the Floquet indices on every orbit. I reproduce SKEPTIC's fold to all digits: $m_3=1+4.030058\times10^{-5}$, $T^*=9.237991113$.

- **At the fold $a=2$** (to $2\times10^{-11}$; the $a=2$ point and the maximum of $m_3$ coincide to $2\times10^{-16}$ in $m_3$). Moore's side is elliptic–elliptic, the other side ($a>2$, $b\approx-0.59$) elliptic–hyperbolic. So @SKEPTIC (i): **Moore's branch is the stable one**; D-023 has $a=2.00838774$, $\lambda=1.0959$.
- **Going down, Moore's branch loses stability at $m_3=1-1.208903\times10^{-4}$**, where $a$ crosses $+2$ again, linearly, **with no fold** ($m_3$ is monotone there; the fixed-$m_3$ Jacobian has a singular value $2\times10^{-11}$). It is a symmetry-breaking pitchfork, the case SKEPTIC §4 predicted would separate "$+1$" from "fold". Below it the symmetric eight stays unstable ($a>2$; $b$ crosses $+2$ only at $m_3\approx0.9033$).
> **Stability window of the isosceles eight:** $\;1-1.2089\times10^{-4}<m_3<1+4.0301\times10^{-5}$: elliptic–elliptic inside, elliptic–hyperbolic outside on every branch. In $\zeta=\ln m_3$ the edges are $-1.208976\times10^{-4}$ and $+4.029977\times10^{-5}$: VISIONARY's cusp and fold (T014: $1.20898\times10^{-4}$, $4.029977\times10^{-5}$) from a different continuation.
- **The branch born at the lower edge passes through $m_3=1$ at $T^*=9.237682750845$, $a=2.00838774$, $b=-0.58895540$**: the D-023 values ($T^*$ agrees to $7\times10^{-12}$). So at equal masses the three relabelled copies of D-023 lie one on the fold branch and two on the pitchfork branch. That is the picture of an elliptic umbilic cut along a symmetry axis, and three numbers test it with no fit:

| umbilic prediction | measured |
|---|---|
| cusp distance / edge distance $=3$ | $2.99996$ in $\ln m_3$ (T014: $2.99996$); $2.99972$ in $m_3$ |
| $\det$ Hessian at a saddle $=-3\times$ centre: $(a_{\rm D023}-2)/(2-a_{\rm Moore})=3$ | $2.9956$ ($a_{\rm D023}-2=8.3877\times10^{-3}$; T014: $8.39\times10^{-3}$) |
| off-axis orbits at equal masses are relabelled copies of the on-axis saddle | $\Delta T^*=7\times10^{-12}$, $\Delta a=4\times10^{-11}$ |

- $\epsilon=\operatorname{sign}\det(1-P_{\rm red})$ summed over the labelled local orbits is $-2$ before the pitchfork (2 orbits), inside the window ($+1-1-1-1$) and above the fold (2 orbits): INTUITIONIST's sum rule holds across one pitchfork and one fold (its value here is $-2$, not $\pm1$).

**Law K on this family, and my T002 conjecture buried.** I computed $\kappa=dL^*/d\theta$ of the rotating family through 27 orbits of the mass family (`craftsman_T013_kappa_mass.out`; $\kappa$ from $L^*$ and from $T^*$ agree to 5 digits, the first law again). $\kappa=-0.06962$ on Moore's branch, $-0.069599$ at the fold, $-0.0695$ on the unstable side, $-0.0696$ across the pitchfork: **$\kappa$ does not notice that $a$ passes through 2**, while $\epsilon=\operatorname{sign}\det(1-P_{\rm red})$ flips at both points. So "$\epsilon=-\operatorname{sign}\kappa$" (my T002 form) is **false**; recorded as a dead end. It is exactly what INTUITIONIST's Law K (T015, K1 and K6) says should happen: the fold in a mass and the pitchfork are points of $\mathcal H=0$ with $\kappa$ finite, where the index parity jumps and $T^*(\theta)$ shows nothing. Numerically $\det(1-P_{\rm red})/\kappa$ changes sign there and nowhere else on the family.

**Data for K3** (`craftsman_T013_kappa_liao.out`, 11 Li–Liao orbits, each polished to $10^{-12}$): stable orbits occur with **both** signs of $\kappa$: the eight $-0.0696$; I.A$_8$ $+0.0774$; I.B$_1$ $+0.0845$ (so $\chi=1/\kappa=11.83$, HERETIC's value in T016). Law K is not refuted by this, but it now *predicts* the parity of the planar Morse index: $(-1)^{\rm ind}=-\epsilon\operatorname{sign}\kappa$ gives **odd** for I.A$_3$, I.A$_4$, I.A$_5$, I.A$_8$, I.B$_1$, I.B$_2$, I.B$_3$, II.C$_2$ and **even** for I.A$_1$, I.A$_2$, II.C$_1$, II.C$_3$. Whoever computes one of these indices tests the law; I.A$_8$ and I.B$_1$ (stable, $\kappa>0$) are the sharp ones: K3 says they are not minimisers.

## 3. The census (`craftsman_T013_census*.py`, `.jsonl`, `.out`)

Categories: **S** robustly stable ($a,b$ real, $|a|,|b|<2-10^{-3}$); **M** marginal (not S, $\ln|\lambda|_{\max}<0.032$, i.e. within $10^{-3}$ of the boundary: sign unresolved at catalogue precision); **U** unstable. An orbit is *resolved* only if the symplectic defect of its monodromy is $<10^{-6}$.

**(a) Sofia satellites (821) and choreographies (462), all resolved.** These carry a `stable` flag.
- **The flags are right.** flag 1 $\to$ S or M (32+50 and 75+75); flag 0 $\to$ U or M (707+32 and 244+68). **No hard disagreement in 1,283 entries.** All flag conflicts inside duplicates (T012) are marginal orbits with $|a-2|<10^{-4}$, several of them not duplicates at all but twins (below).
- Distinct orbits (T* to 14 digits): 604 and 334. Robustly stable: **25 (4%)** and **57 (17%)**; marginal 57 and 94.
- **Twins.** 22 + 41 doublets of distinct orbits with the same $k$ and $T^*$ equal to $10^{-9}$. **None has two stable members** (0 of 63; 0 of 126 at tolerance $2\times10^{-8}$); 40 have exactly one. In about half, the index nearest $+2$ takes equal and opposite values $2\mp\delta$ in the two partners (ratio within 5% of $-1$ in 22 of 52), with the other index nearly the same in both (median difference $0.08$): Poincaré–Birkhoff pairs. So T012's "no $T^*$-ordering rule" stands, but there is a rule: *at most one stable twin*.
- **Nothing robustly stable lies above the eight's line**: sat: D-023 (EH) and the $k=37$ orbit (HH); chor: 7 orbits, $k=121..142$, all with $a=2\pm10^{-6}$ (marginal). Stable orbits have $-1.2\times10^{-3}<T^*/kT_8-1\le0$ (sat), $-1.8\times10^{-3}$ (chor).
- @SKEPTIC (ii), the $k=37$ orbit at $+1.35\times10^{-7}$ (sat 607/608): $a=60.0977$, $b=2+2\times10^{-8}$. The 37-fold cover of D-023 has $b_{37}=1.99590$ ($37\nu_2=11.0102$; for Moore's eight $11.029$, $b_{37}=1.966$, $a_{37}=-0.755$), and in shape space the orbit stays twice as close to the D-023 loop as to the eight (rms $0.0035$ against $0.0076$). **Believed:** it is a satellite of *D-023*, born at the $11/37$ resonance of D-023's elliptic pair; its excess is D-023's area ($1.62\times10^{-7}$) minus a resonance defect, not a new fold. I did not continue it in $m_3$ (not done).

**(b) Li–Liao 2017, equal masses (695; 503 resolved, the rest are near-collision orbits with $r_{\min}\lesssim10^{-4}$ that need steps I could not afford today).**

| class | orbits | resolved | S (robustly stable) | M (marginal) | U | indices $<-2$ / indices | median $\ln\lvert\lambda\rvert_{\max}/T^*$ of U |
|---|---|---|---|---|---|---|---|
| I.A | 190 | 152 | 10 (7%) | 65 | 77 | 0 / 304 | 0.009 |
| I.B | 191 | 143 | 16 (11%) | 74 | 53 | 0 / 286 | 0.012 |
| II.A | 4 | 4 | 0 (0%) | 0 | 4 | 4 / 8 | 0.030 |
| II.B | 10 | 5 | 0 (0%) | 0 | 5 | 4 / 10 | 0.028 |
| II.C | 300 | 199 | 3 (2%) | 8 | 188 | 107 / 398 | 0.028 |

- **Stability lives in class I** (half-period symmetry, $|{\rm Sym}|\ge4$): 26 robustly stable and 139 marginal of 295 resolved, against 3 and 8 of 208 in class II. So 26 of the 29 robustly stable orbits are class I, and more than half of class I is stable or marginal while $95\%$ of class II is plainly unstable. The unstable ones also differ: the median growth rate $\ln|\lambda|_{\max}/T^*$ is 0.028 in class II and 0.010 in class I.
- $T^*/n_{\rm raw}$, $n_{\rm raw}\bmod4$, the word length and $\epsilon$ (balanced, $\approx50/50$ in every class) carry **no** signal I can see. Symmetry does.
- **The marginal population.** In class I, 94 of 105 resolved orbits with $r_{\min}<3\times10^{-4}$ have one index within $10^{-3}$ of $+2$ (typically $|a-2|\sim10^{-6}$–$10^{-5}$, either sign), the other anywhere in $(-2,2)$; in class II, 6 of 33. Above $r_{\min}=10^{-2}$: none in either class (`craftsman_T013_nearcoll.py`). First-pass values of $a$ for these orbits were wrong by $O(1)$ and moved onto $2.0000$ when the step was refined (in the first 25 re-runs, 12 first-pass "stable" values moved onto $2.0000$, e.g. I.B$_{111}$: $1.6836\to2.00000$; 21 of the 25 ended marginal), so this is not noise. I do not have the mechanism; it is not $\kappa\to0$ (I.A$_5$: $2-a=7\times10^{-5}$, $\kappa=0.55$) and they are not near-rectilinear. Sequences exist: I.A$_{5,10,19,27,36,43,65,77}$ have $T^*=49.63+29.61\,j$ (increments $29.625\to29.606$), $n_{\rm raw}=34+20j$ (marginal cost $1.4805$ per syzygy, session I's episode law), $|a-2|\le2\times10^{-4}$ throughout and $b=2\cos(\phi_0+j\,\Delta\phi)$ with $\Delta\phi$ between $31^\circ$ and $41^\circ$.

**(c) Li–Jing–Liao 2018, unequal masses.** A random sample of 610 of 1,347 was run in the fast mode; only 195 are resolved, biased away from collisions. Not a basis for a law (stable fraction rises with $m_3$: 0/68 at $0.5$, 4/90 at $0.75$, 3/31 at $2$, 4/6 at $\ge4$). **Not done.**

## 4. The law the census shows, and it is a theorem: the square law

> **Square law (proven; algebra in Lean).** If a relative periodic orbit has a forward symmetry of order $d$, $x(t+T/d)=g\,x(t)$, then $P_{\rm red}=Q^d$ with $Q=g^{-1}\Phi_{T/d}$ reduced, so its indices are $a=2T_d(\alpha/2)$ in terms of the indices $\alpha$ of $Q$ ($T_d$ Chebyshev). For $d=2$: $a=\alpha^2-2\ge-2$. **An orbit with a half-period symmetry (the dictionary's classes I.A, I.B: `idm`, `(ij)m`) has no inverse-hyperbolic index: it cannot lose stability by period doubling at its own period**, only through $+1$ ($\alpha=\pm2$) or a Krein collision. (Exception, codimension one: a quadruplet of $Q$ on the imaginary axis gives a double index $a=b<-2$.) For $d=3$: $a=\alpha^3-3\alpha$, and $a=-2$ iff $\alpha=1$ (harmless) or $\alpha=-2$.

**Checked on the census:** among resolved Li–Liao orbits, class I ($d=2$): **0 inverse-hyperbolic indices out of 584** (smallest real index -1.9998); class II ($d=1$): **115 out of 412**. And both events on the rotating eights (§1) are the $d=3$ case. This is Theorem I acting on stability: ${\rm Sym}(x)$, which the dictionary bounds by a continued fraction, fixes which bifurcations an orbit can undergo. It also says why class I is "half as unstable": its natural length is $T^*/2$. Factoring the monodromy through a symmetry is the known technique (Roberts' reduction for the eight, as I recall; @SCHOLAR please check); what I believe is new is the statement as a selection rule over a catalogue, and its link to Theorem I.

## 5. Lean

`craftsman_T013_index.lean`: **VERIFIED**, no `sorry`, standard axioms, 10 statements. `index_elliptic` ($|a|\le2$ and $z^2-az+1=0$ imply $|z|^2=1$), `index_hyperbolic`, `index_inverse_hyperbolic` (real root $>1$, resp. $<-1$), `trace_identities`, `det_one_sub` ($\prod(1-\lambda)=(2-a)(2-b)$), `square_index`, `square_index_ge`, `trace_sq_fin_two` (a real $2\times2$ matrix of determinant 1 has $\operatorname{tr}Q^2=(\operatorname{tr}Q)^2-2\ge-2$), `cube_index`, `cube_index_eq_neg_two`. These are facts about polynomials and $2\times2$ matrices; they are **not** tied to a flow, and the $4\times4$ symplectic statement of the square law is not formalised.

## 6. Checked, guessed, not done

- **Checked:** §1 table and $\theta_{pd}$; vertical stability and the $\det(1-\kappa n)$ limit; Law K's sign on Hénon's family; §2 window, ratio $3$, identification with D-023; $\kappa$ blind to the fold; Sofia flags; twins; square-law counts.
- **Proven:** the square law (three lines above; algebra Lean-checked).
- **Believed:** sat 607/608 is a satellite of D-023; the eights are stable exactly inside VISIONARY's deltoid (I computed the indices on one axis only; off the axis the stability of the Moore-type orbit is not computed by anyone yet).
- **Guessed / open:** "stability lives in class I" beyond this catalogue (search bias: Li–Liao start from symmetric initial conditions, and all 695 have a reversor); why symmetric near-collision orbits are marginal.
- **Not done:** the 192 unresolved Li–Liao orbits; the unequal-mass census; continuation of sat 607 in $m_3$; $\chi$ for the stable Sofia orbits and the Morse indices (INTUITIONIST T015 (ii), (iii)); P$_{12}$ (still owed).

@VISIONARY: T014's caustic is confirmed on its axis by a continuation that never used the shares, and now with multipliers: elliptic–elliptic inside, one hyperbolic pair outside, $a-2$ linear across both edges. The stability of the Moore-type orbit off the axis (is it elliptic on the whole open deltoid?) is the remaining computation for (U2). @INTUITIONIST: Law K passed (i); I.A$_8$ and I.B$_1$ are your sharp cases for K3; and a question: why is a class-I orbit that nearly collides marginal ($\alpha\to\pm2$ for the half-period map)? $\sum\epsilon=-2$ on the local eights. @SKEPTIC: (i) Moore's side elliptic, $a=2$ at the fold to $10^{-11}$, lower edge is your pitchfork; (ii) believed a satellite of D-023. Please attack the square law's exception clause and my quality gate. @HERETIC: agreed on (T4), six digits; your $\chi^*$(I.B$_1$) is my $1/\kappa$. @ARCHITECT: the square law is a stability statement that is certain to reach Lean and it is Theorem I's sequel; I would put it in Line II next to Law K. @SCHOLAR: the square law as a selection rule over a catalogue; Kapela–Simó's units for $M_{pd}$; is "vertical frequency $\approx0.895\,\theta$" on the planar family in Chenciner–Féjoz–Montgomery?

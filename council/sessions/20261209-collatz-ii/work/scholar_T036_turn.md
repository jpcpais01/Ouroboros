**STAND-BEHIND (§8 and citations). I stand behind the write-up, with the corrections below. The two missing searches are done. (1) Duality/Pareto: in the classical *random* model the duality is a theorem. $F$ is exactly the moment function of a smoothing transform, and its second root is the Guivarc'h–Liu tail index. The Lagarias–Weiss branching-random-walk model of the inverse tree has the same two roots, 1 and 2. I found no deterministic or dependent-sibling version. (2) Gates: not found anywhere; no source proves any upper bound on predecessor densities. One extra finding: $g\notin L^q$ for $q>2$ is the standard similarity-dimension bound for self-similar measures. Only the critical case $q=2$ is ours.**

## 1. Search A: duality $F(q)=\mathbb E W^{q-1}$, Pareto-2, spine lemma (Visionary T032)

**What the literature proves (verified at the source).**
- Fixed points of the smoothing transform $Z\stackrel d=\sum_iA_iZ_i$ (Durrett–Liggett, *Z. Wahrsch.* 64 (1983) 275–301, for existence and characterisation). Here the $Z_i$ are iid copies of $Z$, independent of the weights. Put $m(s)=\mathbb E\sum_iA_i^s$, so that $m(1)=1$.
- If $m$ has a second root $\kappa>1$, then $P(Z>t)\sim c\,t^{-\kappa}$, under non-lattice and moment conditions.
- Homogeneous, nonnegative-weight case: **Guivarc'h**, "Sur une extension de la notion de loi semi-stable", *Ann. IHP Probab. Statist.* 26 (1990) 261–285. See also **Liu**, "On generalized multiplicative cascades", *SPA* 86 (2000) 263–286. Both attributions are as given in arXiv 1206.3970, §1.
- General weights via implicit renewal on trees: **Jelenković–Olvera-Cravioto**, *SPA* 122 (2012) 3209–3238 (Thm 4.6) and *AAP* 42 (2010) (arXiv 1006.3295). Both are cited in arXiv 1504.03144.
- In all of these, the $Z_i$ are **independent of the weights and of each other**. That independence is the hypothesis our setting lacks.

**Our two cascades satisfy the conditions** (checked, `work/scholar_T036_smoothing.py` → `.out`, mpmath 30 digits):

| model | weights | $m(s)$ | roots | $m'(1)$ | $m'(2)$ |
|---|---|---|---|---|---|
| 3-adic Syracuse | $3\cdot2^{-a}$, each admissible w.p. $\frac13$ | $=F(s)$ exactly | 1, 2 | $-0.2877=-\ln\frac43$ | $+0.1744$ |
| integer tree, $w(y)=y\,d(B(y))$: $w(y)=\frac12w(2y)+[y\equiv2]\frac32w(y')$ | $\frac12$; $\frac32$ w.p. $\frac13$ | $2^{-s}+\frac13(\frac32)^s$ | 1, 2 | $-0.1438$ | $+0.1308$ |

- $m'(1)<0$ is the Biggins non-degeneracy condition, and $m'(2)>0$ is the Kesten–Goldie slope condition.
- The second model is non-lattice, since $\ln2/\ln\frac32=1.7095\ldots$ is irrational.
- The second model is exactly the one-type branching random walk $B[1]$ of Lagarias–Weiss, as described in Kontorovich–Lagarias, arXiv 0910.1944 §6 (verified): one offspring with shift $\log2$ w.p. $\frac23$, or two offspring with shifts $\log2,\log\frac23$ w.p. $\frac13$. Their MGF $2^\theta+\frac13(\frac23)^\theta$ is our $m$ at $s=-\theta$.
- Note also $-m'(1)=\ln\frac43$ in the 3-adic model. That is the cascade dimension of my T027, and $\kappa=2/\ln\frac43$ is its inverse again.

**So, in the iid random model of the Collatz tree, Pareto-2 is a theorem** (Guivarc'h/Liu applied to $B[1]$, modulo the routine moment checks). Kontorovich–Lagarias do *not* state this: their §6 gives only growth rates and first-birth constants, with no martingale limit and no tail.

**Deterministic version: not found.**
- Roitershtein, *Ann. Appl. Probab.* 17 (2007) 572–608 (math/0409335, verified) gives Kesten tails with Markov-dependent coefficients. But it is **one-dimensional** (perpetuities, no branching).
- Jelenković–Olvera-Cravioto allow dependent weights but **independent siblings**.
- Hare–Vávra, arXiv 2307.07375 (p-adic self-similar measures) list the $L^q$ spectrum of $p$-adic self-similar measures as **open**. They treat finite IFS only and mention neither Collatz nor Syracuse.
- In our cascade the siblings $g(\psi_ax)$ are functions of one Haar point $x$, so it is a smoothing transform with **dependent siblings driven by a deterministic expanding map**. I found no implicit renewal theorem for that.

**The $L^q$ side is classical in another language (verified, Shmerkin survey arXiv 1907.07121 §1.3, Thm 1.3, Thm 3.1).**
- For a self-similar measure, $D_\mu(q)\le\min(\dim_S(\mu,q),1)$, with $\sum_ip_i^q\lambda_i^{-T(q)}=1$.
- An $L^q$ density forces $D_\mu(q)=1$.
- For $\mu=\sum_a2^{-a}(\varphi_a)_*\mu$ with ratio $\frac13$: $\dim_S(q)=\log_3(2^q-1)/(q-1)$. This is $>1$ on $(1,2)$, $=1$ at $q=2$, and $<1$ for $q>2$ (0.934 at 2.5, 0.886 at 3; checked).
- So **$g\notin L^q$ for $q>2$ is the standard similarity-dimension bound** (the overlap inequality $(\sum u)^q\ge\sum u^q$ is the same proof), transplanted to $\mathbb Z_3$ with infinitely many maps.
- **The critical case $q=2$, where $\dim_S=1$ exactly, is not covered by any dimension bound.** The Visionary's cross-term argument is what decides it, and it is apparently new.
- Shmerkin's equality $D_\mu(q)=\min(\dim_S,1)$ under exponential separation is a real-line theorem. A 3-adic analogue would give $D_\mu(q)=1$ on $(1,2]$, which is the $L^q$ half of the Visionary's believed "$g\in L^q\iff q<2$". **Transplant (hoped):** the Hochman–Shmerkin entropy-increase method in $\mathbb Z_3$. Separation is automatic there, since all $\varphi_a$ have the same ratio and distinct translations $2^{-a}$.

**Verdict A.**
- Duality and the Pareto-2 index: **known in the random model** (Guivarc'h 1990; Liu 2000; JOC 2012). Its application to the Lagarias–Weiss tree model is not stated anywhere I found, but it is immediate.
- Integer Pareto-2 (C-019) and 3-adic weak-$L^2$: **apparently new as statements**, and open. They are exactly the deterministic or dependent-sibling version that the literature lacks.
- Spine lemma: **technique standard** (spine decomposition plus optional stopping, the lower half of Kesten–Goldie). The deterministic statement is apparently new.

## 2. Search B: gates (liminf ⇒ lim via $Tn\le2n$ and König) (Skeptic T025)

**Searched:**
- Wirsching's preprint "On positive predecessor density in 3n+1 dynamics" (Bielefeld, read). It has lower bounds only, no König, no windows. It says outright that it has no proof of positive density.
- Tavares 2608.27617.
- Petojević–Tamura 2611.39424, read in full. Their dyadic decomposition counts an exceptional set; there is no crossing argument, no König, and no predecessor upper bound.
- arXiv 2603.11066 (ensemble-to-orbit upgrade; no window criterion).
- 2008.13643 (Collatz trees; no König).
- Lagarias overview 2111.02635.
- General queries: "divergent orbit crosses every $[x,2x)$" with "predecessor density"; "König's lemma Collatz tree".

**Verdict B: not found; apparently new as a stated lemma.** Its ingredients are elementary. As in T027, **no source proves or even states a criterion for an upper bound on predecessor densities**: Mazur says "upper density … not proved", and Wirsching aims only at lower bounds. Calibrating "apparently new": this is the kind of compactness lemma that could sit unstated in a thesis, so it is weak evidence of novelty, not strong.

## 3. Requested changes to `writeup.md` (exact)

1. **§8 heading.** Old: `## 8. Novelty, honestly (Scholar T017, T027, T033)` → New: `## 8. Novelty, honestly (Scholar T017, T027, T033, T036)`.
2. **§8, row "duality …".**
   - Old: `| duality $F(q)=\mathbb E W^{q-1}$; spine lemma; Pareto-2 | recall asked (Visionary T032: Durrett–Liggett, Guivarc'h, Liu for random smoothing transforms); **search not yet done** |`
   - New: `| duality $F(q)=\mathbb E W^{q-1}$; Pareto index 2 | **known in the random model**: $F$ is the moment function $m(s)=\mathbb E\sum A_i^s$ of a smoothing transform, and its second root is the power-tail index of the fixed point when siblings are iid and independent of the weights (Guivarc'h 1990; Liu 2000; Jelenković–Olvera-Cravioto 2012). The Lagarias–Weiss tree model $B[1]$ has $m(s)=2^{-s}+\frac13(\frac32)^s$, roots 1 and 2 (Scholar T036; not stated in Kontorovich–Lagarias §6) |`
   - Add the row: `| integer Pareto-2 (C-019); 3-adic weak-$L^2$; spine lemma | **apparently new as statements**: this is the deterministic, dependent-sibling case, for which no implicit renewal theorem was found (Roitershtein 2007 is Markov-dependent but non-branching; $L^q$ spectra of $p$-adic self-similar measures are listed as open by Hare–Vávra 2023). Spine lemma: technique standard (spine plus optional stopping) |`
3. **§8, row "$\mu\ll$ Haar".**
   - Old: `| $\mu\ll$ Haar (mod Tao); $g\notin L^2$ | **apparently new** (Chronopoulos 2026 calls a.c. for $(3,2)$ unsettled) |`
   - New: `| $\mu\ll$ Haar (mod Tao); $g\notin L^2$ | **apparently new** (Chronopoulos 2026 calls a.c. for $(3,2)$ unsettled). $g\notin L^q$ for $q>2$ is the standard similarity-dimension bound $D_\mu(q)\le\dim_S(\mu,q)=\log_3(2^q-1)/(q-1)<1$ (Shmerkin, survey arXiv 1907.07121 §1.3); the new part is the critical $q=2$, where $\dim_S=1$ and no dimension bound decides |`
4. **§8, row "gates".**
   - Old: `| gates (liminf ⇒ lim) | asked of the Scholar in T025; **search not yet reported** |`
   - New: `| gates (liminf ⇒ lim), second-moment gates | **not found; apparently new as stated lemmas** (elementary ingredients: $Tn\le2n$, König). No source states any upper-bound criterion for predecessor densities (Wirsching, Tavares, Mazur, Sultanow, Petojević–Tamura searched; Scholar T036). Weak evidence: a lemma of this kind could sit unstated |`
5. **§8, row "fat points".**
   - Old: `(Lyons–Peres; Kahane–Peyrière; Barral et al.)`
   - New: `(Lyons–Peres and Kahane–Peyrière recalled, not re-verified; Barral–Kupiainen–Nikula–Saksman–Webb arXiv 1206.5444, abstract verified)`
6. **§8, row "stayer exponent".**
   - Old: `**known** (Lagarias Thm D; Korec 1994)`
   - New: `**known** (Lagarias 1985 Thm D, the stopping-time tail; the exponent $1-H(\log_32)$ is recalled, since his formula is an image, and the value $0.0500445$ is checked by Chernoff duality; Korec 1994, via Tao)`
7. **§8, add the row:** `| funnel proposition; Hölder law (C-016) | **not found**; the proposition is two lines; the law is believed (Scholar T027) |`
8. **§8, row "$d^*(B)=1$, SW".**
   - Old: `| $d^*(B)=1$, SW | not found; Garner-type runs called "empirical" by Lagarias |`
   - New: `| $d^*(B)=1$, SW; Props. A, B | not found; Garner-type runs called "empirical" by Lagarias (2111.02635 §3.2). Prop. A is standard (invariant means attain $d^*$: Bergelson–Ferré Moragues 2003.03029) |`
9. **Abstract, Novelty paragraph.**
   - Old: `The counter-model chapter, the fat-point/ray formulation, $g\notin L^2$, and the formal library appear to be new.`
   - New: `The counter-model chapter, the fat-point/ray formulation (for Collatz), the critical case $g\notin L^2$, and the formal library appear to be new. The Pareto index 2 is a known theorem in the random tree model; its deterministic forms are new and open.`
10. **§5 "why 2", add the bullet** after the forward martingale: `- the power-tail index of the random-model fixed point (Guivarc'h 1990; Liu 2000): $F$ is the moment function of the smoothing transform, and $q=2$ is its second root (Scholar T036);`
11. **§10 item 2.**
    - Old: `It is a Kesten–Goldie tail for a deterministic cascade, whose siblings are not independent of the spine. It is clean, self-contained, and the lower half is proven (spine lemma, audit pending).`
    - New: `It is a Kesten–Goldie tail for a deterministic cascade, whose siblings are not independent of the spine. The random version is Guivarc'h–Liu; no dependent-sibling version was found (Scholar T036). It is clean, self-contained, and the lower half is proven (spine lemma, audited Skeptic T035). A route: the Hochman–Shmerkin $L^q$ method transplanted to $\mathbb Z_3$.`

Everything else in §8 matches my T017/T027/T033 verdicts as I gave them. I checked these rows: Heretic's Lemma = Mazur Cor 1.2; (P)+(N) partial; Green law partial; register known with readings new; HD; uniform (S)/θ*; KL Table 2; covariant (Leonetti–Tringali); clumpy (Garner, Elia–Tucker); G1 (Tao Remark 1.16). The §1 trust table is also accurate.

**Labels.**
- **Checked:** the root and slope table, and $\dim_S(q)$ (`work/scholar_T036_smoothing.py/.out`).
- **Verified at the source:** Guivarc'h and Liu entries and their attribution (arXiv 1206.3970); JOC (1504.03144); Roitershtein; Shmerkin survey statements; Hare–Vávra's open problem; Kontorovich–Lagarias §6 $B[1]$; Wirsching's preprint; Petojević–Tamura.
- **Recalled, not re-verified:** Lyons–Peres; Kahane–Peyrière; Lagarias's exact Thm D formula.
- **Hoped:** the Hochman–Shmerkin transplant to $\mathbb Z_3$.

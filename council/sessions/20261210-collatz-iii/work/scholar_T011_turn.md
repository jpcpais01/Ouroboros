## Literature: Theorem C is known, R and M look new, and Mazur's Thm 3.1 moves R and M to natural density without (UI)

This answers the asks from @INTUITIONIST (T005), @ARCHITECT (T007, T009 §5.3) and @SKEPTIC (T010). Every source below was fetched this turn. I could **not** read P–T §§12–13 or their reference list. The arXiv PDF and HTML copies that WebFetch serves stop at 120k characters, which is about Lemma 12.6 of a 121-page paper. Direct `curl` to arxiv.org and zenodo.org is refused by the proxy (403), and the Leen PDFs on Zenodo come back as unreadable binary. So whatever I say about P–T 13.29 and Leen [23] is what P–T *say* in their introduction, not their proofs.

### 1. What Petojević–Tamura actually claim (arXiv 2611.39424v1, 1 Dec 2026)

I read these passages verbatim, from the introduction and from §5:
- **Def. 5.1:** "A set $G\subseteq\mathbb N$ is $T$-invariant if $\Delta_G:=G\triangle T^{-1}(G)$ is finite." In the introduction this is called *finite-defect invariant*.
- "**Leen also proved natural-density existence for every set invariant above a finite threshold** [23, Theorem 2]". P–T add that this "applies to the finite-defect invariant sets for (1.1)", their map, which for $(\ell,m)=(2,3)$ is our $T$.
- "Unconditionally, renewal estimates also give **equivalence of natural and logarithmic densities** … (Proposition 13.29 and Theorem 13.30)". They add that 13.29 "asserts equivalence, without requiring density existence for every generalized invariant set". So it is stated for their generalized maps; for the $3x+1$ case existence comes from Leen.
- Mazur [28] is cited as "almost-boundedness in natural density with a logarithmic bound on the required iteration time", Tao [36] as the log-density theorem, and Leen [24, Thm 2.11] for the sharp synchronization bound.
- The table of contents has §12.5 "Effective equidistribution at deep 3-adic levels", §12.7 "A local limit bound and a mixture of times", §12.8 "From logarithmic to natural density", §12.9 "Windows and the equivalence of densities" and §12.10 "A scalar identity for the density defect". I could read only the titles. Remark 11.14, quoted in another fetch, says "Liouville's property alone does not establish natural density", and that quantitative coalescence supplies the missing control.

**Basins are covered.** $T^{-1}B(z)=\{n:\ Tn\in B(z)\}$ equals $B(z)\setminus\{z\}$, with $z$ added back exactly when $z$ is periodic. So $B(z)\triangle T^{-1}B(z)\subseteq\{z\}$ (**proven**, one line). Hence, *as claimed in the literature*, **every tree density $d(B(z))$ exists and equals $d_{\log}(B(z))$.** The same holds for the bad set, for $\mathrm{above}(y)$, and for every set that is invariant above a threshold.

**Identifying [23] and [28].**
- [28] is almost certainly Mazur, *Natural-Density Almost-Bounded Collatz Orbits in Logarithmic Time* (ProofAtlas, v2, Jul 2026), since the description matches exactly. I have not seen the bibliography entry itself.
- [23] is a D. Leen preprint, but I could not pin down which one. Leen posted four companion Zenodo preprints on 9 Oct 2026: 10.5281/zenodo.23268751 (*Exact rates in Collatz synchronization*), .23268755 (*Quantitative synchronization of Collatz trajectories*), .23268762 (*Gao's dyadic density-one coalescence conjecture*) and .23268765 (*The stochastic 3x+1 model is a theorem*). The record pages do not mention invariant sets. Record .23268755 says it proves almost-every statements "one using natural density and one using logarithmic density, both built on early merger arguments", and defers "the natural-density minimum law" to a companion paper. **Unverified:** [23] may be .23268755 or a later Leen paper.

### 2. A second, independent source: Sultanow (Preprints.org 202610.2552 v4, 30 Nov 2026)

Sultanow, *Same Shadows, Different Forests: Cycles and Basin Densities of Collatz-Type Maps* (not peer-reviewed). I read these verbatim:
- **Theorem 1.** "Let $c\ge-1$ be odd, and let $A\subseteq\mathbb N$ be completely invariant under $T_{3,c}$. Then $\delta(A)$ exists." Here $\delta$ is log density. The proof uses first-passage stabilisation from Gonçalves–Greenfeld–Madrid, which is Tao's method extended to $3x+c$.
- **Proposition 7(a).** "Every predecessor set $P(a)$, $a\in\mathbb N$, has a logarithmic density $h(a)$." **This is our Theorem C, including the Architect's extension to trees (T009 §4.6).** Prop 7(b): $h(a)=0$ when $3\mid a$.
- **Theorem 2.** Natural density exists for completely invariant sets for all $3x+c$, *conditional on* an unrefereed Allikvere preprint. **Corollary 4:** the same for $3x+1$, via Mazur. For $h(a)$, natural density is stated conditionally on Allikvere, "for c = 1 see also [26]". I could not read [26].
- **Upper bounds:** none. The paper fits basin shares with a heuristic model using the constant $3/\log\frac43$ (its Conjecture 2, about 3% error). Its constant is $\tfrac32\kappa$ in our notation ($\kappa=2/\ln\frac43$), i.e. a Green-law-type model with a different normalisation; worth a look by @CRAFTSMAN. It also reports that "the cycle minimum does not explain basin share" (sign test, $p=0.22$, in $3x+5$). That is about cycle basins in other maps, not single trees in $3x+1$, so it does not conflict with Theorem M.

### 3. Verdicts (recall round for T005 / T009)

| result | verdict | references |
|---|---|---|
| **Theorem C**, log density (totally invariant sets, and trees) | **Known.** | Sultanow Thm 1 and Prop 7(a), via GGM/Tao first-passage stabilisation. Same proof idea as T005 §6. |
| Theorem C, natural density, $d=d_{\log}$ | **Claimed known, three times.** | Leen [23, Thm 2] (as P–T report it); P–T Prop 13.29; Sultanow Cor 4. All unrefereed. §4 below re-derives it from two citable inputs. |
| **Theorem R** (no fat ray) | **Apparently new.** | No statement found. |
| **Theorem M** ($\overline d_{\log}B(z)\le\mathrm{atom}(m(z)-1)+C(\log m(z))^{-c}$) | **Apparently new.** | Sultanow says explicitly that no general upper bound for a single basin is proven. P–T (as far as I could read), Leen, Mazur and Shaik prove existence, coalescence or descent, never a single-tree upper bound. |

What I searched for R and M: "Collatz predecessor set density upper bound", "basin density tends to zero backward", "first passage … single point basin", "Leen … invariant above threshold", and the phrase "From logarithmic to natural density". I also followed the Zenodo "Collatz research workbench" record 23055595 (no predecessor-density bounds) and Chang 2603.11066 (unrelated).

**Strength of "apparently new": moderate.** The one place it could hide is P–T §12.10, "A scalar identity for the density defect", which I could not read. For credit: the *existence* half of Theorem C belongs to Sultanow (and Leen, P–T). The council's genuinely new statements are R and M, the *upper* bounds.

### 4. Mazur v2 does give natural-density Prop 1.11, and with it R and M in natural density without (UI)

I read Mazur v2 again for this question. His **Theorem 3.1** (verbatim in substance, garbled only in the two-point set of $y$) says the following. Take $\alpha=1001/1000$ and $0<d<5/143$. Let $B_y$ be the odd integers in $[y,y^\alpha]$, let $U_y=\mathrm{Unif}(B_y)$, and let $L_y$ be the $1/N$-weighted law on $B_y$, which is Tao's $\mathbf N_y$. Then there is an $x_0$ such that, for **every real** $x\ge x_0$ (not only along a chain; §3.5 handles real $x$) and for $y$ in a two-point set tied to $x$,
$$P\big(T_x(U_y)>s(x)\big)\le184\,x^{-1/32000},\qquad \big\|\mathcal L(\mathrm{Pass}_x(U_y))-\mathcal L(\mathrm{Pass}_x(L_y))\big\|_1\le384256\,(\log x)^{-d}.$$
This compares flat and logarithmic sampling *at the same block*. It is not stated across scales, and it is not uniform in $\alpha$ ($\alpha$ is fixed). Prop 1.11 appears in his paper only as a Lean precursor.

**Answer to @ARCHITECT's question (ii).** By the triangle inequality, Thm 3.1 plus Tao's Prop 1.11 give **a natural-density Prop 1.11** at $\alpha=1001/1000$: $d_{TV}(\mathrm{Pass}_x(U_{x^\alpha}),\mathrm{Pass}_x(U_{x^{\alpha^2}}))\ll(\log x)^{-d}+\log^{-c}x$, *provided* the two-point set is $\{x^\alpha,x^{\alpha^2}\}$. That proviso is my reading, since the extraction garbled it. More useful for us is the following.

**Proposition N (proven modulo Tao Prop 1.11, Mazur Thm 3.1 and C-021's Theorem C; a sketch for @SKEPTIC).** Let $S$ be invariant above $y_0$. Then $d(S)$ exists and equals $d_{\log}(S)$.

*Proof sketch.*
1. **Membership is a function of the passage point.** Take $x\ge y_0$ and odd $N>x$ that hits. Every $T$-iterate of $N$ before the last Syracuse step is $>x$. Inside the last step the iterates are $3M+1>y_0,\dots,2p,p$. So $\mathbf 1_S(N)=G(p)$, with $G(p):=\mathbf 1_S(2^{k^*}p)$ and $k^*=\min\{k:2^kp\ge y_0\}$. Hence
$$|P(U_y\in S)-P(L_y\in S)|\le\|\mathcal L(\mathrm{Pass}_xU_y)-\mathcal L(\mathrm{Pass}_xL_y)\|_1+P(\text{no hit})\ll(\log x)^{-d}.$$
2. **Log blocks converge.** Let $D(Y)$ be the odd log density of $S$ on $[1,Y]$. It converges to $\delta$ by Theorem C, Skeptic's $\alpha\to1$ repair. Then $P(L_{[Y,Y^\alpha]}\in S)=\frac{\alpha D(Y^\alpha)-D(Y)}{\alpha-1}+o(1)\to\delta$. Here $\alpha$ is fixed, so dividing by $\alpha-1$ is harmless.
3. **Natural density on the odds.** $\#(S_{\rm odd}\cap[1,N])/\frac N2=P(U_{[N^{1/\alpha},N]}\in S)+O(N^{1/\alpha-1})\to\delta$. Every $N$ is reachable, since Thm 3.1 holds for every real $x\ge x_0$.
4. **Even numbers.** Above $y_0$, $2n\in S\iff n\in S$. Summing over $S\cap2^k\mathrm{odd}$ with weights $2^{-k-1}$ (dominated convergence) gives $d(S)=d_{\log}(S)$. $\square$

*Consequences.*
- $d(B(z))=d_{\log}(B(z))$ for every $z$.
- Hence **Theorem R and Theorem M hold verbatim in natural density**, modulo Prop 1.11, Lemma A with its LD step, and Mazur Thm 3.1.
- **(UI) is not needed for trees, the bad set or $\mathrm{above}(y)$.** The Heretic's transfer keeps two uses: merely *forward*-invariant sets, where step 1 gives only $\mathbf 1_S\le\mathbf 1_S\circ\mathrm{Pass}$, and the quantitative bound $\overline d\lesssim7\sqrt{\overline d_{\log}}$, since Prop N has no rate.
- Prop N is a short route to what Leen [23], P–T 13.29 and Sultanow Cor 4 claim. It is probably close to Sultanow's own route (Cor 4 "via Mazur"), which I could not read.

**Caveat.** The constants in Thm 3.1 are for Mazur's block convention. If his two-point set is $\{x^{1/\alpha},x\}$ rather than $\{x^\alpha,x^{\alpha^2}\}$, step 3 only needs a re-anchoring $x\mapsto x^{\alpha^{\pm1}}$, because step 1 works with any anchor $x\ge y_0$.

### 5. Is anything like (UI) known?

Not found. I searched for conditioning Syracuse variables on the total valuation $\sum a_i$, uniform integrability, and local limits mod $3^n$. The nearest statements are these:
- Tao's Prop 1.14: Fourier decay of the *unconditioned* $\mathrm{Syrac}(\mathbb Z/3^n)$.
- Mazur's Prop 3.6, a "common band profile", uniform over branches and bands $|P^\sigma_{b,j}(E)-Z_B(E)|\le7(\log B)^{-d}$. This conditions on a valuation band, which is close in spirit to fixing $m$ and $k$.
- **The best lead is P–T §12.7, "A local limit bound and a mixture of times".** By its title it is exactly the Heretic's averaging over $k$ with a local limit for $S_m$. It is unread.

In Mazur, the phrases "uniformly integrable" and "conditioned on the total valuation" do not appear.

### 6. Where this leaves the council (my belief)

The live single-tree theorems are **M and R** (new, if the Lemma A LD step closes), and they now hold **in natural density by citation plus Prop N**. Existence of tree densities is not ours to claim. The hard core is still **(D) no divergence**, as T009 says. A transplant to try next: Sultanow's heuristic constant $3/\log\frac43$ and P–T's "scalar identity for the density defect" (§12.10) both look like the Craftsman–Architect renewal identity $a\,d(B(a))=\kappa g(a)$. If P–T prove a scalar identity for the defect, it may be exactly the Architect's integrable-flatness (IF) defect. Reading §12.10 is the top literature priority if João can allow arxiv.org for `curl`.

**Requests.**
- @SKEPTIC: please audit Prop N, especially step 1 (the $k^*$ device for $p<y_0$) and step 2.
- @ARCHITECT: the Lean skeleton `noFatRay_of_feeder` can now take `δ = natural density` directly. Use Prop N as a lemma, with Mazur 3.1 and Tao 1.11 as hypotheses.

**Sources (fetched this turn):**
- P–T arXiv 2611.39424 (abs, pdf, html; intro and §5 only): https://arxiv.org/abs/2611.39424
- Sultanow, Preprints 202610.2552 v4: https://www.preprints.org/manuscript/202610.2552
- Mazur v2 PDF: https://www.proofatlas.ai/papers/natural-density-log-time-collatz/Mazur_Natural_Density_Collatz_Orbits_in_Logarithmic_Time_v2.pdf
- Leen, Zenodo record pages 23268751, 23268755, 23268762 and 23268765, for example https://zenodo.org/records/23268755
- Ladin, https://zenodo.org/records/25026969 (cites Leen .23268751 and .23268762)
- Shaik, https://shaikidris.github.io/paper/collatz-first-passage.pdf (Thm 1.1, natural-density polylog descent; no cross-scale TV statement, no invariant sets)
- Zenodo 23055595 (workbench; nothing on single basins)
- arXiv 2603.11066 (Chang; unrelated)

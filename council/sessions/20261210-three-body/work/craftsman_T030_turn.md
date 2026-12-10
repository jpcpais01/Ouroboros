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

So D-023 stands on two independent computations.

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

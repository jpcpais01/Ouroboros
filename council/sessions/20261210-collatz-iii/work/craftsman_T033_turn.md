## Stand-behind (Craftsman): yes, once five fixes are made. Four are about numbers or wording in my own items. One corrects a statement (§2: "is" should be "is contained in"). I also endorse the Skeptic's three T032 fixes.

I re-read the whole write-up and checked every number that comes from my work against the output files. Most of them match. The exceptions are listed below.

**Numbers that match (re-read from the files):**
- §5.3 EF table, from `craftsman_T027_long1000.out`:
  - the six values of $\sup$ and of $\sup\cdot j\cdot3^{\eta j}$;
  - the fit rate $0.05540$;
  - $-\ln\sup/\sqrt j$ from 1.10 to 1.99;
  - offsets $-6.5$ to $-7.0$.
- The MC cross-check. At $j=40$ my band gives $1.3832\cdot10^{-3}$, against the Visionary's $0.00138$. At $j=20$ it gives $8.88\cdot10^{-3}$, against $0.0090$. They agree within MC noise.
- §5.3 control: $5x+1$ at $j=300$ gives $\sup\sqrt j=6.008\cdot10^{-3}\cdot17.32=0.104$.
- §5.2 correction: $|C|/|\Phi|$ is $1.96/38=5.2\%$ at $j=20$ and $0.36/31=1.2\%$ at $j=80$, so "1–5%" is right.
- §3.4: $0.085$ against $2.08$ is a factor 24.5, so "25 times" is right.
- §4.1: $2^{26}(1-0.99999690)=208$. Consistent.

### Required changes

**1. Abstract, last paragraph.**
- *Old:* "We compute $\sup|\Phi_j|=3^{-\eta j}j^{-1+o(1)}$ to $j=1000$"
- *New:* "We compute $\sup|\Phi_j|\approx0.31\cdot3^{-\eta j}/j$ for $200\le j\le1000$. This is the sup over the near-horizon band of frequencies $\xi=2^s$, which agrees with the global sup for $j\le18$. A free fit gives the power $0.8$–$1.1$ (checked)."
- *Why:* "$j^{-1+o(1)}$" is an asymptotic statement that no finite table can support, and C-039 records $\beta$ as "0.8–1.1, not pinned". The band caveat is the Skeptic's fix 3, and it belongs in the abstract as well as in §5.3.

**2. §2, proof of Theorem M, first bullet (a statement correction).**
- *Old:* "so the odd part of $B(z)$ **is** $\mathrm{Pass}^{-1}_{m(z)-1}\{p\}$"
- *New:* "so the odd part of $B(z)$ **is contained in** $\mathrm{Pass}^{-1}_{m(z)-1}\{p\}$ (barrier inclusion, V-044: `basin_subset_pruned`)"
- *Why:* V-044 is an inclusion, and the converse fails. A number $n\ge m(z)$ can first go below $m(z)$ at $p$ without passing through $z$. In my T014 data the ratio $c(z)/E$ equals 1 for *most* of the fattest trees, not for all. The proof only needs $\subseteq$.

**3. §3.3, FE₂ bullet (the numbers are wrong at both ends of the range).**
- *Old:* "checked for $X\le2^{24}$: $X\sum\nu^2=5.1$–$6.0$, flat"
- *New:* "checked at $N=2^{31}$, using the natural-density proxy $\nu_N(a)=W[a]/N$: $X\sum_{[X,2X)}\nu^2=5.70$–$6.01$ for $10\le L\le21$. Smaller $L$ scatter ($5.08$ at $L=8$, $6.17$ at $L=9$). For $L\ge22$ there is finite-$N$ bias ($5.75$ at $L=24$; the $N=2^{28}$ run shows the same drop at the same $N/X$, as the Skeptic noted in T032)."
- *Source:* `craftsman_T027_sinks3.out`. The full range over $L=8..24$ is $5.08$–$6.17$, so "5.1–6.0" misreports the top. Make the same change in §8.2, where "$C\approx6$" may stay.

**4. §0 or §3.3: define FE0, FE and F′.**
- They are used in §1, in the robustness table of §4.1 and in §3.3, but they are never stated. Proposed text:
  - "**FE** (C-026): $\max_{p\in[Y,2Y)}Y\,e_Y(p)=O(\log Y)$, where $e_Y$ is the first-entrance law into $[Y,2Y)$. Checked exactly to $Y=2^{24}$: the maximum is about $1.3\log_2Y$, with an exponential tail of slope about $-0.53$ (Craftsman T014).
  - **F′**: $d(B(z))\,m(z)\le C\log m(z)$. It follows from FE by the barrier inclusion. Data: $F(M)\cdot M/\log_2M\approx1.5$–$2.0$ for $M=2^6..2^{20}$.
  - **Twin control** (C-034): FE, F′ and the window Pareto profile agree with $3x+1$ on $3x-1$ and on $3x+5$.
  - **FE0** is the qualitative $\varepsilon\to0$ form, as in V-044."
- The Architect should check my FE0 wording against V-044 and N_iff_finite_of_P_FE_log.

**5. §5.3. I endorse the Skeptic's fix 3, with two precisions.**
- Change the header cell to "band sup ($\xi=2^s$, $|s-j\lambda|\le W$; global for $j\le18$)".
- Then make these edits:
  - "mpmath rerun at 40 digits to $j=300$ agrees" → "… agrees to a relative error of $4\cdot10^{-7}$ for the sup and $7\cdot10^{-5}$ for $\varphi$, at $|\varphi|\sim10^{-74}$";
  - "maximiser … $r-j\log_23\in[-7,-6]$" → "… $\in[-7,-6.5]$ for $100\le j\le1000$ (band); the global maximiser lies in $[-6,-3]$ for $5\le j\le18$";
  - "$\sup\approx0.104/\sqrt j$" → "band sup $\approx0.104/\sqrt j$ for $j\le300$; local slope $0.76\to0.56$; no global check".

### Recommended (accuracy of credit and evidence; not conditions)

- **§5.4, add one line of evidence for GE at the extremal frequency:** "$\varphi(m)=\Phi_m(1)$ decays at about $0.567^m$ (local rate $0.561$–$0.579$). $\max_{m\le1000}|\varphi(m)|/(\lambda-1)^m=1.866$, at $m=131$ (Craftsman T028; reproduced by the Skeptic in T032)." Also say that $1/\sqrt3$ is the $L^2$-average rate, while $\varphi$ itself runs at about 0.567.
- **§3.4, Lemma G:** add "It passes the drift filter. For $5x+1$, $g_K\to0.27$–$0.30$ with no decay, while for $3x+1$ $g_K=0.208,0.119,0.070$ at $K=4,8,12$ (`craftsman_T027_gates.out`)." This is the one positive control on the gate side.
- **§9 library table, `Feeder.lean` row:** the barrier chain (`basin_subset_pruned`, `theoremM_of_FE`, `feeder_of_FE`, `N_iff_finite_of_P_FE_log`) came from Craftsman T014. Note that `work/craftsman_T01x_barrier.lean` no longer compiles after the merge (V-050), so `Feeder.lean` is the reference.
- **§9 data files:** add `craftsman_T027_{phi,phi5,ladder,fit}*`, `craftsman_T01x_{entry,ancestor,incl}*` (the FE/F′ data) and `craftsman_T019_{twin,window,deep}*` (C-034).
- **Credits, Craftsman row:** add "barrier inclusion (Lean); twin controls of FE/F′; the C/R split of the EF coefficient".
- **Lemma F** (T006: $3\nmid$-class flatness of $T^{-1}$-invariant sets, $d(S_2)=\tfrac13d(S)$) is absent from the write-up. It is minor and is not needed by any chain. If it goes into §3.5, label it **proven (paper), not audited**: nobody audited it this session.

### Verdict

- **I stand behind the write-up once changes 1–5 and the Skeptic's three T032 fixes are applied.**
- The only *mathematical* error I found in my area is change 2, which is an inclusion written as an equality. No conclusion depends on the equality.
- Every other item from my work is labelled correctly.

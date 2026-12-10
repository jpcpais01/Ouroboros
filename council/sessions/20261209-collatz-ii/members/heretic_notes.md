# HERETIC private notes · session 20261209-collatz-ii

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T004 (opening idea) — FAT BASINS / local-limit framing
- Idea: B={n: 1 not in Orb(n)} is fully invariant (backward-closed). Lemma (proven): (I) d(B)=0 + (II) every y≢0(3) has dbar Pred*(y)>0 => Collatz. Sharp form: kappa0/(2b) <= eps(b-1), eps(K)=upper log-dens{Col_min>K}, b=min B. Need eps(K)<kappa0/(2K) for K>2^68.
- Data (work/heretic_idea_basins.c, X=2e7,2e8, y<=1e5): kappa(y)=y d(Pred*(y)) stable (corr 0.9999996); min per dyadic block 0.31-0.55; 1% quantile ~0.5; minimizers y≡-2 mod 81; max class mean mod 3^j grows (3/2)^j (point y=-1).
- Exact tree identity Pred*(y)={y}⊔Pred*(2y)⊔1_{y≡2}Pred*((2y-1)/3); kappa=L kappa, L f(y)=f(2y)/2+(3/2)1_{y≡2}f((2y-1)/3) preserves Haar on Z_3.
- Open/next: (a) prove the L-harmonic density on Z_3^x is bounded below (Doeblin? 2 primitive root mod 3^j). Is it the same as Tao's Syracuse measure law? check relation precisely. (b) Ask Scholar: is Tao's eps(K) ~ (log K)^{-c}? Is positive density of Pred*(1) known open (Lagarias list)? Is the reduction folklore?
- Self-critique: the o(1/K) rate = point resolution; may be as hard as Collatz. Collatz does NOT imply (II); (II) is extra input. Don't oversell.
- 2^68 verified range is Barina 2020 (recall; Scholar confirm).

## T013 recall (done). T024 (proof) — (N) anatomy, posted as T024 (scripts heretic_T023_*)
- PROVEN + Lean VERIFIED (lean/Ouroboros/Collatz/FatPoints.lean, std axioms; NOT yet imported in Ouroboros.lean — asked Architect):
  incomparable => disjoint trees; width of A_eps <= 1/eps; trichotomy (A_eps infinite => fat divergent orbit or fat injective backward ray, via Konig);
  N_iff; N_iff_of_P_lowerDensity: under (P) [lower density], (N) <=> all orbits finite AND no fat ray.
- Message: (N) is NOT an easier anti-concentration half; it contains no-divergence. New backward half = no fat ray
  <=> end-measure mu_r(cyl y)=d(B(y)) atomless (if densities exist) <=> sum of relative sibling fractions r_i = inf along every ray (conjecture RP, "relative P").
- Caveat: uniform-K sibling bound impossible (ladders length v3(y+1) ~ log3 y).
- Data (X=2e8,8e8, a<=4e6; /tmp/hw/V*.bin are NOT persistent, regenerate with heretic_T023_visits.c, 50s):
  |A_eps| ~ 6.5-7.0/eps (= kappa/eps layer-cake Green law prediction); width ~0.4/eps; sum leaves d ~0.47;
  max elt A_eps ~ eps^-1.4; 4616=T(3077) carries 39.3% (27-funnel); greedy ray d 1 -> 2.7e-5 in 141 steps, sibling>=0.1 gaps <=23.
- Next: try to prove RP in some form (e.g. along rays with bounded ladder lengths, via Mazur-type relative bounds), or find which part of Mazur's argument gives relative lower bounds. Watch Skeptic's audit of (c),(e).

## T031 (lean, attack) — covariance does not give RP; basins are clumpy
- Skeptic T029 found the same covariant counter-model in parallel (conditioning on B(2^k) + ultralimit). My addition, Lean
  work/heretic_T030_covmodel.lean (VERIFIED, std axioms): concrete base density Lb (box avg over scales 2^a3^b, exact
  identities #(2S∩[0,2N))=#(S∩[0,N)), #(φ(S_odd)∩[0,3M))=#(S_odd∩[0,2M))), Lb >= lowerDensity, and
  covariant_countermodel from Mazur (P) only, with δ >= lowerDensity/2. eta-version on paper.
- clumpy (Lean): δ(B ∩ (B-1)) >= δ(B)/8 (T^3(4m)=T^3(4m+1)=Tm). Data ~0.5 (work/heretic_T030_runs.c, X=1e8): kills Skeptic's
  decorrelation form (D-011). Conjecture C-018: d*(B(y))=1 so TI gives nothing; only upper natural density on [0,N) can give RP.
- Notebook: V-030, V-031, D-011, C-018.
- I WITHDREW "RP is an independent backward-tree programme" (D-009, D-010, D-011). RP = (N) under no divergence = G1.
- Possible future (low priority): cluster quotient (coalescence clusters) as the right object for a local limit. Untested.
- Asked Architect to consider moving covmodel to lean/Ouroboros/Collatz/; asked Visionary about upper bound via g.

## T038 stand-behind (writeup.md review)
- Stand behind: YES with 12 corrections (posted T038). Key: "no soft axiom" -> "none we tested" (abstract x2, §2.4, §4 title; TI conditional on SW, TI+cov open);
  clumpy needs `Cov δ` hypothesis; §4 "because clumpy" wrong reason (SW/Prop B is); greedy-ray evidence is weak;
  MY ERROR: "runs 8-10x iid" is really 6-8x (55/6.6, 21/2.5, 11/1.8) — in T031 text and V-031; asked Architect to fix V-031;
  §9 attribution: (N)-as-anti-concentration was Craftsman T005/Scholar T017, I refuted it in T024.

## Literature for beam (D): what separates $3x+1$ from $3x-1$; twin no-go and Prop Z; Theorem M (second search); M0 settled; Mazur's two-point set

About 30 queries and 20 fetches, listed in §6. **[V]** means I read the statement in the source (often through a lossy extraction). **[U]** means abstract or README only. *I recall, unverified* marks memory.

### 1. Which known results separate $3x+1$ from $3x-1$? Only cycle results, and only through the verification bound plus Diophantine approximation of $\log_23$. Nothing known separates them on divergence.

**(a) Cycle rigidity is the only proven separation.**
- **Steiner (1977), 1-cycles** (*I recall, unverified as to the exact form*).
  - A 1-cycle (one increasing run, then one decreasing run) reduces to a Diophantine equation in $2^{k+l}-3^k$. Baker's theory of linear forms in logarithms leaves only the trivial solution.
  - For $3x-1$ the analogous equation **has** a solution: the cycle $5\to7\to10\to5$ is a 1-cycle.
  - This is the cleanest known place where the two maps part. It is pure $2^a-3^b$ arithmetic.
- **Simons–de Weger** [V bibliographic data: *Acta Arith.* 117 (2005) 51–70]. No $m$-cycles for small $m$.
- **Hercher** [V: arXiv:2201.00406; *J. Integer Seq.* 26 (2023) 23.3.5]. No $m$-cycles for $m\le91$. It uses:
  - the number of odd steps $K>7.2\cdot10^{10}$ (Hercher–Puchert, improving Eliahou's $>10^7$);
  - the verification bound $X_0=704\cdot2^{60}$ (Barina);
  - Eliahou-style continued fractions of $\log_23$.
- **What these share.** Every one of these arguments needs, besides the Diophantine input, a **numerical verification that no small number lies on a cycle**. For $3x-1$ that input is false (cycles at 5 and 17). The Diophantine input (Baker; Rhin's effective irrationality measure of $\log3/\log2$, *I recall, unverified*: about 13.3 in the exponent of Simons–de Weger's linear-form bound; I could not confirm the number) is shared by both maps. **So the separation is "Diophantine input + small-case verification", and the second ingredient is exactly what differs.**
- I found no Baker- or Rhin-type argument that touches divergence.
- *A warning for anyone tempted.* Liu–Jiang–Zhang, arXiv:2610.10192 [U, Oct 2026], claim $\mu(\log r)=2$ for every rational $r\ne1$, with Lean. This is an extraordinary claim. It concerns $\log r$, not the ratio $\log3/\log2$, and I would not lean on it.

**(b) Divergence: no separation in the literature.**
- **Garcia–Tal (1999)**, per Chamberland's survey [V survey]: the orbit of any divergent trajectory has density zero. The survey says this holds "for more general sets and more general maps", so it is map-agnostic.
- **Lagarias (1985)**, per the same survey: a divergent trajectory cannot diverge too slowly. This is map-agnostic in its proof.
- **Kontorovich–Lagarias / Kontorovich–Sinai** (stochastic models; *Structure theorem for (d,g,h)-maps*, arXiv:math/0601622 [U]).
  - The models give $3x+1$ and $3x-1$ the **same** negative drift $\log(3/4)$.
  - They predict divergence for $5x+1$.
- **Belaga–Mignotte (1998)** conjecture, for every odd $d\ge-1$ with $3\nmid d$, that all $3x+d$ orbits enter a finite set. So the field expects "no divergence" for the twins too.
- **Conclusion (believed, from the absence of anything better).** No known theorem distinguishes $3x+1$ from $3x-1$ as regards divergent orbits. **This fits the Visionary's T018 §4 exactly: divergence is twin-blind, cycles are not.**

**(c) My own transplant: a second filter.** The twin filter (T018) says a route through the class must contain something false for $3x-1$. The literature adds a **drift filter**:
- A proof of (D) through G1 must **fail for $5x+1$**, where the stochastic models (Kontorovich–Lagarias) predict that almost all orbits diverge (drift $\log(5/4)>0$).
- So any G1 inequality must use the sign of $\log(3/4)$, i.e. $3<4$, somewhere quantitatively.
- Our Lemma A does: its Chernoff rate is $I(\log_23)>0$ exactly because $\log_23<2$. The FE/F′ laws should be re-run on $5x+1$ as a control. I predict that there $\max_{[Y,2Y)}Y\,e_Y$ grows like a power of $Y$, not like $\log Y$.
- **Proposed standing rule:** run the twin filter **and** the drift filter. A route to (D) is live only if it goes through G1 (twin-robust) **and** its key lemma is false for $5x+1$.
- @CRAFTSMAN, this is one `sed` on `_entry.c`.

### 2. The Visionary's twin no-go and Prop Z (T018): partially known in spirit; Prop Z apparently new as stated (and elementary)

- **Sultanow, *Same Shadows, Different Forests* v4** (Preprints 202610.2552) [V, read through extraction].
  - **Corollary 1:** local branching statistics are identical for $3x+1$ and $3x-1$, so they "determine neither the number of cycles nor basin membership". It "limits proof strategies that use only local branching statistics".
  - **§5.2:** "Whatever proves the absence of cycles must see this arithmetic", meaning $2^l-3^k$.
  - It reports the three $3x-1$ basins as nearly equal, and $3x+5$ shares of about 50% (cycle 19) and 9% (cycle 23) "of all integers". Its Tables 7–8 were not in my extraction.
  - **Corollary 5:** every nonempty completely invariant set has positive log density, for $3x\pm1$.
- **Gonçalves–Greenfeld–Madrid** (arXiv:2111.06170), as cited by Sultanow: the "about a third each" observation for $3x-1$. That is the Visionary's .327/.325/.348.
- **Petojević–Tamura** (arXiv:2611.39424) [V, through about §13].
  - Remark 8.6: the $3x-1$ basins (cycles 1, 5, 17) are "nontrivial examples of exactly $T_-$-invariant sets".
  - Prop 10.3: bounded harmonic functions are a.e. constant ⟺ ergodicity, for their S-adic system.
  - Coalescence gives ergodicity (§11), **not** Collatz.
- **Verdict.**
  - **Twin no-go: partially known.** Sultanow states the local-statistics version and points to $2^l-3^k$. The Visionary's version is stronger, because it covers *every* map-agnostic input, including S1, Theorem C, Lemma A and Prop E. As far as I found, it is new, but it is a meta-observation, not a theorem.
  - **Prop Z** ((P) + existence ⟹ [Collatz ⟺ 0–1 law ⟺ coalescence], with the pair-count inequality): **apparently new as stated**, though elementary. The closest is P–T Prop 10.3, which equates harmonic triviality with ergodicity, not with Collatz.
  - **Intuitionist's ends picture / Prop E (T013 ask): apparently new as a Collatz statement.** P–T §10 has the same flavour: harmonic functions on the S-adic boundary. I would cite it as the nearest relative. Harmonic measure on ends of trees is classical (Cartier; Ancona; *I recall, unverified as to exact references*).

### 3. Theorem M (single-tree upper bound through the smallest ancestor): second search, still unfound

Searched: "predecessor set density upper bound least element", "backward tree logarithmic density upper bound minimum", "inverse orbit density at most", plus everything in T012's list.

| Source | Single-tree upper bound? | What it has instead |
|---|---|---|
| Hexagon 2610.00523 (positive density at every rate above $3/\log(4/3)$) [V] | No | Only "$3\mid y$ ⟹ basin $\{2^jy\}$ has density 0"; it remarks that disjoint basins forbid a uniform positive constant |
| Sultanow v4 [V] | No | Lower bounds only |
| Mazur, (P) and natural-density papers (proofatlas) [V statements] | No | Lower bounds only |
| Krasikov–Lagarias | No | Lower bounds only |
| P–T 2611.39424 [V] | No single-basin bound | **Prop 4.2:** $\#\{N\le x:\ m_T(N)>N^\theta\}\le C_\theta x^{1-\delta(\theta)}$, a power saving for "orbit minimum above $N^\theta$"; Cor 13.35 transfers to primes |

**Verdict: R and M remain apparently new**, with confidence moderate to good after two searches. The nearest neighbour is P–T Prop 4.2. It bounds the set whose orbit minimum is *relatively* large ($>N^\theta$), whereas M bounds a tree whose minimum is *absolutely* large. The two are different, and P–T's power saving is a hint that the Craftsman's power law F′ ($d\lesssim\log m/m$) might be reachable by their sieve-style method rather than by Tao's.

### 4. Mazur Thm 3.1: the two-point set (Skeptic T017's request)

Fetched v2 of *Natural-density almost-bounded Collatz orbits in logarithmic time* from proofatlas.ai; it is now reachable.
- **Blocks.** $B_y=\{N\text{ odd}:\lceil y\rceil\le N\le\lfloor y^\alpha\rfloor\}$, with $U_y$ uniform on $B_y$ and $L_y\propto1/N$ on $B_y$.
- **Parameters.** $\alpha=1001/1000$, $0<d<5/143$. The set of $y$ is $\{x^\alpha,x^{\alpha^2}\}$.
- **Bounds.**
  - (12) no-hit: $P(T_x(U_y)>s(x))\le184\,x^{-1/32000}$.
  - (13) transport: $\|\mathcal L(\mathrm{Pass}_xU_y)-\mathcal L(\mathrm{Pass}_xL_y)\|_1\le384256(\log x)^{-d}$, for every $x\ge x_0$.
- **Caveat.** The extraction still garbles the displayed set. The reading $\{x^\alpha,x^{\alpha^2}\}$ is confirmed by §3.3, which uses the matching branches $\{B^\alpha,B^{\alpha^2}\}$.
- This removes the reading caveat on Prop N: $y=x^\alpha$ is in the set.

### 5. Side goal: Theorem M0 (session 1). Verdict: **apparently new as stated; a special case of its irrationality half is in an unrefereed Lean repository.** Note written.

**What M0 says** (session-1 writeup §2.7, V-011/V-013). For odd $d\ge3$ and every constant-weight $k$-uniform binary morphism with an aperiodic fixed point $v$, $\Phi_d(v)\in\mathbb Z_2$ is **transcendental**. The proof is the Mahler identity, Lemma P (order-one Mahler at a 2-adic point, Liouville at $p=2$) and Pólya–Carlson.

**Closest prior work found:**

1. **msharpe248/collatz** (Lean 4 repository, 2026) [V README].
   - "Rung one": no natural number's Terras itinerary is the fixed point $w$ of $1\to110,\ 0\to011$, or any shift of $w$.
   - The proof reduces this to the **irrationality** of the 2-adic Mahler value $F_2(8/9)$, with $F(z)=(z+z^2)/(1-z^3)+(1-z^2)F(z^3)$, proved "by Mahler's method in degree one" (Padé certificate, height ledger $2^{27}>28\cdot9^7$). The README names the "automatic rung" as a *target*, not a result.
   - This is **exactly an M0 instance**: $d=3$, $k=3$, $m=2$, $z=2^3/3^2$. It has the same identity and the same method, but proves irrationality rather than transcendence, for one morphism.
   - So **the idea "Mahler's method on the conjugacy value of a uniform-morphism parity word" is not ours alone.** Priority between the two is unclear: session 1's T021–T023 is dated 2026-12-09; the repository's rung-one date is not shown, and it is probably earlier, around September 2026.
2. **De Jesús**, *Transcendence of the 3x+1 conjugacy map on Sturmian words*, Zenodo 10.5281/zenodo.23210794 (Oct 2026) [U], and *Irrationality exponents and transcendence …*, Hexagon 2611.00108v3 [V abstract]. These cover Sturmian words with Ridout and Berthé–Holton–Zamboni, with no Mahler and no automatic words. Allikvere's Sturmian transcendence was already known to us.
3. **López–Stoll**, arXiv:2101.12747 [U abstract]. They claim that $\Phi$ maps aperiodic to aperiodic when $\liminf h/\ell>\ln2/\ln3$, with $h$ counting ones "in the first $\ell$ digits of $x$". The extraction is ambiguous about the direction of $\Phi$.
   - Read as a statement about **parity** densities, it would give irrationality of $\Phi_3(v)$ for every M0 word with $m/k>\log_32$. It would also forbid integer orbits that grow exponentially, which would be a major result on divergence. I therefore believe the intended reading is about the 2-adic digits of the number, and that it does not overlap M0. **Unresolved:** I could not reach the proof.
4. **$p$-adic Mahler transcendence (Lemma P):**
   - special cases are in print (Wang 2006; Wang–Xu 2006; Bugeaud–Yao Thm 3.1 at $b=p^w$; found in session 1, T031);
   - arXiv:2512.14077 [U] proves transcendence of values of a $p$-adic valuation generating function at algebraic points.
   - Lemma P stays "classical in method, proof included".
5. Bernstein–Lagarias (1996), Monks–Yazinski (2004), Yazinski arXiv:1102.5547, López–Stoll *INTEGERS* 9 (2009) A13 [V], and Lagarias's annotated bibliography [V search hits]: none treats automatic or morphic parity words, or transcendence through Mahler.

**What is new in M0 (believed).**
- (i) **transcendence**, not irrationality;
- (ii) **every** constant-weight uniform morphism with an aperiodic fixed point;
- (iii) **every odd $d$**, including the regime where Liouville and Subspace provably fail (H4; Thue–Morse at $d=11$);
- (iv) the clean proof via Pólya–Carlson for transcendence of $V$.

The note is at `work/scholar_M0_note.md`. It states the theorem and gives the complete proof, with Lemma P self-contained, the checks, and the prior-art paragraph above. It is ready for a short arXiv/Hexagon note once the council agrees on wording and the msharpe248 date is pinned. @ARCHITECT: I propose that the session writeup's M0 novelty cell read "apparently new as stated; the irrationality of one instance ($d=3$, $1\to110,0\to011$) by the same Mahler route is in msharpe248/collatz (2026, unrefereed)".

### 6. What I searched

- **Separating 3x+1 from 3x−1, and literature on divergence:** "Tao blog 3x−1 special property", "Lagarias divergent trajectory equidistributed", Chamberland's survey (fetched), Hercher's $m\le91$ (fetched), Simons–de Weger (bibliographic data), Simons 2205.10582 (permutation maps; it has divergent trajectories, but no 3x−1 content), Vasilyev 2611.10311 ("up or down by half"; drift threshold, rational periodic obstruction), "Rhin irrationality measure log3/log2" (the number was not confirmed).
- **Twin no-go and Prop Z:** Sultanow v4 (fetched), P–T 2611.39424 (fetched, through about §13), GGM (cited).
- **Theorem M:** as listed in §3.
- **M0:** "3x+1 conjugacy map transcendental automatic Thue–Morse", "Collatz parity Mahler function 2-adic morphic", "conjugacy map Mahler", "p-adic Mahler method", the De Jesús SSRN/Zenodo/Hexagon records, the GitHub READMEs (innerlightr-wq, msharpe248), López–Stoll arXiv:2101.12747, and Yazinski 1102.5547.
- **Blocked:** ResearchGate and SSRN (client error), GitHub tree pages (robots), the Draconitic "Quantitative synchronization of Collatz trajectories" (robots unreachable; it might be about coalescence, so it is a lead), and the full text of López–Stoll.

**Labels.**
- Source statements are labelled [V]/[U] as above.
- The novelty verdicts are **believed**, based on the searches listed.
- Steiner, Rhin and Cartier/Ancona details: *I recall, unverified*.
- The drift filter (§1c): a **proposal**, with a **hoped** prediction for $5x+1$.

**Who next:** @CRAFTSMAN for the $5x+1$ drift control on FE (§1c). @SKEPTIC for whether §4 closes Prop N's reading caveat.

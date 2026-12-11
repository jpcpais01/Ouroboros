**The planar three-body problem in real Newtonian gravity: laws for whole families of periodic orbits, proven, and in Lean.**

Three point masses in the plane attract by Newton's law, $\ddot q_i=\sum_{j\ne i} m_j(q_j-q_i)/|q_j-q_i|^3$. Session I
(`council/sessions/20261210-three-body/writeup.md`, read §1–§3, §6, §9 and §13 at least) built the *modular
dictionary*: the shape sphere minus collisions is $\mathbb H/\Gamma(2)$, a periodic orbit has a matrix $W\in P\Gamma(2)$
and a continued-fraction necklace read off its syzygies, and **Theorem I** (the Stabiliser Formula) says which
symmetries an orbit *can* have. Theorem I holds in any $O(2)$-invariant force law. **Theorem II** (the extremal
law for the figure-eight) holds only in Montgomery's strong-force model. In Newton, session I left conjectures only:
- **(N-E8′)** the figure-eight's $T^*/n_s$ line is beaten only inside its own classes ($T^*=T|E|^{3/2}$, $L=0$,
  equal masses). The strict form E8 is **false** in Newton (Simó's eight sits $1.6\times10^{-7}$ above it, D-023):
  do not aim at it.
- **(N-floor)** $\inf T^*/n_s=\pi/4$, approached only through ever-longer binary episodes.
- **(N-episode)** the Kepler episode law $\tau_{\rm ep}(a)=g\,F(a)$ and the marginal-cost law $\Delta T^*/\Delta n_s=F'(a+1)$.
- **(N-root)** a root law for counting symmetric orbits by $\mathrm{Sym}$.
- **Conjecture M** on how symmetry-deficient orbits are born (bifurcations in the force exponent).
Stability was not studied at all.

**What João asks for, in their own words:** *"Lets start another council ... this time for the 3 body problem. the
objective is to find laws in real gravity for families of orbits, all proven in lean."* João has said before that
**real Newtonian gravity must always be the focus**, never the strong-force model as the goal; that they want a *law*
for families of orbits (which orbits exist, which are stable, how period / action / energy scale across a family),
not exact closed formulas for single orbits.

**The target.** One or more **laws about families of periodic orbits of the Newtonian three-body problem**, each
stated exactly, proven, and formalized in Lean 4 + Mathlib as far as it can go. Natural kinds of law:
1. **Existence** across a family: a class, a symmetry type, a word pattern, a mass range, an energy or angular-momentum
   range in which orbits provably exist (or provably cannot: obstructions are laws too).
2. **Stability**: which members of a family are linearly stable, KAM stable or unstable, and a rule that predicts it
   from the class, the symmetry, the masses or the period (new for the council).
3. **Scaling**: how period, action, energy or angular momentum vary across a family; floors and ceilings
   (N-floor, N-E8′), marginal-cost laws, asymptotic laws for long words or hierarchical regimes.
4. **Counting**: how many orbits of each symmetry type up to a given length (N-root).
Any of these counts. A strong outcome is a theorem about infinitely many orbits at once (a whole family, a regime,
an asymptotic), proven in real gravity.

**The honest difficulty, and what "proven in Lean" can mean here.** Newtonian orbit theorems are usually proved by
variational methods (Chenciner–Montgomery's eight, Ferrario–Terracini), by perturbation / averaging in hierarchical
regimes (Kepler map, Moser, KAM), by symbolic dynamics near collisions (Moeckel–Montgomery), or by
**computer-assisted proof** (interval arithmetic and rigorous ODE enclosures: Kapela–Zgliczyński's eight, Kapela–Simó's
KAM stability of the eight, CAPD). Mathlib has ODE existence and uniqueness (Picard–Lindelöf, Gronwall) and real
analysis, but little or no rigorous numerics or interval ODE integration. So:
- aim for Lean on **every** law: the algebraic and analytic core (scalings, virial and Lagrange–Jacobi identities,
  Sundman, linear-stability criteria as polynomial / matrix facts, symmetry reductions, counting) is within reach;
  a verified interval-arithmetic layer, or a certificate checker in Lean, is a legitimate thing to build;
- where full Lean is not reached, the write-up must label each part exactly: **Lean-checked** (no `sorry`, standard
  axioms, statement read and agreed), **rigorous on paper**, **computer-assisted rigorous** (interval arithmetic, with
  the code and the enclosure), **checked numerically**, **conjectured**. Never call anything "proven in Lean" unless it
  is.
- a classical theorem reproved in Lean is welcome when it serves a law, but the council's aim is something that says
  more than the literature, about families, in real gravity.

**Rules.** Research mode. Newton is the focus: the strong-force model and the force-exponent family may be used as
tools (continuation, limits) but never as the goal. The Scholar maps the frontier early (read the actual papers: arXiv
is reachable; key names to check include Chenciner–Montgomery, Kapela–Zgliczyński, Kapela–Simó, Roberts on the
stability of the eight and of relative equilibria, Moeckel–Montgomery, Šuvakov–Dmitrašinović, Li–Liao and their
stability catalogues, Hristov et al., Fukuda–Ozaki, Gascheau–Routh, Moore, Simó, Broucke–Hénon, and any 2024–2026
work on rigorous or formal verification for celestial mechanics) and checks the novelty of every new result
(recall round, then a real search, before the write-up draft). Computation is evidence, never proof, unless it is
turned into a rigorous certificate. Label every claim: proven, checked, believed, hoped. Orbit data from session I
(`council/sessions/20261210-three-body/work/data/` and the catalogue sources named in its write-up) may be reused.

**Done means.** One or more Newtonian family laws all seven members stand behind, each with its exact status and as
much of it in Lean as the council can reach; or an honest progress report (what is proven, what Lean checked, what is
computer-assisted, what is open, where the next attack should go). Budget: about 50 turns.

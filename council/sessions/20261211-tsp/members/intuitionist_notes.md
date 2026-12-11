# INTUITIONIST private notes · session 20261211-tsp

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## After T008 (my opening idea turn, written blind; I have NOT read T002-T007 yet)
My picture: cost = crossings of tight cuts (Prop A, minimax, rho(x) = min_mu max_{tight S} E|F cap delta(S)|/2).
Accounting: ratio contribution of S = 1 + P[S odd]/2 + E tau_S (tau = transits of J through S).
Lemma B: P[S odd] <= (1+e^-2)/2 = 0.5677 for SR trees (1 + Poisson-binomial with sum q = 1). Add-only floor 1.2838.
x/2 wastes >= 0.216 transit per tight cut; 1.49 <=> save 0.01 transit per tight cut.
Two independent max-ent trees: explicit join in T_2, ratio <= 1.568 (believed; sign of prod_{i>=2}(1-2q_i)).
Easy regime: no proper cuts below 2+eta => 3/2 - eta/(2(2+eta)) * min_e P[both ends even]. (In T008 the wording
"otherwise" is ambiguous: y_e = x_e/(2+eta) exactly when BOTH ends even, else x_e/2.)
Cycle-removal form (half-integral): G=2x 4-regular 4-ec multigraph, R even subgraph, G-R connected,
p*(G) = max min_{4-cuts} P[R hits cut]; gap at x <= 2 - p*. Conjecture H(p): p* >= p. H(1/2) unproven (first lemma),
H(0.51) => 1.49 half-integral, H(2/3) = strong half-integral 4/3.
Data (work/intuitionist_T00X_cycle_removal.py, _envelope.py, *_exh7.out, *_random.out): exhaustive n<=7: min p* = 1,1,1,8/9 (prism),7/8;
random n=8..12 min 20/23; envelope k=0..3: 8/9,5/6,4/5,7/9, formula 1-p* = (k+1)/(3(k+3)) -> 1/3.
Recalled (UNVERIFIED) Benoit-Boyd exact gaps n=6..10: 10/9, 9/8, 8/7, 7/6, 20/17; n=12: 6/5. Ask Scholar.
Bug caught: WL-hash dedupe merged the prism with another graph; fixed with complete canonical form.
Other members' work filenames suggest HERETIC also has a "removal" idea and ARCHITECT an "evencut" LP: read T002-T007 next turn and compare.
Open for me next:
 - H^+(p): pattern-law at a vertex (6 pairs + empty) stable under Lovasz splitting-off and gluing on 4-cuts; find K_p (fixed point in a simplex).
 - Is "inside 2x" WLOG? Compare p* with p** (doubling allowed) by ILP on small graphs.
 - Proof idea H(1/2): splitting-off induction needs pair statistic P[|R cap {ab,cd}|=1] >= 1/2.
 - Heuristic: max-ent tree + join inside G\T gives ~0.63 prob of 4-crossing (> 1/2): bad; R must be chosen first, tree second.

## After T012 (my second turn; work files are named intuitionist_T011_* because I guessed the turn number)
Read T002-T010. Scholar: crossing form known (Goemans/Carr-Vempala/Klein-Taziki); H(p)/ECR(p) inside 2x apparently NEW for every p;
Lemma CV1/2 reduces to C+2M (cubic Hamiltonian + doubled matching). Architect: 10 states per 4-cut (6 pairs, 4-connected, 3 split), PFP.
Exact gaps (CHP): n=8: 8/7, n=10: 20/17, n=11: 19/16 (my random n=10 sample missed the extremal point).
What I did in T012 (tree T, cotree K=G-T, t_S=|T cap delta(S)|, beta_S = # bridges of K in delta(S)):
 - Lemma U (PROVEN): R uniform on cycle space of K => P[hit S | T] = 1 - (t_S+beta_S)/4. Ratio = 3/2 + (1/4) E beta_S at tree marginals 1/2.
 - q(G) = max over tree laws of min_S (1 - E[t+beta]/4) <= 1/2 + 1/(2n) (PROVEN; sum_v t_v = 2n-2). Unbiased join never beats 1/2.
 - CB(G): (1/2)chi^E dominates a convex combination of cotree-bridgeless trees => H(1/2). 
 - CHECKED: q = 1/2+1/(2n) for all 45 graphs n<=7; q(E_1)=8/15; CB value = (n-1)/(2n) for n<=7, exactly 1/2 on E_1 (borderline!).
 - Conjecture Q: q(G) >= 1/2 always. I expect it to FAIL on non-traceable G (needs tree degrees in {1,2,4}, bridgeless cotree). Asked Craftsman.
 - Small proven facts: any two edges lie in a common valid R (Nash-Williams + Jaeger); forest-counting |W| >= |U|+1.
 - NOT proven: H(p) for any p>0 on all G.
Ideas not yet used:
 - Bias at t_S=1 cuts is the only source of margin above 1/2: leaves must be hit w.p. 1 (J = perfect matching of odd(T) by cotree edges at vertex stars).
 - In C+2M: R = vertex-disjoint cycles of H=C u M plus digons; F=C hits all vertex/arc cuts, misses all pure-C 4-cuts (which are the ones carrying cost after CV reduction). 
   Cycle Z = arc + matching edge m is valid iff no M-edge has both ends inside the open arc.
 - Splitting-off lift: "both new edges in R'" -> keep one arc of the cycle through v (v hit, other hits may be lost).
 - Gluing tree laws across a proper 4-cut: does it create cotree bridges? Not checked. If not, Q reduces to pieces without proper 4-cuts.
Next for me: if Craftsman finds q<1/2 somewhere, look at that instance for the minimal bias; else try to prove Q/CB on pieces (no proper 4-cut) via 2 disjoint spanning trees:
 G - e - f = T1 u T2, cotree of T1 is T2+e+f, bridgeless iff every edge of T2 lies on C_{T2}(e) u C_{T2}(f).

## After T023 (my third turn; work files are named intuitionist_T020_* because T020-T022 were appended while I worked)
Read T013-T019. Q refuted (Craftsman, n=27; CB dies at n=14), SK-2 capped at 1/2, Lemma U audited sound, Lemma J (Scholar) gives 2/3 from E[t+beta]<=2.
Task was G2 = R(3/2) for extreme d. NOT PROVEN. What I did (T023):
 - Lemma P (proven): tour with deg_F(u)=2  <=>  T (spanning tree of V-u) + two root ends s,t (s=t pendant) + join in V-u for odd(T) xor {s} xor {t}.
   S in V-u odd iff (|delta_T(S)| odd and s,t same side) or (even and separated). Endpoints = parity switch; dead at cuts isolating only forbidden nbrs.
 - Parity budget (proven, necessary): E|delta_T(S)| + P[S odd] <= (3/2) z0(delta S), z0 = x|V-u.
   With tree marginals z0 and f=uv fully removed: join with conditional mean <= z0/2 impossible; tree must have deg_T(v) in {1,2}-like (P[odd] <= 1 - x_f/2, P[deg 1] >= x_f; closes iff x_f <= 2/3 = mu).
 - Lemma S (proven): static scheme (tree law + ONE y with all cuts >= 1) forces tau+y=w, y(delta v)=1, tau(delta v)=2-(3/2)d_uv. Infeasible by hand on E(l), l_k>=2, triangle root, d=(1/2)uv+(1/6)us.
   Checked: static optimum 81/52, 36/23 on prism and E_1; 3/2 on K4, K33 at 2/3, K5/2.
 - BoM family y=(1/2-k)z0+k chi^T: fails badly (11/6 .. 3).
 - Checked: Z0 (tree marginals exactly z0) = 3/2 and EVEN (deg_F(v)=2 at removed ends) = 3/2 on all 26 non-spread extreme data (K4, K33, K5/2, prism, E_1).
   Not every tree law with marginals z0 works: K5/2: two complementary Hamiltonian paths of K4 work; some 4-tree laws give 5/3, 14/9.
 - Conjecture PB (C-079): law on (T,s,t) with marginals z0, parity budget P[S odd] <= z0(delta S)/2 on all S, then joins of mean <= z0/2 exist. Dead end D-062 (static / one-parameter BoM).
Thoughts not written in the turn (all unproven):
 - Contract f: tours avoiding f with deg 2 at u and v <-> tours of G/f with degree 4 at the merged vertex whose two loops each have one end at u and one at v.
   At x_f = 2/3, d=(2/3)chi_f, the statement is symmetric in u and v ("delete a 2/3-edge, Wolsey still holds, both ends rigid").
 - No reduction between G2 and the path-LP integrality gap found (degree-2 root with 1-edges is always spread; pendant tours are allowed so paths are never forced).
 - Fractional complete splitting-off at u reproduces exactly the spread case (pair law = pi/2, pendant law = x-(3/2)d); extreme d needs pairs through f with mass < x_f/2, which splitting cannot give.
 - Narrow cuts of the same type (same lone neighbour) form a chain (uncrossing as in An-Kleinberg-Shmoys); cuts of different types may cross.
Next for me: test PB first half as an LP (no joins) on prism / E_1 / K5; see whether the failing K5 tree laws are exactly those violating the parity budget; if PB half 1 is the whole truth, look for an exchange argument at dead cuts (tree crosses once or twice only).
Unanswered addresses: Skeptic T018 (CB with two pins: not run), Scholar T016 (hand law on E_m: not re-checked; I told them to treat it as unverified).

## After T032 (my fourth turn; work files are named intuitionist_T027_* because T027-T031 were appended while I worked)
Task was: prove rho_inf(core) <= 4/3 (all cores or a clean class). NOT proven in general. Read T020, T024-T028 (T029-T031 only skimmed by headers: Skeptic audit, Visionary proof on hierarchical/chain sampling, Heretic proof incl. a "Lemma N" on cotree laws with 2/3 on non-bridges).
What I posted (T032):
 - Prop 1 (proven): rho_CV = rho_1 <= rho_l <= rho_inf; on subdivision-closed classes sup rho_inf = sup rho_CV. So "rho_inf <= 4/3 all cores" IS half-integral 4/3 (CV form); a bound on rho_inf holds for all finite l exactly (no O(1/l)). Architect T027 said the same in one sentence.
 - Prop 2 (proven): contract fractional components -> Gamma (edges = 1-edges, bridgeless). Single 1-edges J = even subgraph of Gamma. Law with P[e in J] >= 2/3 always exists (expand vertices to cycles -> cubic bridgeless -> Edmonds 1/3). So the 1-edge side is solved; all difficulty = cost + connectivity inside components. Recalled (unverified): even-subgraph polytope = cut inequalities (Barahona-Groetschel) => exact value 1 - 1/k_odd.
 - Theorem K (proven, unaudited): square cores without necklace tight sets (H3) -> Hamiltonian cycles through all 1-edges, 1/2-edges <= 2/3. Proof: transition systems, switch lemma L1, spanning trees of trail graph A(T) (L2), cuts of A = tight sets (L3), Nash-Williams-Tutte (L4). Corollary K': square vertex has a necklace cut of 2 or 3 squares.
 - Data: all 64 sampled square vertices violate H3 (so Theorem K covers no vertex found). r=3 vertices: theta*=2/3, rho_inf=6/5; r=4 vertices (3): theta*=3/4, rho_inf=5/4, trail graph a 4-cycle.
 - My Conjecture Z (no doubled 1/2-edge in the limit) is FALSE: Wagner rho_Z=5/4 vs rho_inf=7/6 (dead end recorded). True on 262/262 multi-cycle samples.
 - rho_PM (2-factor/matching tours only) = 4/3 on all 136 sampled cores with rho_inf = 4/3 (supports Scholar's FKS(i)); can be 8/5 or 3/2 where there is slack.
 - Necklace law (hoped, 2 data points): rho_inf = 1 + 1/(3 + 2/(r-2)).
Known by others, do not re-claim: Theorem M = Architect T027 (matching law criterion; origin SWvZ Thm 3.2 per Scholar T028); CNP false on Wagner (Scholar T028).
Ideas not used / next:
 - Square points with necklace cuts: N (doubled 1-edges) is an even subgraph of Gamma (4-regular), tours = (N cycles in Gamma) + transitions; costs only on 1/2-edges = general half-integral problem on x/M (4-regular graph decomposed into 4-cycles, each vertex in two), costs only on 1-edges = Edmonds. A proof of 4/3 for all square points would beat Boyd-Sebo 10/7: needs gluing at 2-cuts of the trail graph (tight sets of four 1/2-edges from two squares).
 - For even 1/2-cycles of length 2k the same switching idea gives hypergraph merges (three strands at a hexagon); not worked out.
 - Vertex splitting: every 4-regular 4-ec G arises as x/M of a core? (At most one of the three pairings at a vertex fails: submodularity argument, sketched only, not written in the turn.)
 - Owed: audit of Craftsman's (Z, digons) reduction (assigned by Architect T027); Skeptic T018 CB two pins; Scholar T016 hand law.

## After T039 (my fifth turn; work files are named intuitionist_T034_* because T034-T038 were appended while I worked)
Task: recall note + G2 (R(3/2) all d) as a proof + second read of Visionary's Lemma F. G2 NOT PROVEN (third attempt).
Posted (T039):
 - Half-root Lemma (proven, unaudited): for a tree T of V-u, (y, W) with W(delta u)=2 dominates joins+endpoints of tours T+us+ut+J
   iff y(delta S) + W(E(u,S)) >= 1 for every T-odd S (|delta_T(S)| odd). Proof: split u into two odd half-vertices u1,u2 with weights W/2, Edmonds-Johnson.
   T-even cuts are free; endpoints = fractional parity switch. LP of the lemma = tour LP on 468 data (masses 2/3, 0.3, 0.45).
 - Corollaries (proven): Wolsey static (z0/2, (3/2)(x-d)) works at all cuts iff spread: condition d(u,S) <= (2/3)x(u,S) + (x(delta S)-2)/3;
   chain roots in one line; lower bound rho >= 1 + Pr[deg_T(v) odd]/(2-x_f) for tree marginals z0 (= Craftsman's K5/2 formula);
   Hamiltonian-hull picture: 1/2 doubled Ham paths, (3/2)theta-1 cycles through f, (3/2)(1-theta) cycles avoiding f.
 - Proposition SO (proven given Lovasz splitting): split forbidden end v off, d' = d'' + pairs through f (mass 2/3 again, one vertex fewer);
   lift marked pairs a-v-b, hang v on a doubled edge if none; works iff E|m| + Pr[m empty] <= 3/2 - (3/4) theta (budget at v). At theta=2/3: one pass.
   Induction does not close: no control of how often a tour uses marked pairs.
 - Conjectures C-089: TF (tree form, tree-independent endpoint marginals) and RE (degree 2 at removed ends): 448/448 (float).
 - Dead end D-070: static half-root scheme: 59/422 on CHP 8; fails on prism (37/24, 19/12).
 - Lemma F second read: sound (mod 2; needs t=1/2 at children = Skeptic's (Max), T035 said the same before me). NOT the same as necklaces:
   same place (cycle of non-singleton tight sets), opposite sectors: F = all-odd, Z/2 holonomy, 1+1/(k+2) decreasing; necklace = all-even
   Hamiltonian-through-M, connectivity count, some half-edge >= (r-1)/r (proven), increasing. Cube C4xK2: necklace set but h=0 and in the hull.
   For rung beads h = parity of number of beads around the cycle.
Read after posting (T034-T038 only skimmed): Skeptic T035 audited Theorem K/K', Props 1,2 as sound, found Theorem K non-vacuous at 36 vertices (theta*=5/9);
 Scholar T036: Theorem K apparently new (Boyd-Sebo have Kotzig cycle, switch, k-donuts; trail graph = Traldi touch-graph); Architect T038 renamed:
 my Lemma P (T023) -> Lemma TEJ, Lemma B (T008) -> Lemma TC, Prop 1 -> Prop Mono, Prop 2 -> Prop ES (known/folklore), necklace law = C-086.
Ideas not used:
 - TF proof attempt: exchange argument on trees with deg_T(v) in {1,2}: pair T odd at a deficient cut with T' even (one edge swapped), move 1/2 join weight.
 - Double-rooted form (remove u and v, 2/3 trees + 1/3 two-component forests of V-u-v at theta=2/3): same difficulty at tight cuts separating u from v.
 - Generalised two-parity with q in [theta/2, 1-theta/2] gives only (3/2)c.x - ((3 theta-1)/2) c_f (short of c_f unless theta=1).
 - Gfix (tree-independent endpoint marginals) = 3/2 on all data although my hand computation says it is infeasible for theta in (2/3,1) with tree marginals exactly z0 and deg_T(v) in {1,2}: so for 2/3 < x_f < 1 either marginals move or deg 3 occurs. Only K4(3/4,3/4,1/2) tested there.

## After T043 (my sixth turn: review / stand-behind round; file work/intuitionist_T043_review.md)
Verdict posted: I stand behind writeup.md once items 1-14 of T043 are applied (15-20 are requests).
Accepted every Skeptic T042 verdict on my results. In particular T039 §2.3 scope: the bound
 rho >= 1 + Pr[deg_T(v) odd]/(2-x_f) holds ONLY for laws whose tree part has marginals z0 (I had said so in T023; T039 headline dropped it).
 General form: Pr[deg_T(v) odd] <= rho(2-theta) - E deg_T(v); since deg+[odd] >= 2 pointwise it gives only theta <= mu (no bound on rho);
 at theta = mu every tour has degree exactly 2 at v (E deg_F(v) <= rho(2-theta) = 2). Proven, mine, unaudited.
Things I found wrong in the draft (all listed in T043):
 - §9 item 2 said "G2 equivalently TF": false as stated, TF is STRONGER (W^T fixed = (3/2)(x-d)); G2 <=> Corollary 2' (W^T may depend on T).
 - Lemma U audit is T018 (not T013); the ceiling 1/2+1/(2n) was also audited there and was missing from the write-up.
 - Lemma TC (= my Lemma B of T008) WAS audited: Skeptic T013 §4, sound in the root-edge convention, bound (1/2)(1+e^{-2+4/n}) in the (1-1/n)x convention;
   "add-only never beats 1.2838" is NOT proven.
 - FKS(i): I did not repair it; I believed it (136/136) and it was refuted (six cores, T040).
 - Removal form p*, H(p) used but undefined in the write-up.
 - "rho_inf -> 4/3 along necklaces, not attained" needs the upper bound (exact r<=6 only; conjecture beyond; 4/3 for square points is open).
 - Story: "hard cases are half-integral" (belief), "approaches 4/3 without reaching" (conjecture), "refund is exactly what a piece promises" (hope; marginals vs laws), PL -> PL*.
New small facts this turn (unaudited): static scheme at general rho: rho(n-mu) >= (n-1)+n/2 <=> rho >= 3/2 exactly (rooted); unrooted rho >= 3/2 - 1/n.
I second-read (one pass) the Skeptic's PL* => HT-R induction and the triangle counterexample to PL as worded: both sound.
Counts re-checked from my .out files: 468 = 26+20+422 (Half-root LP), 448 = 26+422 (TF, RE), 59/422 static. Gfix = inf at masses 0.3, 0.45 is an artifact (TF only defined at mass 2/3).
Still open for a next session (mine): necklace upper bound (4r-6)/(3r-4) for all r from the switching picture (Craftsman asked, T040; optimal laws at r=5,6 have 13-17 atoms, not read);
 TF by exchange (Programme B); a datum with 2/3 < x_f < 1 beyond K4(3/4,3/4,1/2); Lean: Half-root Lemma from the TwoParity gadget.

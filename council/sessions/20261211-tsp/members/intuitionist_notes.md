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

#!/usr/bin/env python3
"""Assemble the final writeup.md (ARCHITECT T048) from the T041 draft and three rewritten parts.

Sections 2 and 3.1-3.5 are taken from the draft (work/architect_T041_writeup_draft.md) with the anchored
replacements below (each anchor must match exactly once; whitespace is matched loosely); the legend, the story,
section 1, the summary table 3.0 and sections 4-10 are the rewritten parts A, B, C.
Run from the repository root:  python3 council/sessions/20261211-tsp/work/architect_T048_assemble.py
"""
import re, sys, pathlib

W = pathlib.Path("council/sessions/20261211-tsp/work")
draft = (W / "architect_T041_writeup_draft.md").read_text().split("\n")
A = (W / "architect_T048_partA.md").read_text()
B = (W / "architect_T048_partB.md").read_text()
C = (W / "architect_T048_partC.md").read_text()

def lines(a, b):  # 1-based inclusive
    return "\n".join(draft[a - 1:b]) + "\n"

sec2 = lines(112, 145)
assert sec2.startswith("## 2. Setting and notation"), sec2[:40]
sec3 = lines(169, 516)
assert sec3.startswith("### 3.1 The classical backbone"), sec3[:40]

fails = []
def rep(text, old, new, count=1):
    pat = r"\s+".join(re.escape(tok) for tok in old.split())
    found = re.findall(pat, text)
    if len(found) != count:
        fails.append((len(found), old[:90]))
        return text
    return re.sub(pat, lambda m: new, text)

# ------------------------------------------------------------------ section 2
sec2 = rep(sec2, "support graph. A set $S$ is *tight* if $x(\\delta(S))=2$.",
"""support graph. A set $S$ is *tight* if $x(\\delta(S))=2$. Subtour points are read on multigraphs: parallel edges are
allowed (contractions of tight sets create them).""")
sec2 = rep(sec2, "odd. It is used as a cited theorem on paper and as a named hypothesis in Lean.",
"""odd. It is used as a cited theorem on paper and as a named hypothesis in Lean.
- **Removal form** (INTUITIONIST T008, HERETIC T006). For half-integral $x$, $G=2x$ is a 4-regular 4-edge-connected
  multigraph and its tight sets are the 4-cuts. An even subgraph $R$ with $G-R$ connected is *removable*; $G-R$ is a
  tour that crosses a 4-cut twice if $R$ meets it and four times if not. $p^*(G)$ is the largest $p$ such that some
  law on removable $R$ meets every 4-cut with probability $\\ge p$; then $\\rho_T(x)\\le2-p^*(G)$. **H($p$)**:
  $p^*\\ge p$ for every such $G$; $\\frac12,\\ 0.51,\\ \\frac23$ correspond to $\\frac32,\\ 1.49,\\ \\frac43$. H($p$) is
  not proven in general for any constant $p>0$ (only on classes, e.g. Theorem 6); equality $p^*=2-\\rho_T$ fails
  pointwise (§5, item 4).
- **CHP.** The lists of vertices of the subtour polytope, one per isomorphism class, of Cook–Hougardy–Petrich
  (arXiv 2603.12995, read by the SCHOLAR, T010; data doi 10.60507/FK2/JK95PC): 13, 56, 462, 4,973, 68,342 classes
  for $n=8,\\dots,12$. The files are not in the repository; the HT-R certificate files contain their 531 instances
  with $n\\le10$ in full, the runs of §7 rows 3, 4, 7, 8 need the download.""")

# ------------------------------------------------------------------ section 3.1
s = sec3
s = rep(s, """*Label.* "Only if": **Lean** (`TwoParity.lean`, `two_parity`), with Edmonds–Johnson for the extended graph as the
hypothesis `EdmondsJohnsonAt`. "If": proven (single reader, audit pending T041). Checked exactly""",
"""*Label.* "Only if": **Lean** (`TwoParity.lean`, `two_parity`), conditional on one instance of Edmonds–Johnson (on the
extended graph $G^+$: the hypothesis `EdmondsJohnsonAt`, not proved in Lean). Both directions: proven (second reader
SKEPTIC, T042, who re-derived the four cut cases, the parity bookkeeping and the exact $\\frac12$–$\\frac12$ split).
Checked exactly""")
s = rep(s, "276,320 triples $(z,c,W)$, maximum ratio exactly 1,",
"""276,320 triples $(z,c,W)$ (one $z$ per instance, the optimal path-LP point, against ten costs each: a test of the
cost form $\\min J_W+\\min J_{W\\triangle\\{s,t\\}}\\le c\\cdot z$, not of membership itself), maximum ratio exactly 1,""")
s = rep(s, """*Label:* proven (single reader, audit pending T041); the
accounting is **Lean** (`path_plus_tour_le`; tree domination and tourhood of $T+J$ are hypotheses or not formalized);""",
"""*Label:* proven (second reader SKEPTIC, T042); the accounting
inequality is **Lean** (`path_plus_tour_le`: $W$, $T$, $J_C$, $J_P$ are arbitrary sets with the stated cost
hypotheses; that $T$ is a tree, $W=\\mathrm{odd}(T)$, tourhood and shortcutting are not formalized);""")
s = rep(s, """Edmonds–Johnson; each join has exactly one edge at each $u_i$ because the weight there is
exactly 1.""",
"""Edmonds–Johnson; each join has exactly one edge at each $u_i$ (the degree there is odd and its mean is at most
$\\frac12W(\\delta(u))=1$), and every edge at $u_i$ has probability exactly $\\frac12W$.""")
s = rep(s, """that separate usable neighbours of the root. *Label:* proven (single reader, audit pending T041). Checked (float):""",
"""that separate usable neighbours of the root. (The first half is standard, Edmonds–Johnson as used by KKO; the
discount at the root is the content.) *Label:* proven (second reader SKEPTIC, T042, both directions). Checked (float):""")
s = rep(s, "of the 13 CHP classes with $n=8$; `work/intuitionist_T034_lemmaG.py`). Consequences are in §3.3 and §3.5.",
"""of the 13 CHP classes with $n=8$; `work/intuitionist_T034_lemmaG.py`). Consequences are in §3.3 and §3.5.

**Corollary 2′ (tree form of R).** Let $b\\ge0$ with $b(\\delta(u))=2$. Then $b$ dominates the mean of a law on tours
iff there are a law on spanning trees $T$ of $V'$ and pairs $(y^T,W^T)$ with $W^T(\\delta(u))=2$, each satisfying
$(*)$, such that $\\mathbb E[\\chi^T+y^T]\\le b$ on $E(V')$ and $\\mathbb E[W^T]=b$ on $\\delta(u)$. R($\\rho$) at $(x,u,d)$
is the case $b=\\rho(x-d)$. *Proof.* $b(\\delta(u))=2$ forces $\\deg_F(u)=2$ in every tour of the law; a connected even
multigraph has no bridge, so $F-u$ is connected and $F=T+\\{us,ut\\}+J$; apply Theorem 2 tree by tree. $\\square$
(INTUITIONIST T039; the two sentences of the proof are the SKEPTIC's, T042. *Label:* proven, second reader SKEPTIC,
T042.)""")

# ------------------------------------------------------------------ section 3.2
s = s.replace("⁠", "")
s = rep(s, "in Carr–Vempala form (Boyd–Sebő Theorem 9, read by the SCHOLAR, T036), which is open.",
"""in Carr–Vempala form (Boyd–Sebő Theorem 9, read by the SCHOLAR, T036), which is open.

*Partially known* (SCHOLAR, review round, T046): Villa–Vercesi–Barta–Mastrolilli, arXiv 2507.07003v3, Lemma 3 (one
subdivision step does not decrease $\\rho_{CV}$) and §5.2, Theorem 4 (a law on the core lifts to every subdivision,
the hole averaged over its positions, with constant $2\\mu(W_0)+\\mu(W_1)+2\\mu(W_2)$ on a chain). Ours beyond theirs:
the exact LP with equality, the coefficient $2(1-\\frac1\\ell)$ at finite length, cores that are not vertices, and
$\\sup\\rho_\\infty=\\sup\\rho_{CV}$ on a class. The council found their paper only in the closing review (§8).""")
s = rep(s, "*Label:* **Lean** (`Tours.lean`: `odd_cut_usage`, `odd_cut_bound`). Partially known:",
"""*Label:* **Lean** (`Tours.lean`: `odd_cut_usage`, `odd_cut_bound`; what is stated is the lemma for a cut consisting
of $k$ chains, each with the row $\\mathbb E\\,\\mathrm{usage}\\le\\rho$; parity only). Partially known:""")
s = rep(s, """so a hierarchical tour uses every bundle; parity as above.
*Label:* proven (single reader, audit pending T041).""",
"""so a hierarchical tour uses every bundle; parity as above.
*Label:* proven (second reader SKEPTIC, T042).""")
s = rep(s, "is forgotten. With connectivity the value can be larger (§5, item 9).",
"""is forgotten. With connectivity the value can be larger (§5, item 9).

**Proposition ES** (INTUITIONIST T032; second reader SKEPTIC T035; **known**/folklore). Every bridgeless multigraph has
a law on even subgraphs with every edge at probability $\\ge\\frac23$; so for costs that vanish on the $\\frac12$-edges
the limit LP holds at $\\frac43$ on every half-integral core.""")
s = rep(s, "necklace cut exists, $x$ is a convex combination of Hamiltonian cycles.",
"""necklace cut exists, $x$ is a convex combination of Hamiltonian cycles. (Corollary K′ of T032, "a square vertex
   has a necklace cut of two or three squares", is sharpened by Theorem 7 (c): "two".)""")
s = rep(s, "*Label.* (1), (2) with marginals $\\frac13$: **Lean** (`Tours.lean`:",
"""*Label.* (1), (2) with marginals $\\frac13$, in the equality form with $x$ hard-coded as 1 on $M$ and $\\frac12$ off
$M$: **Lean** (`Tours.lean`:""")
s = rep(s, """*Novelty* (SCHOLAR T036): (1), (2) are **known**, Schalekamp–Williamson–van Zuylen
Theorem 3.2 and their §5 remark, word for word; ours are""",
"""*Novelty* (SCHOLAR T036, T046): the construction $F_N$ and the degree count (1) are **known**: they are
Schalekamp–Williamson–van Zuylen's Theorem 3.2, word for word, and their §5 remarks that only connectivity can fail;
(2) is their count read through Theorem 3. Ours are""")
s = rep(s, "satisfy (3a) and are neither triangle points, square points nor cycle-cut instances. (3b) is apparently new;",
"""satisfy (3a) and are neither triangle points, square points nor cycle-cut instances. The Petersen core, a vertex
with $N+5$ edges, and all its subdivisions are covered by Villa et al.'s computer-aided Theorem 5; the Heawood core
($N+7$) by their $n+8$ draft; the dodecahedron core ($N+10$) by neither. Theorem 6 (3a) is a proof by hand, at any
size. (3b) is apparently new;""")
s = rep(s, """square, and no square vertex satisfies (H3).""",
"""square, and no (non-integral) square vertex satisfies (H3).""")
s = rep(s, "*Label:* (a), (b), (c) proven (single reader, audit pending T041). Checked exactly:",
"""*Label:* (a), (b), (c) proven (second reader SKEPTIC, T042; for (a) he also recomputed, by integer enumeration on the
uncontracted necklace, the minimum cost of a tour under this cost vector for $r=3,4$, straight and twisted, costly
link in two positions: $6$ and $10$ against $c\\cdot x=5$ and $8$; `work/skeptic_T041_rigid.py`). Checked exactly:""")
s = rep(s, """The necklaces are
Boyd–Sebő's tight examples (SCHOLAR T036); the exact $\\rho_\\infty$ and the dual are ours.""",
"""The straight
necklace with every chain of $r$ edges is Boyd–Sebő's $r$-donut, for which they show
$\\mathrm{OPT}/\\mathrm{LP}\\ge\\frac{4r^2-2r+2}{3r^2+r}\\to\\frac43$ with a different cost; the value $\\frac{4r-6}{3r-4}$
in the long-chain limit and its dual are ours as far as two queries show (SCHOLAR T046).""")
s = rep(s, """**Two mechanisms.** $\\rho_\\infty\\to\\frac43$ along necklaces, which have no odd cut of chains at all. So $\\frac43$ is
reached by parity at a 3-cut (attained) and approached by connectivity around a long necklace (not attained).""",
"""**Two mechanisms.** $\\rho_\\infty(\\mathrm{Necklace}(r))\\ge\\frac{4r-6}{3r-4}\\to\\frac43$ (proven) on a family with no odd
cut of chains at all; equality, hence "not attained", is certified for $r\\le6$ and conjectured beyond. So $\\frac43$
is reached by parity at a 3-cut and, if the necklace law holds, approached but not attained by connectivity around a
long necklace. No theorem of this report gives even $\\le\\frac43$ on necklaces: they fail (3a) and (H3), and
four-thirds for square points is open.""")

# ------------------------------------------------------------------ section 3.3
s = rep(s, "(INTUITIONIST T039 §2.1; single reader, audit pending T041).",
        "(INTUITIONIST T039 §2.1; second reader SKEPTIC, T042).")
s = rep(s, "At a root inside a 1-chain, R($\\rho$) is equivalent to",
        "At a root inside a 1-chain of at least three edges, R($\\rho$) at the two extreme data is equivalent to")
s = rep(s, """path-LP ratio $\\frac1{2-\\rho}$ (Corollary PL: $\\frac32$ at $\\rho=\\frac43$). R($\\frac32$) holds at every chain root and
every $d$ (Corollary of Theorem 1; single reader).""",
"""path-LP ratio $\\frac1{2-\\rho}$ (Corollary PR, "path ratio": $\\frac32$ at $\\rho=\\frac43$). The path-LP ratio $\\frac32$
is itself an open conjecture; the best proven value is below $1.5284$ (Traub–Vygen, read by the SCHOLAR, T028). So
R($\\frac43$) contains two open conjectures, R($\\rho$) says something new about path TSP only for $\\rho<1.3457$, and
R($1.49$) gives $1.96$ there. R($\\frac32$) holds at every chain root and every $d$ (proven, two proofs: the corollary
of Theorem 1, T031, and T039 §2.1; both read by the SKEPTIC, T042).""")
s = rep(s, """(d) HT($\\frac32$) holds at every point and root: a tree law with marginals exactly $x|_{V-u}$ induces a tree on every
tight set, so Wolsey's tours are hierarchical (VISIONARY T030 §0; a two-line proof that I did not find in an audit
turn: single reader).""",
"""(d) HT($\\frac32$) holds at every point and root (VISIONARY T030 §0; proof displayed in the review round, T044;
**single reader**). *Proof.* $x|_{E(V-u)}$ lies in the spanning tree polytope of $V-u$; for tight $S\\not\\ni u$,
$x(E(S))=|S|-1$ and $|T\\cap E(S)|\\le|S|-1$, so every tree of a law with these marginals has $T[S]$ a spanning tree of
$S$. Add two root edges with marginals $x|_{\\delta(u)}$ and a join dominated by $\\frac x2$: $F\\supseteq T$, so $F[S]$
is connected. $\\square$""")
s = rep(s, """For a tight set $S$, laws on
hierarchical tours of $x/S$ and of $x/\\bar S$ (rooted at the contracted vertex) glue to a law on hierarchical tours
of $x$ iff""",
"""For a tight set $S\\not\\ni u$,
laws on tours of $x/S$ hierarchical w.r.t. $u$ and of $x/\\bar S$ hierarchical w.r.t. the contracted vertex glue to a
law on tours of $x$ hierarchical w.r.t. $u$ iff""")
s = rep(s, """all $\\ell_e\\ge3$, then $\\rho\\ge\\rho_\\infty(x,D)$ (two adjacent inner vertices form a tight set, so an inner edge is
never omitted). Hence HT-R($\\rho$) $\\Rightarrow\\rho_\\infty\\le\\rho$ on every core. *Label of (b):* proven (single reader,
audit pending T041).""",
"""all $\\ell_e\\ge3$, then $\\rho\\ge\\rho_\\infty(x,D)$; for a root inside a chain the same holds if all $\\ell_e\\ge5$. Hence
HT-R($\\rho$) $\\Rightarrow\\rho_\\infty\\le\\rho$ on every core.

*Proof of (b)* (SKEPTIC T042 §6). Reducing multiplicities $\\ge3$ by 2 keeps a hierarchical tour, so let them be
$\\le2$. A chain $e$ is a path $p_0,\\dots,p_{m+1}$ with edges $f_i=p_ip_{i+1}$, $m\\ge2$. For $1\\le i\\le m-1$ the set
$\\{p_i,p_{i+1}\\}$ is tight and avoids $u$, so $f_i\\in F$. Inner vertices have even degree, so $f_0,\\dots,f_m$ have
one parity. Odd: all 1. Even: $f_1,\\dots,f_{m-1}$ are 2 and $f_0,f_m\\in\\{0,2\\}$, not both 0 (the inner vertices would
be cut off). Let $\\bar F$ be the core multigraph with $e$ at 1, 2, 0 in the three cases and the other edges as in
$F$. Parities at core vertices agree (0 and 2 are both even); a walk of $F$ between core vertices passes a chain only
if all its edges are present, so $\\bar F$ is connected. And $\\mathrm{mult}_F(f_1)=\\mathrm{usage}_e(\\bar F)$, so
$\\mathbb E\\,\\mathrm{usage}_e(\\bar F)\\le\\rho$; the other rows are inherited. The law of $\\bar F$ is feasible for the LP
of $\\rho_\\infty$. For a root $p_j$ inside a chain with $m\\ge4$: some $f_i$ with $1\\le i\\le m-1$, $i\\notin\\{j-1,j\\}$ is
forced, the parity argument is unchanged, and at most one edge of the chain is omitted. $\\square$

*Label of (b):* proven (SKEPTIC T029, in full T042 §6; second reader VISIONARY, review round, both versions).""")
s = rep(s, "Its *classes* are the edge sets\n$E(S_j,S_{j+1})$.",
"""Its *classes* are the edge sets
$E(S_j,S_{j+1})$.

*Definitions* (VISIONARY, review round). *End classes* of $S$: $I_1^S=E(V\\setminus S,S_1)$,
$I_2^S=E(V\\setminus S,S_k)$. For a non-singleton child $C$ of $S$, $\\delta(C)$ is the union of two *outer classes*
$O_1,O_2$ (classes or end classes of $S$) and also of $I_1^C,I_2^C$; $t_C=x(O_1\\cap I_1^C)$. *Root classes*: the end
classes of $V-u$. $S$ is *vertex-free* if it has no singleton child and $S\\ne V-u$. **(Max)**: $x$ is half-integral
and $t_C=\\frac12$ for every non-singleton $C\\ne V-u$, i.e. each of the four cells $O_i\\cap I_j^C$ is one half-edge.
Under (Max), $\\psi_C:O_1\\to O_2$ sends a half-edge to the half-edge of $O_2$ in the other end class of $C$;
$\\Psi_S=\\psi_{S_k}\\circ\\dots\\circ\\psi_{S_1}:I_1^S\\to I_2^S$; $\\chi_S:I_1^S\\to I_2^S$ sends $a$ to the half-edge in the
other outer class of $S$; the *holonomy* is $h_S=0$ if $\\Psi_S=\\chi_S$, else $1$.
""")
s = rep(s, """*Label:* proven (second reader SKEPTIC, T035; Lemma Fr also INTUITIONIST, T039 §5, who notes that the hypothesis
"enters through one edge of each outer class" can be dropped). Without (Max)""",
"""*Label:* (N1)–(N3), Lemma AF, Theorem HC, Lemma Fr: proven (second reader SKEPTIC, T035; Lemma Fr also INTUITIONIST,
T039 §5, who notes that the hypothesis "enters through one edge of each outer class" can be dropped). Theorem HC₀,
"if": proven (VISIONARY; sketched T030 §3, written out in the review round, T044 §E, reproduced below; re-derived
in outline by the SKEPTIC under (Max), T035; **not yet read line by line**: T042 §7.3). "Only if": SKEPTIC T035 with
Lemma Fr. Without (Max)""")
s = rep(s, """723 of the 1,740 cores are cyclic at no root
and the theorem says nothing about them.""",
"""723 of the 1,740 cores are cyclic at no root
and the theorem says nothing about them.

*Proof of HC₀, "if"* (VISIONARY T044 §E; single reader). Let $h_S=0$ at every vertex-free $S$. Build $F$ top down,
giving every non-singleton $S\\in L$ a pair $(a,b)\\in I_1^S\\times I_2^S$ and choosing one edge $e_j$ in the $j$-th
class of $S$ ($e_0=a$, $e_k=b$). *Invariant:* $a$ and $b$ have law $x$ restricted to their end class, and if
$S\\ne V-u$ they lie in different outer classes, i.e. $b=\\chi_S(a)$. For $S=V-u$: draw $e_0\\sim x|_{I_1}$ and go
forward; at a non-singleton child $e_j=\\psi_{S_j}(e_{j-1})$, at a singleton child $e_j$ is drawn from $x$ on its
class. For $S$ with a singleton child $S_i$: forward from $a$ up to $S_i$, backward from $b$ down to $S_i$, by the
same rule (Lemma AF). For $S$ vertex-free: $e_j=\\psi_{S_j}(e_{j-1})$ for $j<k$; the last child needs
$b=\\psi_{S_k}(e_{k-1})=\\Psi_S(a)$, and $b=\\chi_S(a)$ by the invariant: this is $h_S=0$. Every non-singleton child
receives $(e_{j-1},e_j)$ in different outer classes (consecutive classes of $S$) and in different end classes
(definition of $\\psi$), and the one in $I_1^{S_j}$ is uniform on it because $e_{j-1}$ is uniform on its class: the
invariant passes down. Marginals: $\\psi$ is a bijection between two-element cells, so a uniform edge is sent to a
uniform edge, and free draws are from $x$; hence $\\Pr[e=g]=x_g$ for every edge of every class and root class. Each
vertex is a singleton child somewhere and receives exactly $e_{j-1},e_j$; $u$ receives two edges. $F$ is even,
2-regular, meets $\\delta(u)$ and every class, so by (N1) it is one Hamiltonian cycle, crossing every $S\\in L$ twice,
and $\\mathbb E\\chi^F=x$. $\\square$""")
s = rep(s, "the holonomy bit is **known**, it is\nJin–Klein–Williamson's straight/twisted type.",
"""the holonomy bit is **known**, it is
Jin–Klein–Williamson's straight/twisted type (the dictionary, $h_S=0$ iff $S$ is straight with $k$ odd or twisted
with $k$ even, is *believed*; it was not checked against their figures).""")
s = rep(s, "set and is the average of two Hamiltonian cycles ($h=0$); the prism's has $h=1$.",
"""set and is the average of two Hamiltonian cycles ($h=0$); the prism's cycle of rung beads $\\{b,b',c,c'\\}$ has $h=1$
(the prism has no squares).""")

# ------------------------------------------------------------------ section 3.4
s = rep(s, "it suffices that one side has a law in which its junction is\nfree.",
        "it suffices that both sides have laws at $\\frac43$ and in one of them the junction is free.")
s = rep(s, "*Label:* proven (single reader, audit pending T041). The earlier rigid-cut gluing",
"""*Label:* proven (second reader SKEPTIC, T042: G3, D (a)–(c), C3, and D$_H$ under (H$_A$), whose five cases
$T\\subseteq S$, $T\\subseteq\\bar S$, $T\\supseteq S$, bundle, co-bundle are complete by C3). The earlier rigid-cut gluing""")
s = rep(s, """Whether the second half
of (H$_A$) is necessary is open. Novelty: not searched (the SCHOLAR was asked at T037; ancestors are Haddadan–Newman's
3-cut gluing and Cornuéjols–Naddef–Pulleyblank, the latter recalled only).""",
"""The second half
of (H$_A$) is sufficient and pathwise not necessary: the exact condition at a co-bundle is that $e_j,e_k$ join the
components of $F_A[S\\setminus A_i]$ and $F_B[\\bar S\\setminus B_i']$ into one (SKEPTIC T042); it has no one-number form
like $\\alpha_i+\\beta_i\\le1$. Novelty (SCHOLAR, review round): apparently new, weak-moderate search; Haddadan–Newman
§1.3 describe the three-pattern gluing of Hamiltonian cycles (Cornuéjols–Naddef–Pulleyblank, second-hand) and say
that no such reduction is known for tours.""")
s = rep(s, """accepts a boundary law $\\nu$ at ratio $\\rho$ iff
$\\nu(\\text{states even on a class of }g)\\le\\rho-1$""",
"""accepts a boundary law $\\nu$ at ratio $\\rho$ iff $\\nu(\\emptyset)=0$,
$\\nu(\\text{states even on a class of }g)\\le\\rho-1$""")
s = rep(s, "$\\square$ *Label:* proven (single reader, audit pending T041).\nChecked (float LP,",
"""$\\square$ *Label:* proven (second reader SKEPTIC, T042), as a lower bound; the "iff"
for the triangle needs $\\nu(\\emptyset)=0$ (the root must be attached). Checked (float LP,""")
s = rep(s, """the least ratio is $2.000000$ (that states supported on the
root pair are impossible was proven in T021).""",
"""the least ratio is $2.000000$. The lower bound 2 has a
proof: the outer piece "triangle with the pair $P$ to the root" has no hierarchical tour whose state at the port is
supported in $P$ (the port vertex must be joined to the third vertex); if this holds for all six pairs every state
has at least three distinct half-edges, hence at least four crossings, and $4\\le\\sum_h\\mathbb E\\,m_h\\le2\\rho$
(VISIONARY, review round; **single reader**; the draft cited T021 for it, which does not contain the statement).""")

# ------------------------------------------------------------------ section 3.5
s = rep(s, "1. *Lemma U* (INTUITIONIST T012; audit T013, T029; **Lean** `LemmaU.lean`).",
        "1. *Lemma U* (INTUITIONIST T012; audit T018, T029; **Lean** `LemmaU.lean`).")
s = rep(s, "each non-bridge with probability exactly $\\frac12$; the expected hit of a 4-cut follows.",
"""each non-bridge with probability exactly $\\frac12$; the expected hit of a 4-cut follows. *Ceiling* (T012
   Corollary 2; second reader SKEPTIC, T018): for every law on spanning trees of $G=2x$ followed by a uniform element
   of the cycle space of the cotree, some vertex star is hit with probability $\\le\\frac12+\\frac1{2n}$, because
   $\\sum_vt_v=2n-2$ for every tree. An unbiased repair inside $2x$ gives $\\frac32$ and nothing more.""")
s = rep(s, """a static scheme (one join vector for all trees)
   that succeeds has $\\tau+y=w$ on every edge and $y(\\delta(v))=1$ at every vertex: no slack anywhere.""",
"""a static scheme at $\\frac32$ (tree marginals $\\tau$,
   one vector $y$ for all trees with $y(\\delta(S))\\ge1$ on all cuts, $\\tau+y\\le w=\\frac32(x-d)$) that succeeds has
   $\\tau+y=w$ on every edge and $y(\\delta(v))=1$ at every vertex: no slack anywhere. At general $\\rho$ the same count
   shows that a static scheme cannot go below $\\frac32$: at mass $\\mu=2-\\frac2\\rho$ it needs
   $\\rho(n-\\mu)=w(E)\\ge\\tau(E)+y(E)\\ge(n-1)+\\frac n2$, that is $\\rho(n-2)\\ge\\frac32(n-2)$ (INTUITIONIST, review
   round; **single reader**, not audited).""")
s = rep(s, """is within $\\rho$ of the LP for every cost for
   which $x$ is optimal. With the minimax remark of T034 §3 (for fixed $x$ the best $x$-only law equals the best
   cost-aware algorithm; single reader) this says that looking at the cost cannot change the number at a given $x$.""",
"""is within $\\rho$ of the LP for every metric
   cost for which $x$ is optimal. With the minimax remark of T034 §3 (for fixed $x$ the best $x$-only law equals the
   best cost-aware rule; **single reader**) this says that looking at the cost cannot improve the worst-case ratio
   **against the subtour bound** at a given $x$. The remark is von Neumann's minimax for the finite set of tours of
   $\\mathrm{supp}(x)$ against the polytope of normalised costs for which $x$ is optimal, that is, Proposition X read
   as a game. It says nothing about polynomial time, and nothing about guarantees measured against OPT (narrowed by
   its author, T045).""")
s = rep(s, """iff
   no vertex set has a boundary of an odd number of 1-edges; ladder envelopes satisfy all of them and still tend to
   $\\frac43$.""",
"""iff
   no vertex set has a boundary in $\\mathrm{supp}(x)$ that consists only of 1-edges, odd in number; ladder envelopes
   satisfy all of them and still tend to $\\frac43$ (a supremum, not attained: $\\frac{4(L-1)-2}{3(L-1)}$).""")
s = rep(s, "count (given Xuong's theorem, recalled).",
        "count (given Xuong's theorem; statement read in Kotrbčík–Škoviera 1501.07460, the original not opened).")
s = rep(s, """7. *Lemma TC* (INTUITIONIST T008): the cut count of the max-entropy tree on a tight set is $1+$ a Poisson-binomial
   variable. Standard (KKO); proven by its author modulo standard strongly-Rayleigh facts, **not audited and not in the
   T041 list**.""",
"""7. *Lemma TC* (INTUITIONIST T008, there Lemma B; second reader SKEPTIC, T013 §4). For a strongly Rayleigh tree law
   with marginals exactly $x$ off a root edge and a tight $S$ that does not separate the ends of the root edge,
   $|T\\cap\\delta(S)|$ is $1$ plus a Poisson-binomial variable of mean 1, so
   $\\Pr[S\\text{ odd}]\\le\\frac12(1+e^{-2})$. In the convention $(1-\\frac1n)x$ the mean is $1-\\frac2n$ and the bound is
   $\\frac12(1+e^{-2+4/n})$ ($K_5$, uniform trees: $\\frac{76}{125}$). Standard (KKO). **Not proven:** the sentence of
   T008 "an add-only correction never beats $1.2838$"; it is a floor only where the dual weight sits on such cuts
   (SKEPTIC T013).""")
s = rep(s, "**Consequences of Theorem 2 (INTUITIONIST T039; single reader, audit pending T041).**",
        "**Consequences of Theorem 2 (INTUITIONIST T039; second reader SKEPTIC, T042, who set the scope of (ii)).**")
s = rep(s, """(ii) If an edge $f=uv$ is removed entirely, $x_f=\\theta$, then
$\\rho\\ge1+\\Pr[\\deg_T(v)\\text{ odd}]/(2-\\theta)$; so $\\frac32$ needs $\\Pr[\\deg_T(v)\\text{ odd}]\\le1-\\frac\\theta2$, possible
only for $\\theta\\le\\frac23$.""",
"""(ii) *For laws whose tree part has marginals exactly $z^0$* (a bound on this method, not on
R($\\rho$); scope set by the SKEPTIC, T042): if $f=uv$ is removed entirely, $x_f=\\theta$, then
$\\rho\\ge1+\\Pr[\\deg_T(v)\\text{ odd}]/(2-\\theta)$; $\\frac32$ needs $\\Pr[\\deg_T(v)\\text{ odd}]\\le1-\\frac\\theta2$ while the
marginals force $\\Pr[\\deg_T(v)=1]\\ge\\theta$: compatible only for $\\theta\\le\\frac23$. For an arbitrary law the statement
is $\\Pr[\\deg_T(v)\\text{ odd}]\\le\\rho(2-\\theta)-\\mathbb E\\deg_T(v)$, which gives no bound on $\\rho$ (it says
$\\theta\\le\\mu$; INTUITIONIST, review round, single reader); at $\\theta=\\mu$ every tour has degree exactly 2 at $v$.""")
s = rep(s, "(iii) *Proposition SO*: splitting the far end $v$ off (Lovász, recalled)",
        "(iii) *Proposition SO* (sound given Lovász's splitting-off lemma, which neither the author nor the auditor\nopened): splitting the far end $v$ off")
s = rep(s, "$\\frac23$ is at once the root mass, the parity threshold and the degree budget of the far end;",
        "$\\frac23$ is at once the root mass, the parity threshold (for tree marginals $z^0$) and the degree budget of the far\nend;")
s = rep(s, """gives ratio
$2-\\frac43\\pi$ with tours inside $G=2x$; $\\pi>\\frac38$ would beat $\\frac32$.""",
"""gives,
**for half-integral $x$ only**, ratio $2-\\frac43\\pi$ with tours inside $G=2x$. $\\pi>\\frac38$ would give a ratio below
$\\frac32$ on half-integral points, where $1.4978$ is already published: NB would improve the published half-integral
ratio only for $\\pi>0.3767$ and reach $1.49$ there only for $\\pi\\ge0.3825$. It gives nothing for general metrics (for
a point of denominator $q>2$ the same count gives $q(1-\\frac23\\pi)$, which is useless).""")
s = rep(s, """(*Theorem T.*) On the doubled-subdivided truncation $G_\\Gamma$ of a bridgeless cubic graph on $m$ vertices
($n=\\frac92m$) every cotree has at least $\\frac m2-1$ bridges, so $\\pi^*(G_\\Gamma)\\le\\frac49+\\frac1n$: the edge form
certifies at best $2-\\frac43\\cdot\\frac49=\\frac{38}{27}\\approx1.407$.""",
"""(*Theorem T.*) On the doubled-subdivided truncation $G_\\Gamma$ of a connected bridgeless cubic multigraph $\\Gamma$ on
$m$ vertices ($n=\\frac92m$) every cotree has at least $\\frac m2-1$ bridges, so $\\pi^*(G_\\Gamma)\\le\\frac49+\\frac1n$.
$\\frac12G_\\Gamma$ is a subtour point for every such $\\Gamma$ (SKEPTIC T042 §2; second reader HERETIC, review round),
so the family is infinite and the edge form certifies nothing better than
$2-\\frac43\\cdot\\frac49=\\frac{38}{27}\\approx1.407$ in the limit. The number $\\frac m2-1$ is the decay number of
$\\Gamma$ and the Betti deficiency of its truncation (Bouchet; Škoviera 1992, read in the review round).""")
s = rep(s, """*Label:* proven (single reader, audit pending T041); Theorem T's delicate step is the collision count (T034 §2a).
Checked exactly: Lemma N on 9,959 trees of 13 graphs (value in $\\{\\frac23,\\frac45,1\\}$);""",
"""*Label:* proven (second reader SKEPTIC, T042, the collision count of Theorem T included: T034 §2a). Checked
exactly: Lemma N on 9,959 trees in 13 runs (the octahedron was drawn twice, so at most 12 graphs and 9,575 distinct
trees; at most 1,500 trees sampled per graph; on 1,885 trees, of $K_{3,3}$, Petersen and the cube, the cotree has no
non-bridge and the statement is empty; value in $\\{\\frac23,\\frac45,1\\}$). Trees attaining the bridge bound of
Theorem T were found for $m=6,8,10,16$; for the dodecahedron the search found 12 against the bound 9 and did not
converge (`work/heretic_T034_truncbridges.py`, `.out`; random trees and hill-climbing, not exhaustive). Further:""")
s = rep(s, """**One sentence.** Independence gives exactly $\\frac32$: with the product tree of (N3), "even for $g$" has probability
exactly $\\frac12$ at a 4-port (VISIONARY T030, T037; stated there without a separate audit, single reader), and $1.49$
asks for a correlation of $0.01$ in every piece, in a direction fixed by the root.""",
"""**One sentence.** An unbiased choice gives exactly $\\frac32$. *Audited form:* Lemma U and its ceiling (Theorem 13,
item 1), in the removal form of §2, where the hit probability of a tight cut is $\\frac12$ and $1.49$ is the statement
H($0.51$): hit every tight 4-cut with probability $0.51$. *Hierarchical form* (VISIONARY T030, T037; displayed in the
review round; **believed**: read by no second member, not audited in T042): at a port of four half-edges with outer
classes $O_1,O_2$ and an inner triangle whose pairing $g$ is transversal to them, the product tree of (N3) enters
through independent uniform $e_1\\in O_1$, $e_2\\in O_2$; the pair is even for $g$ iff both end at the same inner
vertex, probability $\\frac12$; by Theorem 12 the inner 1-edge then has mean multiplicity $1+\\frac12$. This is a
computation in the model "boundary state = the tree's pair", for half-integral 4-cuts of a cyclic hierarchy. The
sentence "$1.49$ asks for a correlation of $0.01$ in every piece, in a direction fixed by the root" is a reading of
it, not a theorem, and it does not measure the distance to the target (§1).""")

if fails:
    print("FAILED ANCHORS:")
    for n, o in fails:
        print("  matches=%d  %r" % (n, o))
    sys.exit(1)

out = A + sec2 + B + s + C
out = re.sub(r"\n{3,}", "\n\n", out)
pathlib.Path("council/sessions/20261211-tsp/writeup.md").write_text(out)
print("written", len(out), "bytes,", out.count("\n"), "lines")
for bad in ["audit pending", "Corollary PL", "145,000 root", "22,707", "29,361", "six cores", "twenty years",
            "36 zeros", "PL($\\rho$) $\\Rightarrow$"]:
    print("%-28s %d" % (bad, out.count(bad)))

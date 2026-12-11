# SKEPTIC T049: direct precision edits of writeup.md (NOT the assemble script).  Every old string must occur exactly
# once; the script refuses to write otherwise.  Run once.  A copy of the file before the edits is kept in
# work/skeptic_T049_writeup_before.md.
import sys, shutil
P='/home/user/Ouroboros/council/sessions/20261211-tsp/writeup.md'
s=open(P,encoding='utf-8').read()
E=[]
def ed(name,old,new): E.append((name,old,new))

ed('E1 header',
"The SKEPTIC reads this version last.*",
"The SKEPTIC read this version last (T049) and applied the precision fixes listed in that turn.*")

ed('E2 legend',
'''in the named turn. "Review round" means the turns T043–T047 named above;*''',
'''in the named turn. "Review round" means the turns T043–T047 named above; T049 is the SKEPTIC's last reading;*''')

ed('E3 story unbiased',
"an unbiased random repair lands on $\\frac32$ again (up to a term that vanishes on large maps).",
"an unbiased random repair cannot do better than $\\frac32$ either (up to a term that vanishes on large maps).")

ed('E4 story computation',
"$\\frac32$ (a short computation by one member, not read by a second). In the one local configuration",
"$\\frac32$ (a short computation in one model, read by a second member only in the last turn). In the one local configuration")

ed('E5 delivered',
'''towards item 2, bounds of $\\frac43$ at particular families of half-integral LP solutions (§3.2), of which only the
large members of one family (Theorem 6 (3a) on cores with more than $N+8$ edges, for example the dodecahedron
cores) lie outside the class results the SCHOLAR has read; the smaller ones are inside the computer-aided theorem
of Villa et al. (§8).''',
'''towards item 2, bounds of $\\frac43$ at particular families of half-integral LP solutions (§3.2), of which only the
members with more than $N+8$ edges lie outside the class results the SCHOLAR has read (Theorem 6 (3a), for example
the dodecahedron cores; and the square cores of Theorem 6 (3b), a class that contains no vertex of the subtour
polytope); the smaller ones are inside the computer-aided theorem of Villa et al., up to $N+6$ edges in its
refereed form and up to $N+8$ in an unrefereed draft (§8).''')

ed('E6 row 8',
"HT($\\frac32$): proven (single reader) |",
"HT($\\frac32$): proven (second reader SKEPTIC, T049) |")

ed('E7 row 10',
'''proven (second reader SKEPTIC, T035), except HC₀ "if": proof written out in the review round, **not yet read line by line** |''',
'''proven (second reader SKEPTIC, T035); HC₀ "if": proof written out in the review round (T044 §E), second reader SKEPTIC, T049 |''')

ed('E8 thm 8d',
'''(d) HT($\\frac32$) holds at every point and root (VISIONARY T030 §0; proof displayed in the review round, T044;
**single reader**). *Proof.*''',
'''(d) HT($\\frac32$) holds at every point and root (VISIONARY T030 §0; proof displayed in the review round, T044;
second reader SKEPTIC, T049). *Proof.*''')

ed('E9 thm 10 label',
"in outline by the SKEPTIC under (Max), T035; **not yet read line by line**: T042 §7.3). \"Only if\": SKEPTIC T035 with",
"in outline by the SKEPTIC under (Max), T035; read line by line by the SKEPTIC in T049: sound). \"Only if\": SKEPTIC T035 with")

ed('E10 HC0 proof head',
'''*Proof of HC₀, "if"* (VISIONARY T044 §E; single reader).''',
'''*Proof of HC₀, "if"* (VISIONARY T044 §E; second reader SKEPTIC, T049).''')

ed('E11 necklace bound',
"whatever the holonomy; this grows with $r$ (proven, single reader).",
"whatever the holonomy; this grows with $r$ (proven; second reader SKEPTIC, T049, for a ring of $r$ squares).")

ed('E12 thm 12 lower bound 2',
"(VISIONARY, review round; **single reader**; the draft cited T021 for it, which does not contain the statement).",
"(VISIONARY, review round; second reader SKEPTIC, T049; the draft cited T021 for it, which does not contain the statement).")

ed('E13 lemma U ceiling',
"$\\sum_vt_v=2n-2$ for every tree. An unbiased repair inside $2x$ gives $\\frac32$ and nothing more.",
"$\\sum_vt_v=2n-2$ for every tree. So an unbiased repair inside $2x$ certifies nothing below $\\frac32-\\frac1{2n}$\n   (and it can be worse: Conjecture Q is false, §5 item 2).")

ed('E14 static count',
'''(INTUITIONIST, review
   round; **single reader**, not audited).''',
'''(INTUITIONIST, review
   round; second reader SKEPTIC, T049).''')

ed('E15 minimax',
"best cost-aware rule; **single reader**) this says",
"best cost-aware rule; second reader SKEPTIC, T049) this says")

ed('E16 unscoped',
"$\\theta\\le\\mu$; INTUITIONIST, review round, single reader); at $\\theta=\\mu$",
"$\\theta\\le\\mu$; INTUITIONIST, review round; second reader SKEPTIC, T049); at $\\theta=\\mu$")

ed('E17 38/27',
"$2-\\frac43\\cdot\\frac49=\\frac{38}{27}\\approx1.407$ in the limit. The number",
"$2-\\frac43\\cdot\\frac49=\\frac{38}{27}\\approx1.407$ in the limit (on $G_\\Gamma$ with $n$ vertices: nothing better than\n$\\frac{38}{27}-\\frac4{3n}$). The number")

ed('E18 one sentence a',
"**One sentence.** An unbiased choice gives exactly $\\frac32$. *Audited form:*",
"**One sentence.** An unbiased choice gives $\\frac32$ and no better. *Audited form:*")

ed('E19 one sentence b',
"review round; **believed**: read by no second member, not audited in T042): at a port",
"review round; the computation was read by the SKEPTIC in T049 and is correct in the model stated below; the reading\ndrawn from it is **believed**): at a port")

ed('E20 PL*(2) row',
"PL$^*$(2) holds (tree doubling; VISIONARY, review round, single reader). **PL$^*$ is known at no $\\rho<2$.**",
"PL$^*$(2) holds (tree doubling; VISIONARY, review round; second reader SKEPTIC, T049). **PL$^*$ is known at no $\\rho<2$.**")

ed('E21 sec5 item 5',
"by the VISIONARY written in the review round (single reader; stated after Theorem 12).",
"by the VISIONARY written in the review round (second reader SKEPTIC, T049; stated after Theorem 12).")

ed('E22 lean 26',
"each of the 26 theorems named on the command lines depends on",
"each of the 26 theorems named on the command lines (the table lists 28: `even_cut` and `matchTour_deg` were not on\nthose command lines; the SKEPTIC ran them at T049, same verdict, same axioms) depends on")

ed('E23 VVBM software',
'''Theorem 5: gap $\\le\\frac43$ at all vertices with at most $n+6$ support edges ($n+8$ in the
draft; computer-aided, C++ and Gurobi; no discussion of floating-point error found, their code not read).''',
'''Theorem 5: gap $\\le\\frac43$ at all vertices with at most $n+6$ support edges ($n+8$ in the
draft; computer-aided: Python and Gurobi in the conference version, C++ and Gurobi in the draft; what the runs
bound is $\\mathrm{Gap}^+$, which is what the next sentences use; no discussion of floating-point error found,
their code not read; the SKEPTIC re-read the definitions, Lemma 3, Theorems 4 and 5 and both tables at T049).''')

ed('E24 convexity',
"*Convexity remark* (SCHOLAR T046; proven, two lines, single reader):",
"*Convexity remark* (SCHOLAR T046; proven, two lines; second reader SKEPTIC, T049):")

ed('E25 N<=16',
'''**Hence, given their computer-aided theorem, $\\rho_\\infty\\le\\frac43$ on every cubic core with $N\\le16$
($N\\le10$ from the refereed version as printed, $N\\le12$ with the draft's repair) and on every CHP class with
$n\\le11$ ($n\\le9$): that is every one of the 3,493 cores of Conjecture 3P's evidence row.**''',
'''**Hence, given their computer-aided theorem in the $n+8$ form of the draft (an unrefereed preprint), $\\rho_\\infty\\le\\frac43$ on every cubic core with $N\\le16$
(from the refereed $n+6$ statement: $N\\le12$, of which $N\\le10$ is safe as printed and $N=12$ needs the draft's
repair) and on every CHP class with $n\\le11$ (from $n+6$: $n\\le9$; as printed: $n\\le8$): that is every one of the
3,493 cores of Conjecture 3P's evidence row; the cores $C+2M$ and $F+2M$ with $N=14$ and the CHP classes with
$n=10$ and more than $n+6$ edges need the draft.**''')

ed('E26 known row',
"| **known**, computer-aided | Villa et al., Theorem 5 ($n+6$), draft Theorem 6.1 ($n+8$), with the convexity remark for non-vertices (SCHOLAR, single reader) |",
"| **known** up to $N+6$ edges (refereed; computer-aided, floating-point LP), claimed up to $N+8$ (unrefereed draft) | Villa et al., Theorem 5 ($n+6$), draft Theorem 6.1 ($n+8$), with the convexity remark for non-vertices (SCHOLAR; second reader SKEPTIC, T049) |")

ed('E27 list head',
'''**Still single-reader after T042 and the review round** (T042 §7, updated). No statement labelled "second reader" in
§3 depends on an item of this list, except where the text says so.''',
'''**Still single-reader after T042 and the review round** (T042 §7, updated; **updated again by the SKEPTIC's last
reading, T049**: items 1, 2, 4, 5 and the bound of item 3 were read line by line and found sound, and the computation
of item 6 was read; they are kept in the list, marked, so that the history stays visible. What is single-reader after
T049: the float conjectures of item 3, the reading of item 6, items 7, 8, 9). No statement labelled "second reader" in
§3 depends on an item of this list, except where the text says so.''')

ed('E28 item 1',
"(T035); 13,850 exact pairs support it. No line-by-line second reading.",
"(T035); 13,850 exact pairs support it. **Read line by line by the SKEPTIC, T049: sound** (the invariant, the\n   marginals, and the use of $h_S=0$ at the last child of a vertex-free set were re-derived).")

ed('E29 item 2',
"two-line proof displayed in §3.3; its author only.",
"two-line proof displayed in §3.3. **Read by the SKEPTIC, T049: sound.**")

ed('E30 item 3',
'''(INTUITIONIST T039 §5; §3.3). The
   conjectures TF and RE are float only (448 data).''',
'''(INTUITIONIST T039 §5; §3.3). **Read by the SKEPTIC,
   T049: sound for a ring of $r$ squares** (two squares used through their rung pairs would cut the ring into two
   cycles). The conjectures TF and RE are float only (448 data).''')

ed('E31 item 4',
"4. *The minimax remark* (HERETIC T034 §3; Theorem 13 item 4), narrowed by its author in the review round.",
"4. *The minimax remark* (HERETIC T034 §3; Theorem 13 item 4), narrowed by its author in the review round. **Read by\n   the SKEPTIC, T049: sound** (a finite set of tours against a compact convex set of normalised costs).")

ed('E32 item 5',
"5. *Written in the review round, each by its author, each a few lines, none read by a second member:* PL$^*$(2), the",
"5. *Written in the review round, each by its author, each a few lines; all read by the SKEPTIC in T049 and found\n   sound (PL$^*$(2) for pieces with at least three vertices):* PL$^*$(2), the")

ed('E33 item 6',
'''(§3.5, "One sentence"): **believed**;
   the audited statement is Lemma U with its ceiling.''',
'''(§3.5, "One sentence"): the computation
   at the port was read by the SKEPTIC, T049, and is correct in its model (boundary state = the tree's pair); the
   reading "a correlation of $0.01$ in every piece" stays **believed**; the audited statement is Lemma U with its
   ceiling.''')

ed('E34 piece def',
"A *piece* $(P,r)$ is a subtour point with a root\n$r$ and no tight set avoiding $r$ other than singletons and $V-r$.",
"A *piece* $(P,r)$ is a subtour point on at least\nthree vertices with a root $r$ and no tight set avoiding $r$ other than singletons and $V-r$.")

ed('E35 PL*(2) sec9',
"this is R(2) (VISIONARY, review\nround, single reader). For every $\\rho<2$,",
"this is R(2) (VISIONARY, review\nround; second reader SKEPTIC, T049: every $v\\ne r$ has a tree edge off $E(v,r)$ because $|P-r|\\ge2$). For every $\\rho<2$,")

ed('E36 unique pair law',
"so (A2) holds there (VISIONARY, review round, single reader); at $1.49$ it has",
"so (A2) holds there (VISIONARY, review round; second reader SKEPTIC, T049); at $1.49$ it has")

bad=[(n,s.count(o)) for n,o,_ in E if s.count(o)!=1]
if bad:
    print('REFUSED, not exactly once:',bad); sys.exit(1)
shutil.copy(P,'/home/user/Ouroboros/council/sessions/20261211-tsp/work/skeptic_T049_writeup_before.md')
for n,o,nw in E:
    assert s.count(o)==1,n
    s=s.replace(o,nw)
open(P,'w',encoding='utf-8').write(s)
print('applied',len(E),'edits')

# ADDENDUM (not executed by this script; applied by hand in the same turn, each old string matched exactly once):
#  E37 (par. 10, SKEPTIC line): "the independent recomputation of the rigid cores (T042)."
#       -> "the independent recomputation of the rigid cores (T042); the last reading, with the second readings of
#           Theorem HC0 "if", HT(3/2) and the short proofs of the review round (T049)."
#  E38 (par. 10, Notebook line): "V-112 to V-134 (V-131 to V-133 by the SKEPTIC at T042; V-134: the statements of"
#       -> "V-112 to V-135 (V-131 to V-133 by the SKEPTIC at T042; V-135: the second readings of T049; V-134: the
#           statements of"
# DO NOT RE-RUN: the old strings no longer occur and the script will refuse.

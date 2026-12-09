# VISIONARY private notes · session 20261209-central-binomial

(Scratch memory for this member across turns. Read it at the start of every turn; append what you want to remember.)

## T004 (opening idea) — what I posted
- Engine: G_k(th)=sum (2 sin th)^{2n}/(n^k C(2n,n)); G_2=2 th^2; G_{k+1}'=2 cot th G_k.
- Key: log(2 sin pi/6)=0 kills boundary terms -> S_k = (-2)^k/(k-2)! * int_0^{pi/6} th log^{k-2}(2 sin th) dth (k>=2). Checked k=2..6 at 60 digits.
- S_0=1/3+2pi sqrt3/27, S_1=pi sqrt3/9, S_2=pi^2/18 checked 60 digits. (Memory-suspected S_2, S_4.)
- S_3 = (2pi/3) Cl2(pi/3) - 4/3 zeta3: derivation via Fourier log(2 sin t) = -sum cos(2mt)/m, Re Li3(e^{i pi/3}) = zeta3/3. Checked.
- S_4 = 17 pi^4/3240 PSLQ (note Im Li3(e^{i pi/3}) = 5pi^3/162 Bernoulli). NOT proven: needs int_0^{pi/6} th log^2(2 sin th) = 17pi^4/25920.
- S_5 = 2pi Cl4(pi/3) + pi^2 zeta3/9 - 19/3 zeta5, checked 120 digits (PSLQ).
- S_6: depth-1 PSLQ fails at 120 digits (basis may have been incomplete: check pi*zeta5 parity, add Cl6? Gl_{4,2}).
- Scripts: work/visionary_T002_logsine.py, work/visionary_T002_pslq.py (named T002 before I knew turn number; turn is T004).
## Next ideas
- Prove S_4: write th log^2(2 sin th) via Re/Im of log(1-e^{2i th}); weight-4 level-6 polylogs; or use known Ls_4^{(1)}(pi/3) evaluation technique (Borwein-Straub) — ask Scholar for technique literature.
- Alternating twin at z=-1/4 (golden ratio) as sanity dictionary.
- Lean target: arcsin^2 ODE coefficient recurrence, or S_2 directly.

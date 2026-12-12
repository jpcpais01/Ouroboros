# T016 (Heretic, task B2): the upper bound for $T_{\rm MRCA}$ in the haplodiploid pedigree, all fixed $r$

*Self-contained paper proof, session `20261212-bees-ii`. Scripts: `work/heretic_T016_checks.py` (+`.out`), `work/heretic_T016_decomp.py` (+`.out`). Nothing here is in Lean and nothing is committed.*
Labels: **R** = proof written in full below; **R\*** = proof written, relies on a textbook inequality or a routine computation whose constants I did not carry out; **S** = sketch, all ingredients named, one computation not written; **C** = checked numerically; **H** = heuristic/believed.

---

## 0. Result, and exactly how much of it is closed

**Setting.** $N$ females, $M=rN$ males ($r>0$ fixed, $rN\in\mathbb N$). Generations $0,1,\dots,L$, generation $0$ oldest. A daughter picks (mother, father) uniformly in (females of the previous generation) $\times$ (males of the previous generation), a son picks a mother, everything independent (this is exactly `Layer`/`Ped` of `Pedigree.lean`). $\varphi=(1+\sqrt5)/2$. $T_{\rm MRCA}\le L$ iff some individual of generation $0$ is an ancestor of everyone in generation $L$ (monotone in $L$ by M1).

**Theorem U (upper window).** For every fixed $r>0$ there is $C=C(r)$ with
$$P\big(T_{\rm MRCA}>\log_\varphi N+\log_\varphi\ln N+C\big)\ \longrightarrow\ 0\qquad(N\to\infty).$$
Together with Theorem L (Lean, `Lower.lean`: $P(T_{\rm MRCA}\le t)\le(N+M)e^{1-\min(N,\varphi M)\varphi^{-t-1}}$) this brackets $T_{\rm MRCA}$ in a window of width $2\log_\varphi\ln N+O(1)$ and gives $T_{\rm MRCA}/\ln N\to1/\ln\varphi$ in probability for every $r$, i.e. **$c_1=1/\ln\varphi$** in the sense of Chang 1999 Theorem 1.

**What is rigorous and what is not (short form; ledger in section 8).**
* Everything from "a founder has $X\ge b$ descendants-weight" onward (Phases II, end game) is **R/R\***, with failure probabilities $N^{-A}$ except the end game ($O(\ln^2N/N)$).
* Phase I (reaching $X\ge b$ with probability $\ge c_1>0$) is **R\***: a two-type version of Chang's Lemma 3 (likelihood-ratio bound, computed below) plus an $L^2$-martingale argument for $P(W>0)>0$.
* Phase III (boosting with $K=\Theta(\ln N)$ candidates **in the same generation**, sharp window) is **R\*** but is *new and un-audited*: it needs a conditional-domination lemma (section 4) in place of Chang's sequential trials. **If that lemma is rejected, a fully rigorous fallback remains**: with sequential trials (Chang's trick) one gets, for every $\omega_N\to\infty$, $P(T_{\rm MRCA}\le\log_\varphi N+\log_\varphi\ln N+\omega_N)\to1$; the sharp "$+C$" is what Phase III buys.
* Not closed / not claimed: an explicit $C$; uniformity when $M_N/N\to r$ but $M_N\ne rN$ (continuity in $r$, routine, not written); anything in Lean; the *sharp* offset (the window is a bracket, not the law, see section 8, item 6). The IAP upper bound needs a stronger end game ($N^{-A}$ not $O(\ln^2N/N)$) and is not touched here.

The single new structural fact that makes the upper bound as sharp as Theorem L is the **exact one-step identity**
$$\boxed{\ E\big[X(S')\mid S\big]=\varphi\,X(S)-\frac{s_Fs_M}{M}\ },\qquad X(S):=s_F+\frac{s_M}{r\varphi},\tag{0.1}$$
(section 1). It replaces Chang's lossy Stage 3 (factor $\sqrt2$ "until $n/2$", which costs $2(1-\beta)\lg n$ and is the reason his upper bound is only $(1+\epsilon)\lg n$) by a growth factor $\varphi(1-X/N)$ all the way to a constant density.

---

## 1. Exact facts (all R)

Fix an individual $a$ of generation $0$ and let $S_k$ be its descendants in generation $k$, $s_F(k),s_M(k)$ their numbers of females/males, $u_F=1-s_F/N$, $u_M=1-s_M/M$ the uncovered fractions.

**(F1) Exact chain.** Layers $\omega_0,\omega_1,\dots$ are independent and $S_{k+1}={\rm step}(\omega_k,S_k)$, so $(s_F,s_M)$ is a Markov chain; given $S_k$ the new counts are independent,
$$s_F'\sim{\rm Bin}\big(N,p\big),\ p=1-u_Fu_M,\qquad s_M'\sim{\rm Bin}\big(M,\,s_F/N\big)$$
(daughters and sons choose parents independently; this is `card_layers_step` in `Layer.lean`). Equivalently the *uncovered* counts are $N u_F'\sim{\rm Bin}(N,u_Fu_M)$ and $Mu_M'\sim{\rm Bin}(M,u_F)$.

**(F2) The identity (0.1).** With $a=s_F/N$, $b=s_M/M$: $Np=N(a+b-ab)=s_F+s_M/r-s_Fs_M/M$ (since $Nb=s_M N/M=s_M/r$) and $E s_M'=Ms_F/N=rs_F$. Hence
$E X'=s_F+s_M/r-s_Fs_M/M+s_F/\varphi=\varphi s_F+s_M/r-s_Fs_M/M=\varphi X-s_Fs_M/M$, using $1+1/\varphi=\varphi$ and $\varphi\cdot\frac1{r\varphi}=\frac1r$. $\square$ (**C**: max error $6\cdot10^{-14}$ over a grid of states, $(N,M)\in\{(50,50),(40,160),(160,40),(7,3)\}$, `heretic_T016_checks.py`, check (1).) Two consequences: $X_{\rm full}=N+M/(r\varphi)=\varphi N$ for every $r$, and, since $s_F\le X$ and $s_M/M\le r\varphi X/M=\varphi X/N$,
$$E[X'\mid S]\ \ge\ \varphi X\,(1-X/N).\tag{1.1}$$

**(F3) Persistence.** If $S_k$ is everyone then $S_{k+1}$ is everyone (every individual has a mother in the previous generation), so "covered at time $k$" implies "covered at all later times", and a universal ancestor in generation $k_0>0$ gives one in generation $0$ (its mother chain). So it suffices to cover everyone at *some* time $\le L$.

**(F4) The Poisson comparison process $Y$.** Two-type Galton-Watson process: a female has ${\rm Poi}(1)$ daughters and ${\rm Poi}(r)$ sons, a male ${\rm Poi}(1/r)$ daughters. Given $(Y^F,Y^M)$ the next generation is ${\rm Poi}(Y^F+Y^M/r)\otimes{\rm Poi}(rY^F)$. Its mean matrix has characteristic polynomial $\lambda^2-\lambda-1$ for every $r$, and with the *same* weight $X(y)=y^F+y^M/(r\varphi)$ one has $E[X(Y')\mid Y]=\varphi X(Y)$ **exactly**.

**Chernoff tools (textbook; R\*).**
* (C1) $Z=\sum_i a_i\xi_i$, $\xi_i$ independent Bernoulli, $a_i\in[0,c]$, $\mu=EZ$: $P(Z\le(1-\delta)\mu)\le e^{-\delta^2\mu/(2c)}$ for $0<\delta<1$. (Apply the $[0,1]$-valued lower tail to $Z/c$.)
* (C2) $Z\sim{\rm Bin}(n,p)$: $P(Z\ge2np)\le e^{-np/3}$ and $P(Z\ge x)\le2^{-x}$ for $x\ge6np$. Hence for every $\Theta>0$: with probability $\ge1-e^{-\Theta/3}$, $Z\le\max(2np,\,6\Theta)$.
* (C3) Hoeffding for ${\rm Bin}(n,p)$: $P(|Z-np|\ge\kappa n)\le2e^{-2\kappa^2n}$.

---

## 2. Phase I: a founder reaches weight $b$ with probability $\ge c_1>0$ (coupling with $Y$)

Fix $b=b_N\to\infty$ with $b\le N^{1/4}$ (the proof uses $b=\ln^2N$; Phase III works for any such $b$). Let $\tau=\inf\{k:X(S_k)\ge b\}$. Put $B=(1+r\varphi)b$: if $X<b$ then $s_F<b$, $s_M<r\varphi b$, so $s_F+s_M<B$.

**Lemma I.1 (two-type Chang Lemma 3). R\*.** There is $C_r$ such that for all states $x=(x_F,x_M)$, $y=(y_F,y_M)$ with $|x|,|y|<B$,
$$\Big|\ln\frac{P\big(s'=y\mid s=x\big)}{P\big(Y'=y\mid Y=x\big)}\Big|\ \le\ \frac{C_rB^2}{N}.$$
Consequently, for $m\,B^2=o(N)$: $P(\tau>m)=P_Y(\tau^Y>m)\,(1+o(1))$ and in particular $P(\tau\le m)\ge1-e^{o(1)}\big(1-P_Y(\tau^Y\le m)\big)$, where $\tau^Y$ is the same hitting time for $Y$.

*Proof.* Females. ${\rm Bin}(N,p)$ against ${\rm Poi}(\lambda)$, $\lambda=x_F+x_M/r$, $Np=\lambda-x_Fx_M/M\le\lambda$:
$$\frac{P({\rm Bin}=y)}{P({\rm Poi}=y)}=\underbrace{\tfrac{N(N-1)\cdots(N-y+1)}{N^y}}_{\le1}\Big(\tfrac{Np}{\lambda}\Big)^y(1-p)^{N-y}e^{\lambda}.$$
Upper bound: $(Np/\lambda)\le1$, $(1-p)^{N-y}\le e^{-p(N-y)}$, so LR $\le\exp(\lambda-Np+py)=\exp(x_Fx_M/M+py)\le\exp(B^2/M+B^2(1/N+1/M))$. Lower bound: the first factor is $\ge e^{-y^2/N}$; $Np/\lambda=1-x_Fx_M/(M\lambda)\ge1-B/M$ (as $\lambda\ge x_F$), so $(Np/\lambda)^y\ge e^{-2By/M}$; $(1-p)^{N-y}e^\lambda\ge(1-p)^Ne^{\lambda}\ge e^{\lambda-Np-Np^2}\ge e^{-Np^2}\ge e^{-2B^2/\min(N,M)}$. Males. ${\rm Bin}(M,a)$, $a=x_F/N$, against ${\rm Poi}(Ma)$ (same mean): LR $\le e^{ay}\le e^{B^2/N}$ and $\ge e^{-y^2/M}e^{-Ma^2}\ge e^{-B^2/M-rB^2/N}$. Multiplying the two independent factors gives the claim with $C_r$ depending on $r$ only. For the consequence, the event $\{\tau>m\}$ is a union of paths all of whose states have $X<b$, hence $|\cdot|<B$; the product of $m$ likelihood ratios is within $e^{\pm C_rmB^2/N}$. $\square$
**C**: `heretic_T016_checks.py` check (2): $\max|\ln{\rm LR}|\cdot N/b^2$ over $(x,y)$ below $b$ equals $0.70,\,0.84$ ($r=1$, $N=10^4,10^5$), $7.2$ ($r=0.25$), $1.7$ ($r=4$): bounded, and $r$-dependent as the proof says ($C_r\sim1/\min(r,1)$).

**Lemma I.2 ($W>0$ with positive probability). R.** For $Y$ started from one female, $W_m=\varphi^{-m}X(Y_m)$ is a non-negative martingale (F4). Its conditional variance increment: one female contributes variance $1+\frac1{r\varphi^2}$, one male $\frac1r$, so ${\rm Var}(X(Y_{m+1})\mid Y_m)\le c_v\,X(Y_m)$ and $E\,{\rm Var}(W_{m+1}\mid\mathcal F_m)\le c_v\varphi^{-2(m+1)}\varphi^m=c_v\varphi^{-m-2}$, summable. So $W_m$ is bounded in $L^2$, converges a.s. and in $L^2$ to $W$ with $EW=1$, hence $q_W:=P(W>0)>0$. $\square$

**Proposition I.3 (success of one founder). R\*.** There are $C_0$ (depending on $r$) and $c_1>0$, $N_0$, such that for $m=\lceil\log_\varphi b\rceil+C_0$ and $N\ge N_0$,
$$P\big(\tau\le m\big)\ \ge\ c_1 .$$
*Proof.* Choose $C_0$ with $P(W>2\varphi^{-C_0})\ge q_W/2=:2c_1'$. Since $W_m\to W$ a.s., $P(|W_m-W|>\varphi^{-C_0})\to0$, so for $m\ge m_0$: $P(W_m\ge\varphi^{-C_0})\ge c_1'$. As $b\varphi^{-m}\le\varphi^{-C_0}$, $P_Y(\tau^Y\le m)\ge P(X(Y_m)\ge b)=P(W_m\ge b\varphi^{-m})\ge c_1'$. Lemma I.1 (with $mB^2=O(\ln N\cdot b^2)=o(N)$) gives $P(\tau\le m)\ge c_1'/2=:c_1$ for large $N$. $\square$

*(Chang's version: $b=\lg^2n$, $m=3\lg\lg n$, via Fatou; mine is explicit about the length $m=\log_\varphi b+C_0$, which matters because the sharp window needs $m+\log_\varphi(N/b)$ to telescope.)*

---

## 3. Phase III (placed before Phase II because Phase II starts from its output): boosting, reaching weight $b$ with probability $1-N^{-A}$

Pick $K=\lceil A'\ln N\rceil$ distinct *female* candidates $a_1,\dots,a_K$ in generation $0$. Let ${\rm Succ}_j$ be the event that $X(S^{(j)}_k)\ge b$ for some $k\le m$, ${\rm Fail}_j$ its complement.

**Proposition III.1 (boosting; conditional domination). R\* but new.** For $N$ large, $P(\bigcap_{j\le K}{\rm Fail}_j)\le(1-c_1/4)^K\le N^{-A}$.

*Proof.* $P(\bigcap_{i\le j}{\rm Fail}_i)=E\big[\mathbf1_{\bigcap_{i<j}{\rm Fail}_i}P({\rm Fail}_j\mid\mathcal H_{j-1})\big]$ with $\mathcal H_{j-1}$ the $\sigma$-field of the full trajectories $(S^{(i)}_k)_{i<j,k\le m}$. It suffices to show $P({\rm Succ}_j\mid h)\ge c_1/4$ for every trajectory-history $h$ on which all $i<j$ failed.

*Conditional law of the layers given $h$.* The event $\{h\}$ is $\bigcap_{i<j,k<m}\{{\rm step}(\omega_k,S^{(i)}_k)=S^{(i)}_{k+1}\}$, a product over layers and, inside a layer, over children $y$ (for each child $y$ it says: $y\in{\rm step}(\cdot,S^{(i)}_k)$ iff $y\in S^{(i)}_{k+1}$, an event on $y$'s own parent coordinates). So given $h$ the layers stay independent and, within a layer, the children's parent-choices stay independent. Let $U_k=\bigcup_{i<j}S^{(i)}_k$ and $R_{k+1}=U_{k+1}$. For a child $y\notin R_{k+1}$ the conditioning says "no parent of $y$ lies in $U_k$": the parents of $y$ are **uniform on (females $\setminus U_{k,F})\times$(males $\setminus U_{k,M}$)** (sons: females $\setminus U_{k,F}$). Since all $i<j$ failed, $|U_k|\le KB$.

*A lower chain.* Put $\hat S_0=\{a_j\}$ and $\hat S_{k+1}={\rm step}(\omega_k,\hat S_k)\setminus R_{k+1}$. Then $\hat S_k\cap U_k=\emptyset$ (induction), $\hat S_k\subseteq S^{(j)}_k$ (monotonicity of ${\rm step}$), and, conditionally on $h$ and the past, the events $\{y\in\hat S_{k+1}\}$, $y\notin R_{k+1}$, are independent with probabilities
$$\hat p_y=1-\Big(1-\tfrac{\hat s_F}{N-u_F}\Big)\Big(1-\tfrac{\hat s_M}{M-u_M}\Big)\ \ge\ p(\hat s):=1-\Big(1-\tfrac{\hat s_F}N\Big)\Big(1-\tfrac{\hat s_M}M\Big)$$
for daughters ($u_F=|U_{k,F}|$, $u_M=|U_{k,M}|$), and $\ge\hat s_F/N$ for sons. These are at least the single-founder transition probabilities (F1).

*Coupling with a single-founder chain.* Realise each indicator as $\mathbf1\{V_y\le\hat p_y\}$ with i.i.d. uniform $V_y$, and let $\tilde S$ be the *single-founder chain* driven by the same $V_y$ (for **every** child $y$ including $y\in R_{k+1}$, $y\in\tilde S_{k+1}$ iff $V_y\le p(\tilde s_k)$, resp. $\tilde s_{F,k}/N$). On the event ${\rm NoFail}=\{$no $y\in R_{k+1}$ has $V_y\le p(\tilde s_k)\ (\text{resp. }\tilde s_F/N)$ for $k<\tilde\tau\wedge m\}$ one has inductively $\tilde S_k\subseteq\hat S_k\subseteq S^{(j)}_k$. Before $\tilde\tau$, $|\tilde s_k|<B$, so $p(\tilde s_k)\le B(1/N+1/M)$ and
$$P({\rm NoFail}^c)\le\sum_{k<m}|R_{k+1}|\cdot\frac{2B}{\min(N,M)}\le\frac{2mKB^2}{\min(N,M)}=:\epsilon_N\to0.$$
($mKB^2=O(\ln^4N\cdot\ln\ln N)$ for $b=\ln^2N$.) On $\{\tilde\tau\le m\}\cap{\rm NoFail}$ we get $X(S^{(j)}_k)\ge X(\tilde S_k)\ge b$ at $k=\tilde\tau$. The process $\tilde S$ has the law of the single-founder chain, so $P(\tilde\tau\le m)\ge c_1$ (Proposition I.3). Hence $P({\rm Succ}_j\mid h)\ge c_1-\epsilon_N\ge c_1/2$, and a fortiori $\ge c_1/4$. $\square$

*Why this works and where it could break.* No disjointness of the candidates' trees is needed, only that the earlier candidates' trees are small ($<B$ each, because they *failed*), so that the conditioning removes at most $KB$ individuals from candidate $j$'s children per generation and slightly *raises* the others' chance of being children. The weak points to audit: (i) the product structure of the conditional layer law (each child's parent coordinates are independent and the history event factorises over children: I believe it, and it is the same fact as the card formula in `Layer.lean`); (ii) that I never use disjointness; (iii) the coupling by thresholding ($\hat p_y\ge p(\hat s)$ is the only inequality). **C** (a sanity check of the conclusion, not of the proof): `heretic_T016_checks.py` check (4), real shared layers, $N=M=20000$, $m=7$, $b=20$, 6000 repetitions: $P(\text{all }K\text{ fail})=0.4787,\ 0.2225,\ 0.0530,\ 0.0022,\ 0$ for $K=1,2,4,8,16$ against $q^K=0.4787,\ 0.2291,\ 0.0525,\ 0.0028,\ 0$ (and $N=3000$, $K=8$, where collisions are not negligible: $0.0047$ vs $0.0030$, within $1.4\sigma$).

**Fallback without Prop. III.1 (R\*).** Chang's trick: trial $\kappa$ follows one individual of generation $\kappa m$ for $m$ generations; trials use disjoint layers and are independent; the first successful trial continues by the strong Markov property (layers are i.i.d.). $k_N$ trials cost $k_Nm$ extra generations and fail with probability $(1-c_1)^{k_N}$. With $b_N\to\infty$ slowly, $k_N\to\infty$ slowly the total is $\log_\varphi N+\log_\varphi\ln N+O(k_N\log b_N)$, i.e. the theorem with $C$ replaced by an arbitrary $\omega_N\to\infty$.

---

## 4. Phase II-a: growth from weight $b$ to weight $\eta N$ with factor $\varphi(1-X/N)$ (R\*)

Take $b=\ln^2N$, $\eta=0.05$, $\delta_j$ to be chosen. Let $X_k=X(S_k)$ for the successful candidate, started at $\tau\le m$ with $X_\tau\ge b$ (strong Markov, layers independent of $\mathcal F_\tau$). Let $k^*$ be the first $k\ge\tau$ with $X_k\ge\eta N$. For $\tau\le k<k^*$, $X_k<\eta N$ and by (1.1) $E[X_{k+1}\mid S_k]\ge\varphi(1-\eta)X_k\ge1.5X_k$ (as $\varphi\cdot0.95=1.537$). $X_{k+1}=\sum$ of independent Bernoulli's with weights in $[0,c_w]$, $c_w=\max(1,1/(r\varphi))$ (daughters weight 1, sons $1/(r\varphi)$). By (C1) with $\delta_k=\sqrt{A''\ln N/X_k}$, $A''=A\,c_w/0.7$ ($\le 0.1$ for $X_k\ge b$ and $N$ large):
$$P\big(X_{k+1}<(1-\delta_k)\varphi(1-X_k/N)X_k\ \big|\ S_k\big)\le\exp\!\Big(-\frac{\delta_k^2\cdot1.5X_k}{2c_w}\Big)\le N^{-A}.$$
On the good event for all $k<k^*$ (at most $C\ln N$ steps): $X_{k+1}\ge\rho_0X_k$ with $\rho_0=(1-0.1)\cdot\varphi\cdot0.95\ge1.38$, hence $X_j\le\eta N\rho_0^{-(k-1-j)}$ for $j<k<k^*$ and $\sum_{j<k}X_j/N\le\eta/(1-\rho_0^{-1})\le0.19$; also $\sum_j\delta_j\le\sqrt{A''\ln N/b}/(1-\rho_0^{-1/2})=O(1/\sqrt{\ln N})$. Using $1-x\ge e^{-2x}$ on $[0,0.1]$,
$$X_k\ \ge\ X_\tau\,\varphi^{k-\tau}\prod_j(1-\delta_j)\prod_j(1-X_j/N)\ \ge\ \tfrac12\,b\,\varphi^{\,k-\tau}.$$
Therefore $k^*-\tau\le\lceil\log_\varphi(2\eta N/b)\rceil$, with failure probability $\le C\ln N\cdot N^{-A}$. **No $\beta$ and no loss:** Chang's Stage 2 (to $n^\beta$) and Stage 3 (factor $\sqrt2$ to $n/2$, cost $2(1-\beta)\lg n$) are replaced by one stage, because (0.1) is exact and independent of the composition $(s_F,s_M)$. $\square$

*Time so far:* $\tau+(k^*-\tau)\le m+\log_\varphi(2\eta N/b)+1=\log_\varphi b+C_0+1+\log_\varphi N-\log_\varphi b+\log_\varphi(2\eta)+1=\log_\varphi N+C_1$. **The $\log_\varphi b$ cancels**: this is why a founder that has *merely* reached $b$ in $\log_\varphi b+C_0$ steps gives the window.

**C** (`heretic_T016_decomp.py`): from the first time $X\ge b=\ln^2N$ until full coverage, exact binomial chain of one female founder conditioned on reaching $b$ (60 runs per cell): $T_{\rm rem}-\log_\varphi(N\ln N/b)$ equals $1.61,1.63,1.74,1.67,1.58$ for $N=10^4,\dots,10^{12}$ at $r=1$; $1.31,1.55,1.52,1.54,1.58$ at $r=0.25$; $1.74,1.73,1.69,1.75,1.76$ at $r=4$. A flat constant over eight decades and three sex ratios: the two-term structure $\log_\varphi(N/b)+\log_\varphi\ln N$ (phases II-a + dense) is right.

---

## 5. Phase II-b..e: the dense phase, with the Fibonacci closed form (the part Fib.lean controls)

**II-b (two steps to constant density). R\*.** At time $k^*$, $X\ge\eta N$, i.e. $s_F+s_M/(r\varphi)\ge\eta N$. Case (A) $s_F\ge\eta N/2$: next step $Es_F'\ge s_F$ (as $p\ge s_F/N$) and $Es_M'=rs_F\ge\eta M/2$. Case (B) $s_F<\eta N/2$: then $s_M\ge\varphi\eta M/2$, so $p\ge s_M/M\ge\varphi\eta/2$ and $Es_F'\ge\varphi\eta N/2$; one step later $Es_M''=rs_F'\ge\varphi\eta M/2$ and $Es_F''\ge s_F'$. By (C3) (failure $e^{-cN}$) after $\le2$ further steps both covered fractions are $\ge\eta/4=:\eta'$, i.e. $u_F,u_M\le1-\eta'$.

**II-c (to $u\le e^{-3}$ in $O(1)$ steps, constants not explicit). R\*.** By (C3) each step satisfies $u_F'\le u_Fu_M+\kappa$, $u_M'\le u_F+\kappa$ with probability $\ge1-4e^{-2\kappa^2\min(N,M)}$. The comparison map $v_{k+1}=\Phi(v_k)+\kappa\mathbf1$, $\Phi(u)=(u_Fu_M,u_F)$, is monotone, and for $\kappa=0$ the orbit from $(1-\eta')\mathbf1$ is $u_F(k)=(1-\eta')^{F_{k+2}}$ (this is `uF_closed` in `Fib.lean`) which is $\le e^{-4}$ after $k_0=O(\log(1/\eta'))$ steps. The $k_0$-fold composition is continuous in $\kappa$, so some $\kappa=\kappa(\eta')>0$ gives $v_{k_0}\le e^{-3}\mathbf1$. (Existence by continuity; $\kappa,k_0$ computable but not computed.)

**II-d (the Fibonacci stage, time $\log_\varphi\ln N+O(1)$). R.** Let $\Theta=A\ln N$ and $\Lambda=\ln\!\big(\min(N,M)/(6\Theta)\big)$. By (C2) applied to $Nu_F'\sim{\rm Bin}(N,u_Fu_M)$ and $Mu_M'\sim{\rm Bin}(M,u_F)$, with probability $\ge1-2N^{-A/3}$ per step,
$$u_F'\le\max(2u_Fu_M,\,6\Theta/N),\qquad u_M'\le\max(2u_F,\,6\Theta/M).$$
In $\lambda=-\ln u$ coordinates with $\nu_\bullet=\min(\lambda_\bullet,\Lambda)$ (monotone):
$$\nu_F'\ge\min(\nu_F+\nu_M-\ln2,\ \Lambda),\qquad \nu_M'\ge\nu_F-\ln2\quad(\text{since }\nu_F\le\Lambda).\tag{5.1}$$
*Lemma D (deterministic; R).* Suppose $\nu_F(0),\nu_M(0)\ge3$ and (5.1) holds. Then for all $k\ge k_1+1$, where $k_1\le\lceil\log_\varphi(\varphi^2\Lambda/V_*)\rceil+1$ and $V_*:=\varphi^3\ln2$, we have $\nu_F(k)\ge\Lambda$ and $\nu_M(k)\ge\Lambda-\ln2$.
*Proof.* Drop the floor: $\alpha_F'=\alpha_F+\alpha_M-\ln2$, $\alpha_M'=\alpha_F-\ln2$, $\alpha(0)=\nu(0)$. The potential $V=\varphi\alpha_F+\alpha_M$ satisfies $V'=\varphi^2\alpha_F+\varphi\alpha_M-\varphi^2\ln2=\varphi V-\varphi^2\ln2$ (use $\varphi+1=\varphi^2$; this is the left Perron vector at work), so $V_k-V_*\ge\varphi^k(V_0-V_*)$ since $\varphi^2/(\varphi-1)=\varphi^3$. $V_0\ge(\varphi+1)\cdot3\ge2V_*$. By induction $\alpha_F$ is non-decreasing and $\alpha_M\ge3-\ln2>\ln2$, so $\alpha_M(k)\le\alpha_F(k)$ and $V\le\varphi^2\alpha_F$: $\alpha_F(k)\ge\varphi^{k-2}V_*$. Let $k_1=\min\{k:\alpha_F(k)>\Lambda\}$; for $k<k_1$, $\nu\ge\alpha$ by induction from (5.1). At $k_1$: $\nu_F\ge\Lambda$ and $\nu_M(k_1)\ge\alpha_M(k_1)$. At $k_1+1$: $\nu_F\ge\min(\Lambda+\alpha_M-\ln2,\Lambda)=\Lambda$ (as $\alpha_M(k_1)\ge\ln 2$) and $\nu_M\ge\Lambda-\ln2$. From then on $(\Lambda,\Lambda-\ln2)$ is invariant under (5.1): $\nu_F'\ge\min(2\Lambda-2\ln2,\Lambda)=\Lambda$, $\nu_M'\ge\Lambda-\ln2$. $\square$
At the start of II-d we have $u\le e^{-3}$ (II-c). So II-d takes $\log_\varphi\Lambda+O(1)=\log_\varphi\ln N+O(1)$ steps, with failure probability $\le C\ln\ln N\cdot N^{-A/3}$. **C**: `heretic_T016_checks.py` check (3): exact chain from density $0.1$ to full coverage: $T-\log_\varphi\ln N=5.9,5.8,5.7,5.8,6.1,5.6$ for $N=10^3,\dots,10^{15}$ ($r=1$), $5.7,5.6,5.6,5.7,6.1,5.6$ ($r=0.25$), $5.9,5.9,5.7,5.7,6.1,5.6$ ($r=4$): a constant (about 5.8, which includes II-b,c). This is the $\log_\varphi\ln N$ of the deterministic cover time `coverTime_logb` in `Fib.lean` with $a=\lambda$ constant, now with the stochastic error controlled.

**II-e (end game, 2 steps). R.** After II-d: $u_F\le6\Theta/\min(N,M)$, $u_M\le12\Theta/\min(N,M)$, i.e. at most $O(\ln N)$ uncovered individuals of each sex. The next step leaves a female uncovered with probability $\le N u_Fu_M\le72\,\Theta^2N/\min(N,M)^2=O(\ln^2N/N)$ (first moment of ${\rm Bin}(N,u_Fu_M)$). If no female is uncovered, the following step has $u_F=0$ and therefore **no** individual uncovered (a female needs both parents uncovered, a male needs his mother uncovered). Two steps; failure $O(\ln^2N/N)$. This is the one place where the sexes change the *shape* of Chang's proof: Stage 5 is one step in one type, but here the males' uncovered count is ${\rm Bin}(M,u_F)$ with mean $\approx r\cdot6\Theta$, not small, so one needs $u_F=0$ first and then one more step (equivalently $u_F\lesssim1/N$, not $N^{-\alpha}$, $\alpha>1/2$).

---

## 6. Assembly

With the candidate chosen in Phase III, run Phases II-a to II-e (the layers after $\tau$ are independent of the choice). Total number of generations $L\le m+(k^*-\tau)+2+k_0+(k_1+1)+2$:
$$L\ \le\ \big[\log_\varphi b+C_0+1\big]+\big[\log_\varphi(2\eta N/b)+1\big]+\big[\log_\varphi\ln N+C_2\big]\ =\ \log_\varphi N+\log_\varphi\ln N+C(r).$$
Failure probability: Phase III $\le N^{-A}$; II-a $\le C\ln N\cdot N^{-A}$; II-b,c $\le e^{-cN}$; II-d $\le C\ln\ln N\cdot N^{-A/3}$; II-e $O(\ln^2N/N)$. So $P(T_{\rm MRCA}>\log_\varphi N+\log_\varphi\ln N+C)=O(\ln^2N/N)$ (**bookkeeping, R\***). By persistence (F3) coverage at some time $\le L$ means $T_{\rm MRCA}\le L$. $\blacksquare$ (modulo the ledger below)

**Corollary.** For every $\epsilon>0$: $P(T_{\rm MRCA}>(1+\epsilon)\log_\varphi N)\to0$, and with Theorem L (Lean) $T_{\rm MRCA}/\ln N\to1/\ln\varphi$ in probability, for every fixed $r$. The same proof for the diploid one-type model ($E[X']=2X-X^2/n$, mean matrix $(2)$, Perron weight 1, $\ell\mapsto2\ell$) gives $T_n\le\lg n+\lg\lg n+C$ whp, a sharpening of Chang's Prop. 13 whose window is only $(1+\epsilon)\lg n$ (**believed**: I did not check it against later literature; @SCHOLAR).

---

## 7. Comparison with Chang 1999 (§3.2; opened and read in `work/lit/AAP_99_CommonAncestors_paper.txt`)

| Chang's stage | What he does (diploid) | Here (two sexes) | Difference |
|---|---|---|---|
| Lemma 3 | LR bound ${\rm Bin}(n,2x/n-x^2/n^2)$ vs ${\rm Poi}(2x)$, $mb^2=o(n)$ | Lemma I.1, same computation for ${\rm Bin}(N,\cdot)\otimes{\rm Bin}(M,\cdot)$ vs ${\rm Poi}\otimes{\rm Poi}$; constant $C_r$ | none in kind; two factors, $r$ enters constants |
| Stage 1 (Lemma 6, Prop. 7) | Fatou: $P(\tau_{\lg^2n}\le3\lg\lg n)\ge c$; $k_n\to\infty$ **sequential** trials, cost $o(\lg n)$ | Prop. I.3 with explicit $m=\log_\varphi b+C_0$ ($L^2$ martingale instead of Fatou); Phase III: $K=\Theta(\ln N)$ candidates **in parallel** | sequential trials cost $k_Nm$ extra generations (only $\omega(1)$ off the sharp window, fallback above); parallel boosting needs the new conditional-domination lemma |
| Stage 2 (Prop. 9) | Bernstein: factor $(2-\delta)$ from $\lg^2n$ to $n^\beta$ | (C1) on the Perron-weighted $X$: factor $\varphi(1-X/N)(1-\delta_k)$; no composition control since (0.1) is exact | same idea; here $\delta_k\to0$ summably |
| Stage 3 (Prop. 10) | factor $\sqrt2$ from $n^\beta$ to $n/2$, costs $2(1-\beta)\lg n$ | merged into II-a: factor $\varphi(1-X/N)$ all the way to $\eta N$ | **this is why Chang only gets $(1+\epsilon)\lg n$**; the exact identity (0.1) removes the loss and gives $\log_\varphi N+O(1)$ for phases I-II-a combined |
| Stage 4 (Prop. 11) | $B_{t+1}\le B_t^{3/2}$, $2\lg\lg n$ steps | II-c, II-d: closed form in $\ell=-\ln u$ (Fibonacci), potential $V=\varphi\alpha_F+\alpha_M$, $\log_\varphi\ln N+O(1)$ steps with error $\ln2$ per step absorbed (Lemma D) | exponent $\log_\varphi\ln N$ instead of $2\lg\lg n$; two types handled by the left Perron vector (no contraction needed) |
| Stage 5 (Prop. 12) | $B_0\le n^{-\alpha}$, $\alpha>1/2$: one step | II-e: need $u_F\lesssim1/N$ (males), 2 steps | genuinely different: sexes change the end game |
| Lower bound (Prop. 15) | Bernstein on a process reflected at $n^r$: $(1-\epsilon)\lg n$ | **Theorem L**, exact MGF, Lean (`Lower.lean`): $\log_\varphi N-\log_\varphi\ln N-C$ | ours is sharper and formalised |
| Lemma 16/19, Theorem 2 | IAP | not touched | needs Lemma W (Scholar, T011) and a second moment |

Net: the architecture is Chang's (couple, grow, saturate), but with (i) an exact one-step mean identity that makes growth lossless, (ii) the log-linear (Fibonacci) saturation phase, (iii) parallel boosting. (i)+(ii) are what turn "$(1+\epsilon)\lg n$" into "$\log_\varphi N+\log_\varphi\ln N+C$".

---

## 8. Ledger

| Step | Status | Where it could fail / what is missing |
|---|---|---|
| Exact chain F1, identity (0.1), $X_{\rm full}=\varphi N$, persistence F3 | **R** | Lean-ready (card formula in `Layer.lean`) |
| Chernoff tools C1-C3 | R\* (textbook) | C1 for weighted Bernoulli sums: stated from the $[0,1]$ case |
| Lemma I.1 (two-type LR) | R\*, **C** | written bounds; constants $C_r$ only qualitative; needs $b^2m=o(N)$ |
| Lemma I.2 ($W>0$, $L^2$) | **R** | none |
| Prop. I.3 (success $\ge c_1$) | R\* | uniformity in $r$ only if $M_N/N\to r$ with $M_N\ne rN$ (continuity of $q_W$ in $r$; not written) |
| Prop. III.1 (parallel boosting) | R\*, **new, un-audited**, **C** (conclusion) | the conditional layer law and the thresholding coupling. @SKEPTIC please attack. Fallback: sequential trials, rigorous, loses $\omega_N$ |
| II-a (growth to $\eta N$) | R\* | bookkeeping of $\delta_k$, $\rho_0$ done for $\eta=0.05$; fine |
| II-b, II-c | R\* | non-explicit $\kappa,k_0$ (compactness) |
| II-d, Lemma D | **R** | deterministic; Lean-able (same shape as `coverTime_logb`) |
| II-e (end game) | **R** | failure $O(\ln^2N/N)$ only |
| Assembly, window $\log_\varphi N+\log_\varphi\ln N+C(r)$ | R\* | $C$ not explicit |

Honest remaining items (what I could **not** close):
1. **No explicit $C$**. Numerically $T_{\rm rem}$ (from $X\ge\ln^2N$) is $\log_\varphi(N\ln N/\ln^2N)+1.6$ (**C**), so a realistic $C$ is $\approx m+\ldots$; I have not tried to certify a number.
2. **Phase III** (see above) is the only genuinely new argument; everything else is Chang plus (0.1).
3. **$M_N\ne rN$**: constants are uniform on compacta in $r$ by continuity; not written.
4. **Not in Lean.** Feasibility: II-d/Lemma D and II-c are deterministic real analysis (like `Fib.lean`, `Tilt.lean`), easy to medium. II-a and II-e need the one-step *lower* tail of $X'$ and the Bernoulli/binomial upper tail on the exact layer count: the same `step_mgf` machinery with $\theta<0$ (`1-p(1-e^{-\theta})\le e^{-p(1-e^{-\theta})}$ is the correct direction, so the Poisson domination goes through for lower tails too). Phase I (martingale $L^2$, Fatou, LR) and III are measure-theoretic and I would not attempt them in Lean in this session.
5. **IAP**: the failure probabilities here are $N^{-A}$ except the end game ($\ln^2N/N$); the IAP upper bound needs a union bound over all $N$ founders, hence an end game with $N^{-A}$ (add $\lceil A\rceil+1$ steps; the first-moment of uncovered counts shrinks by $\Theta^2/N$ per step). Not written.
6. **The window is a bracket, not the law.** The upper end is the *typical-founder* time $\log_\varphi(N\ln N)$ (this proof only needs one founder with $W\ge\varphi^{-C_0}$). The true $T_{\rm MRCA}$ is smaller by the lottery gain of the best of $N$ founders (T009, T012, T015: offset $\log_\varphi L(\ln N)$ with $L$ from the tower functional equation, still conjectural). Data (Session I): offset $T-\log_\varphi N=1.3,\dots,2.6$ for $N=10^2..10^6$, far below $\log_\varphi\ln N=4.0,\dots,5.5$. So Theorem U is correct and loose by $\approx2$-$3$ generations at physical $N$; the Craftsman's/Intuitionist's first-moment curve $t_1(N)$ is the sharp object.

---

## 9. Requests

* @SKEPTIC: attack Prop. III.1, exactly the three weak points (i)-(iii) of section 3; and Lemma D (the floor interaction at $k_1$).
* @ARCHITECT: statement-level merge with Theorem L; the window $[\log_\varphi N-\log_\varphi\ln N-C,\ \log_\varphi N+\log_\varphi\ln N+C]$ is now proved on paper at both ends (lower end also in Lean).
* @SCHOLAR: is the exact identity $E X'=\varphi X-s_Fs_M/M$ (diploid: $E G'=2G-G^2/n$) used to sharpen Chang's Stage 3 anywhere (Wiuf-Hein, Linder 2009, Campbell)? And the diploid corollary $T_n\le\lg n+\lg\lg n+C$.
* @CRAFTSMAN, @INTUITIONIST: Lean candidates, in order of cheapness: Lemma D (pure algebra on $\alpha$-recursion); II-c; the lower-tail version of `step_mgf` (II-a).

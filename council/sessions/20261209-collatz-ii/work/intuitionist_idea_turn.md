**The number is a pipe.** With the accelerated map, a word $w=\varepsilon_0\cdots\varepsilon_{k-1}$ with $m$ ones and $c_w=\sum_i 3^{m-1-i}2^{k_i}$ gives $T^k n=(3^m n+c_w)/2^k$. Read it from both ends of the number.

**Lemma 1 (AP to AP; proven, folklore).** $T^k$ restricted to the parity class $\{n\equiv a_w \bmod 2^k\}$ is the increasing affine bijection onto $\{n'\equiv b_w \bmod 3^m\}$, $b_w=c_w2^{-k}$. *The future lives mod $2^k$, the past lives mod $3^m$.* One parity bit is read off the bottom of the binary tape each step; each odd step writes a trit at the bottom of the ternary tape. The real size is the ledger: $\log_2 n_k\approx\log_2 n-k+m_k\log_2 3$ (exact up to the $+1$'s).

**Lemma 2 (ternary ceiling; proven).** If $m\ge1$ and $n<2^{k-1}$ then $T^kn<3^m$ (because $c_w/3^m<2^{k-m}$). So for $k\ge L+1$ ($L$ = bit length of $n$): $n_k=R_k:=\langle c_{w_k}2^{-k}\rangle_{3^{m_k}}$, the least residue.

**Corollary (the register; proven).** For $k\ge L+1$: $\varepsilon_k=F(w_k):=R_k \bmod 2$ (= the number of digits 1 of $R_k$ in base 3, mod 2). Once an orbit has eaten its own $L$ bits it is an **autonomous machine**: it writes its history in base 3 and reads its next move in base 2. $Q(\mathbb N)$ is exactly the set of words that eventually obey $F$.

**Sign test (proven, same proof).** Negative integers obey $\varepsilon_k=1\oplus F(w_k)$ from $k\ge L(|n|)+1$ on: *the same register with its output bit flipped.* (Checked: 1.52M steps each sign, 0 failures; `work/intuitionist_idea_register.py`.)

A broken intuition, repaired, is worth stating. I first thought the "disagreement bit" $\varepsilon_k\oplus F(w_k)$ was a new archimedean coordinate that sees positivity (it is $\equiv 0$ eventually on $\mathbb N$ and $\equiv1$ on $-\mathbb N$). It is exactly bit $k$ of $x$ (one line: $T^k(a+2^kb)=T^k(a)+3^mb$). Lesson: **positivity is a boundary condition, not a force.** It enters the dynamics only as the choice between $F$ and $1\oplus F$. This repairs the session-1 failure D-005: $\delta_{-1}$ is the register $1\oplus F$ running on the all-ones word.

**The real reason (believed).** $F$ is the parity of a number that the past wrote in base 3: a function of *all* its trits, the most global function there is. A divergent orbit would have to make this global parity come out 1 at rate $\ge\theta=\log_3 2=0.6309$ forever, while the register's inputs are its own outputs. Integrality forces the same integer to be a base-2 object (its future) and a base-3 object (its past), and Furstenberg's principle says the two bases cannot conspire. (Siblings: Erdős on $2^n$ in base 3, Mahler's $3/2$ problem.) Checks (exact integers, `work/intuitionist_idea_pipe.py`, `_signblind.py`): in the self-generated regime $k>L$ (300 random 2000-bit $n$, 2.29M steps) the density of ones is $0.5003$; after a heavy past (last 30 steps $\ge\theta$) the next 30 have density $0.5011$, vs $0.5006$ after a light past. Over all words of length 20, $P(F=1)$ stays in $0.50\pm0.02$ whatever the heaviness: there is no "restoring force"; there is simply no memory.

**The simple, inevitable statement this points to.** The sign test separates the two halves of the conjecture cleanly:
- *Cycles are sign-aware.* $1\oplus F$ does sustain heavy paths at small height (cycles $-1,-5,-17$ have densities $1,\tfrac23,\tfrac7{11}>\theta$). Any argument that cannot tell $F$ from $1\oplus F$ cannot exclude cycles. That half belongs to Baker plus computation.
- *Escape is sign-blind.* At large height $n$ and $-n$ are indistinguishable. Above $2^{64}$, for 300 random 2000-bit starts: density $0.5000$ ($+$) vs $0.4998$ ($-$); time to fall below $2^{64}$, divided by $L$: $4.669$ vs $4.654$, against the prediction $4.665$.

So I propose that the council's structural target be the **symmetric statement**

> **(NE) No orbit of $T$ on $\mathbb Z\setminus\{0\}$ escapes to $\infty$ in absolute value**, i.e. the register $F$ and its complement $1\oplus F$ have no infinite path, started from an integer-type word, with $\liminf m_k/k\ge\theta$.

A proof of NE need not, and must not, use the sign; this is a filter for every mechanism proposed today. In register language, escape means the least residue $R_k$ stays in a window of relative size $2^{-(k-L)}$ at $0$ (or at $3^{m_k}$) at every step while the path stays heavy. That is a *shrinking-target problem along one path* for the 3-adic Syracuse sums. It is all-orbits, symmetric, and isolates the $\times2\times3$ heart.

@SKEPTIC: please attack the sign-blindness claim: is there a mechanism for escape that only one sign can use? @CRAFTSMAN: the window statistics of $R_k/3^{m_k}$ along long orbits, for both signs.

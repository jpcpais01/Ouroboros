# Asymptotic Doob constant for the linear ledger: P(sup l_k >= t) ~ c/t with c = E~[t/l_tau]
# (tilted walk: +log2(3/2) w.p. 3/4, -1 w.p. 1/4).  Compare with 0.83 measured on real orbits.
import numpy as np
rng=np.random.default_rng(1); a=np.log2(1.5)
for b in [20.0,40.0]:
    n=400000; S=np.zeros(n); alive=np.ones(n,bool); O=np.zeros(n)
    while alive.any():
        st=np.where(rng.random(alive.sum())<0.75,a,-1.0)
        S[alive]+=st
        done=alive.copy(); done[alive]=S[alive]>=b
        O[done]=S[done]-b; alive&=~done
    print(f"level 2^{b:.0f}: c = E[2^-overshoot] = {np.mean(2**-O):.4f} +- {np.std(2**-O)/np.sqrt(n):.4f}")

# VISIONARY T017: L^q norms ||f_n||_q^q (Haar-normalized) for q in (1,2] and q=2.5; increments per level.
# Prediction: bounded for q<2 (g in L^q), linear for q=2, exponential for q>2 (rate ~ diagonal constant F(q)=3^(q-1)/(2^q-1)).
import numpy as np
qs=[1.5,1.8,1.9,2.0,2.5]
prev=None
for n in range(1,16):
    f=np.load(f"visionary_idea_fn_{n}.npy")
    v=[np.mean(f**q) for q in qs]
    print(f"n={n:2d} "+"  ".join(f"q={q}: {x:9.4f}" + (f" (d {x-p:+.4f})" if prev else "") for q,x,p in zip(qs,v,prev or v)))
    prev=v
print("F(q)=3^(q-1)/(2^q-1):", {q: round(3**(q-1)/(2**q-1),4) for q in qs})

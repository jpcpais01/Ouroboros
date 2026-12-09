"""SKEPTIC T016: INTUITIONIST's own single-window game (best_margin, unchanged) on the Bugeaud-Kim extremal
Sturmian word (slope (sqrt10-2)/3, intercept 1/3 up to the index shift rho -> rho-alpha). C-I3 predicts
the method works (B_N -> inf) for every kappa < phi^2 = 2.618; Bugeaud-Kim predicts failure for kappa > 2.50997."""
import numpy as np
from intuitionist_T013_window_game import word, best_margin
a=(10**.5-2)/3
for rho_name,rho in [("1/3-a",(1/3-a)%1),("1/3",1/3)]:
    for kappa in [2.40,2.45,2.50,2.52,2.55,2.60]:
        l=kappa/a
        row=[best_margin(word(a,rho,N),l,N//2) for N in (600,1200,2400,4800)]
        print(f"rho={rho_name:6s} kappa={kappa:.2f}: B_N at N=600,1200,2400,4800: "+"  ".join(f"{x:7.1f}" for x in row),flush=True)

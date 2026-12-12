"""Lemma W on the EXACT binomial chain (N=1e4, r=1): P_F(1<=|S_s|<=b) from the MC, versus rho^s b^kappa."""
import json, math
rho=0.564540; phi=(1+5**.5)/2; kappa=math.log(1/rho)/math.log(phi)
d=json.load(open('data/intuitionist_T016_mc_N10000_r1.json')); n=d['F']['n']
for b in ('10','100'):
    print("b=",b,"  s: P_F(1<=|S_s|<=b) [hits]  ratio to rho^s b^kappa")
    for s in range(6,36,3):
        h=d['F']['small'][b].get(str(s),0)
        print("   s=%2d  %.3e [%d]  ratio %.3f"%(s,h/n,h,(h/n)/(rho**s*int(b)**kappa) if h else float('nan')))

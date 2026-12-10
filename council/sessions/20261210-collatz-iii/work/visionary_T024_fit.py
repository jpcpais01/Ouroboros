# Fit of sup_xi |Phi_j(xi)| (3x+1: DP exact j<=15, MC beyond) and 5x+1 control, against the horizon law.
import math
from math import comb, log, exp, sqrt
H=lambda p: -p*math.log2(p)-(1-p)*math.log2(1-p)
eta=1-H(1/math.log2(3)); print("eta = 1-H(1/log2 3) = %.5f"%eta)
d3={6:.09611,8:.06089,10:.03828,12:.02646,14:.01913,15:.01628,20:.00899,25:.00522,28:.00390,30:.00315,32:.00278,36:.00194,40:.00138}
print(" j   sup       A: sup*j*3^(eta j)  B: sup*e^sqrt(j)  local loglog slope   P(Bin(r,1/2)>=j), r=round(j log2 3 -5.5)   sup/P")
ks=sorted(d3); prev=None
for j in ks:
    s=d3[j]; r=round(j*math.log2(3)-5.5); P=sum(comb(r,k) for k in range(j,r+1))/2**r
    sl='' if prev is None else "%.2f"%(log(prev[1]/s)/log(j/prev[0]))
    print(f"{j:3d} {s:.5f}   {s*j*3**(eta*j):.3f}            {s*exp(sqrt(j)):.3f}          {sl:>6}            {P:.3e}        {(s/P if P>0 else float("nan")):.3f}")
    prev=(j,s)
d5={8:.08340,12:.05716,16:.04478,20:.03687,24:.03149,27:.02846}
print("5x+1 control (eta_5 = 1-H(1/log2 5) <0: no large deviation):  j, sup, sup*j, local slope")
prev=None
for j in sorted(d5):
    s=d5[j]; sl='' if prev is None else "%.2f"%(log(prev[1]/s)/log(j/prev[0]))
    print(f"{j:3d} {s:.5f} {s*j:.3f} {sl}"); prev=(j,s)

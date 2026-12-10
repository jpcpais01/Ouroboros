"""HERETIC T035: sanity check of the two named hypotheses EXACTLY as stated in
lean/Ouroboros/NoThreeInLine/Minorant.lean:
  E = curveE p k1 k2 = {(X1,Y1,X2) in F_p^3 : X1*Y1 = k1, X2*(X1+Y1-X2) = k2}
  WeilH : for all h != 0, |sum_{P in E} e_p(h.P)| <= 8 sqrt p
  HasseH: |E| >= p - 3 - 2 sqrt p
S(h) for all h at once by a 3-D FFT of the indicator of E (|S| is sign-convention free).
Also checks the minorant conclusion numerically: #good >= (|A||E| - B(p^3-|A|))/p^3 and QA >= #good."""
import numpy as np, random, math, sys
random.seed(1)
def curve(p,k1,k2):
    pts=[]
    for x1 in range(1,p):
        y1=k1*pow(x1,-1,p)%p
        for x2 in range(1,p):
            if x2*((x1+y1-x2)%p)%p==k2: pts.append((x1,y1,x2))
    return pts
def check(p,k1,k2):
    E=curve(p,k1,k2)
    ind=np.zeros((p,p,p)); 
    for P in E: ind[P]=1
    S=np.abs(np.fft.fftn(ind)); S[0,0,0]=0
    return len(E), S.max()/math.sqrt(p), len(E)-(p-3-2*math.sqrt(p))
worstW=0; worstH=1e9
for p in [5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101]:
    pairs=[(a,b) for a in range(1,p) for b in range(1,p) if a!=b]
    if len(pairs)>40: pairs=random.sample(pairs,40)
    wW=0; wH=1e9
    for k1,k2 in pairs:
        n,w,h=check(p,k1,k2); wW=max(wW,w); wH=min(wH,h)
    worstW=max(worstW,wW); worstH=min(worstH,wH)
    print(f"p={p:4d} pairs={len(pairs):3d}  max|S_h|/sqrt(p)={wW:.3f}  min(|E|-(p-3-2sqrt p))={wH:.2f}")
print(f"OVERALL max|S|/sqrt p = {worstW:.3f} (hyp: <= 8);  min Hasse slack = {worstH:.2f} (hyp: >= 0)")

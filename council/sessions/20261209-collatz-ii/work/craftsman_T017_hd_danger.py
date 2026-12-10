# Heuristic "danger" of HD: expected number of cycles that COULD violate HD (min|x| > C b), i.e.
#   Danger(K,m) = sum_{b | D, b < X*(K,m)/C} E_b,   E_b = C(K,m) b / (K |D|)   (prob. D/b | S(w), w a word, /K rotations)
# (an upper-bound heuristic: it counts every cycle at such b, not only those with x_min > C b).
# The heuristic E_b is checked against complete censuses in craftsman_T017_hd_count.py / resonant census.
import sys, math
from mpmath import mp, mpf, log, exp, binomial
mp.dps=30
KMAX=int(sys.argv[1]); C=float(sys.argv[2]) if len(sys.argv)>2 else 17
tot=0; byK={}; top=[]
for K in range(2,KMAX+1):
    m0=int(K*math.log(2)/math.log(3))
    for direction in (range(m0,0,-1), range(m0+1,K)):
        for m in direction:
            d=K*math.log(2)-m*math.log(3)
            X=1/(3*math.expm1(d/m)) if d>0 else 1/(3*(-math.expm1(d/m)))
            if X<=C: break
            D=abs(2**K-3**m); B=int(X/C)
            s=sum(b for b in range(1,B+1,2) if b%3 and D%b==0)
            # log of C(K,m)/(K|D|)
            lE=math.lgamma(K+1)-math.lgamma(m+1)-math.lgamma(K-m+1)-math.log(K)-(math.log(D) if D.bit_length()<1000 else D.bit_length()*math.log(2)+math.log(D>>(D.bit_length()-60))-60*math.log(2))
            dang=s*math.exp(lE)
            tot+=dang; byK[K]=byK.get(K,0)+dang
            top.append((dang,K,m,round(X,1),s))
top.sort(reverse=True)
print(f"C={C}: total danger over K<={KMAX}: {tot:.4g}")
print("largest contributions (danger, K, m, X*, sum of admissible b):")
for t in top[:12]: print("  ",f"{t[0]:.3g}",t[1:])
for K0 in (12,20,50,100,200,500,1000,2000,3162):
    print(f"  danger from K>={K0}: {sum(v for k,v in byK.items() if k>=K0):.3g}")

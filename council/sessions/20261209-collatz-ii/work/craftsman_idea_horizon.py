# Local time of accelerated Collatz orbits per unit of ln, measured in a band [2^b, 2^(b+1)),
# for random starting m with B bits. Random model: 2/ln(4/3)=6.95212 per unit ln, i.e. 4.81884 visits per octave.
import random, math, sys
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def visits(B, b, N):
    lo, hi = 1<<b, 1<<(b+1); stop=1<<max(b-14,0); tot=0; tot2=0
    for _ in range(N):
        n = random.getrandbits(B) | (1<<(B-1))
        c=0
        while n >= stop and n>1:
            if lo <= n < hi: c+=1
            n = (3*n+1)>>1 if n&1 else n>>1
        tot+=c; tot2+=c*c
    m=tot/N; sd=math.sqrt(tot2/N-m*m)/math.sqrt(N)
    return m, sd
for B,b in [(400,330),(200,130),(120,50),(80,30),(60,30),(50,30),(45,30),(40,30),(36,30)]:
    m,sd=visits(B,b,20000)
    steps_before = (B-b)*math.log(2)*6.952
    print(f"start {B} bits, band 2^{b}: visits/octave = {m:.4f} +- {sd:.4f}  per ln = {m/math.log(2):.4f}   (fresh bits {B} vs ~steps to band {steps_before:.0f})")

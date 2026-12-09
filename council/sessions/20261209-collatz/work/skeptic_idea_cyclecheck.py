"""Check: every cycle found for x->(3x+d)/2 , x/2 (type (K steps, m odd steps)) has d*x_min*(2^K-3^m) = d*S(v) ... i.e.
x = d*S(v)/(2^K-3^m); report D=2^K-3^m and gcd(D,d). Plus entropy margin for cycle counting heuristic."""
import math
data={5:[(1,3,1),(19,5,3),(23,5,3),(187,27,17),(347,27,17)],7:[(5,4,2)],11:[(1,6,2),(13,14,8)],
      13:[(1,4,1),(131,24,15),(211,8,5),(227,8,5)],17:[(1,7,2),(23,31,18)],19:[(5,11,5)],23:[(5,5,2),(7,5,2),(41,43,26)],25:[(7,16,8),(17,8,4)]}
for d,L in data.items():
    for x,K,m in L:
        # NB: cycles listed with length counted in accelerated steps (odd step = (3x+d)/2 counts once)
        Ktot=K; D=2**Ktot-3**m
        print(f"3x+{d}: cycle min {x}, K={Ktot}, m={m}, D=2^K-3^m={D}, gcd(D,{d})={math.gcd(D,d)}, D/gcd={D//math.gcd(D,d)}")
p=math.log(2)/math.log(3); H=-p*math.log2(p)-(1-p)*math.log2(1-p)
print("p=log2/log3=",p," H(p)=",H," margin 1-H=",1-H)

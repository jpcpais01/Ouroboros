# VISIONARY, opening idea round: Collatz over F_2[x] ("carry-free twin").
# Polynomials over F_2 encoded as ints (bit i = coeff of x^i).
# T_g(f) = f/x if f(0)=0 ; (g*f + 1)/x if f(0)=1   (accelerated; requires g(0)=1)
# g = x+1 is the twin of 3n+1 (x<->2, x+1<->3, XOR<->ADD).
import sys
def clmul(a,b):
    r=0
    while b:
        if b&1: r^=a
        a<<=1; b>>=1
    return r
def T(f,g):
    if f&1==0: return f>>1
    return (clmul(g,f)^1)>>1
def run(g, D, cap_deg=None):
    if cap_deg is None: cap_deg = 8*D+64
    cycles=set(); maxgrow=0; esc=0; steps_max=0
    for f in range(1,1<<(D+1)):
        seen={}; x=f; t=0; d0=f.bit_length()
        while x not in seen:
            seen[x]=t; x=T(x,g); t+=1
            if x.bit_length()>cap_deg: esc+=1; break
            maxgrow=max(maxgrow,x.bit_length()-d0)
        else:
            # record cycle by its minimal element
            c=[x]; y=T(x,g)
            while y!=x: c.append(y); y=T(y,g)
            cycles.add(min(c)); steps_max=max(steps_max,seen[x])
    return cycles,maxgrow,esc,steps_max
if __name__=="__main__":
    for name,g in [("x+1  (twin of 3n+1)",0b11),("x^2+1 (twin of 5n+1)",0b101),("x^2+x+1 (twin of 7n+1)",0b111),("x^3+x+1 (11n+1)",0b1011)]:
        for D in [8,12,16]:
            cyc,mg,esc,sm=run(g,D)
            print(f"g={name:26s} deg f<={D:2d}: cycles(min elts)={sorted(cyc)[:8]}{'...' if len(cyc)>8 else ''} #cycles={len(cyc)} max deg growth={mg} escaped(cap)={esc} max preperiod={sm}")

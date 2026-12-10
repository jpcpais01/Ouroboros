# SCHOLAR T032: lift a synchronous window into a prescribed basin B(y) (y=7, 3 not| y):
# if T^K(s+r)=z with common odd count m for r<H, then T^K(s+2^K t+r)=z+3^m t; choose t with z+3^m t=2^j y
# (2 is a primitive root mod 3^m, j found by discrete log), then the whole lifted window lies in B(y).
from sympy.ntheory import discrete_log
def T(x): return (3*x+1)//2 if x&1 else x//2
def traj(n,K):
    o=0
    for _ in range(K):
        if n&1:o+=1
        n=T(n)
    return n,o
def sync(n):
    x,y,ox,oy=n,n+1,0,0
    for _ in range(3000):
        if x==y: return ox==oy
        if x<=2 and y<=2: return False
        if x&1: ox+=1
        if y&1: oy+=1
        x,y=T(x),T(y)
    return False
# smallest-m long window below 2*10^4
best=None; run=0
for n in range(3,20000):
    if sync(n): run+=1
    else:
        if run>=12:
            s,H=n-run,run+1
            K=1
            while len({traj(s+r,K) for r in range(H)})>1: K+=1
            z,m=traj(s,K)
            if best is None or m<best[3]: best=(s,H,K,m,z)
        run=0
s,H,K,m,z=best
print(f"window [{s},{s+H}) length {H}: all meet at step K={K}, value z={z}, common odd count m={m}")
y=7; M=3**m
j=discrete_log(M,(z*pow(y,-1,M))%M,2)
order=2*3**(m-1)
while 2**j*y<z: j+=order
t=(2**j*y-z)//M; N=s+2**K*t
ok=0
for r in range(H):
    n=N+r; steps=0
    while n!=y and n>2: n=T(n); steps+=1
    ok+=(n==y)
print(f"y={y}: j={j}, lifted window start N = s + 2^K t has {N.bit_length()} bits; {ok}/{H} elements visit y")

"""VISIONARY: choreography selection rule check. Figure-eight class w8=[x,y^-1] (Suvakov abAB, a->x, b->y^-1).
Search g in SL(2,Z), entries |.|<=6, with g^3 = +-w8 (equality in PSL(2,Z), i.e. up to conjugacy we just test w8 itself
and also conjugates by small matrices)."""
import itertools, numpy as np
def mul(A,B): return ((A[0][0]*B[0][0]+A[0][1]*B[1][0],A[0][0]*B[0][1]+A[0][1]*B[1][1]),(A[1][0]*B[0][0]+A[1][1]*B[1][0],A[1][0]*B[0][1]+A[1][1]*B[1][1]))
def inv(A): return ((A[1][1],-A[0][1]),(-A[1][0],A[0][0]))
x=((1,2),(0,1)); y=((1,0),(-2,1)); X=inv(x); Y=inv(y)
w8=mul(mul(x,Y),mul(X,y))   # a b A B with a=x, b=y^-1 -> x y^-1 x^-1 y
print("w8 =",w8,"trace",w8[0][0]+w8[1][1])
neg=lambda A:((-A[0][0],-A[0][1]),(-A[1][0],-A[1][1]))
R=range(-6,7); sols=[]
for a,b,c,d in itertools.product(R,R,R,R):
    if a*d-b*c!=1: continue
    g=((a,b),(c,d)); g3=mul(g,mul(g,g))
    if g3==w8 or g3==neg(w8): sols.append(g)
print("cube roots of w8 in PSL(2,Z):",sols)
for g in sols:
    gm=tuple(tuple(e%2 for e in r) for r in g)
    print(g,"trace",g[0][0]+g[1][1],"mod 2:",gm)

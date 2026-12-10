r"""VISIONARY T00x: modular-group (PSL(2,Z)) invariants of the Suvakov-Dmitrasinovic orbits.
Shape sphere minus collisions = C\{0,1} (lambda=(q3-q1)/(q2-q1)) = H/Gamma(2); F2=<x,y> with
x=[[1,2],[0,1]], y=[[1,0],[-2,1]], xy parabolic (loops around the three punctures).
Suvakov convention: a, B, aB are single-puncture loops  =>  a->x, b->y^{-1}.
"""
import numpy as np, re, math
X=np.array([[1,2],[0,1]],dtype=object); Y=np.array([[1,0],[-2,1]],dtype=object)
Xi=np.array([[1,-2],[0,1]],dtype=object); Yi=np.array([[1,0],[2,1]],dtype=object)
MAT={'a':X,'A':Xi,'b':Yi,'B':Y}
def expand(w):
    # expand notation like (ab)2(AB)2, b2, ((ab)2(AB)2)6
    w=w.replace(' ','')
    def rep(s):
        while True:
            m=re.search(r'\(([abAB]*)\)(\d+)',s)
            if m: s=s[:m.start()]+m.group(1)*int(m.group(2))+s[m.end():]; continue
            m=re.search(r'([abAB])(\d+)',s)
            if m: s=s[:m.start()]+m.group(1)*int(m.group(2))+s[m.end():]; continue
            s2=re.sub(r'\(([abAB]*)\)',r'\1',s)
            if s2==s: return s
            s=s2
    return rep(w)
def reduce_cyc(w):
    inv={'a':'A','A':'a','b':'B','B':'b'}; st=[]
    for c in w:
        if st and st[-1]==inv[c]: st.pop()
        else: st.append(c)
    while len(st)>1 and st[0]==inv[st[-1]]: st=st[1:-1]
    return ''.join(st)
def mat(w):
    M=np.array([[1,0],[0,1]],dtype=object)
    for c in w: M=M.dot(MAT[c])
    return M
def syz(w):
    S={'a':'12','A':'21','b':'32','B':'23'}
    s=''.join(S[c] for c in w); st=[]
    for c in s:
        if st and st[-1]==c: st.pop()
        else: st.append(c)
    while len(st)>1 and st[0]==st[-1]: st=st[1:-1]
    return ''.join(st)
data=[("M8 figure-eight",None,None,6.32591398,"abAB",-1.28706),
("I.A.1 butterfly I",0.30689,0.12551,6.2356,"(ab)2(AB)2",None),
("I.A.2 butterfly II",0.39295,0.09758,7.0039,"(ab)2(AB)2",None),
("I.A.3 bumblebee",0.18428,0.58719,63.5345,"(b2(ABab)2A2(baBA)2ba)(B2(abAB)2a2(BAba)2BA)",None),
("I.B.1 moth I",0.46444,0.39606,14.8939,"ba(BAB)ab(ABA)",None),
("I.B.2 moth II",0.43917,0.45297,28.6703,"(abAB)2A(baBA)2B",None),
("I.B.3 butterfly III",0.40592,0.23016,13.8658,"(ab)2(ABA)(ba)2(BAB)",None),
("I.B.4 moth III",0.38344,0.37736,25.8406,"(babABA)2a(abaBAB)2b",None),
("I.B.5 goggles",0.08330,0.12789,10.4668,"(ab)2ABBA(ba)2BAAB",None),
("I.B.6 butterfly IV",0.350112,0.07934,79.4759,"((ab)2(AB)2)6A((ba)2(BA)2)6B",None),
("I.B.7 dragonfly",0.08058,0.58884,21.2710,"(b2(ABabAB))(a2(BAbaBA))",None),
("II.B.1 yarn",0.55906,0.34919,55.5018,"(babABabaBA)3",None),
("II.C.2a yin-yang I",0.51394,0.30474,17.3284,"(ab)2(ABA)ba(BAB)",None),
("II.C.2b yin-yang I",0.28270,0.32721,10.9626,"(ab)2(ABA)ba(BAB)",None),
("II.C.3a yin-yang II",0.41682,0.33033,55.7898,"(abaBAB)3(abaBAbab)(ABAbab)3(AB)2",None),
("II.C.3b yin-yang II",0.41734,0.31310,54.2076,"(abaBAB)3(abaBAbab)(ABAbab)3(AB)2",None)]
rows=[]
print(f"{'orbit':22s} {'L':>3s} {'Ns':>3s} {'|tr|':>22s} {'ell_hyp':>8s} {'tau':>8s} {'tau/ell':>7s} {'tau/L':>6s} {'tau/Ns':>6s}")
for name,p1,p2,T,w,E in data:
    ww=reduce_cyc(expand(w)); M=mat(ww); tr=abs(M[0,0]+M[1,1])
    if E is None: E=3*(p1*p1+p2*p2)-2.5
    tau=T*abs(E)**1.5; ell=2*math.acosh(tr/2); L=len(ww); Ns=len(syz(ww))
    rows.append((name,L,Ns,ell,tau))
    print(f"{name:22s} {L:3d} {Ns:3d} {tr:22d} {ell:8.3f} {tau:8.3f} {tau/ell:7.3f} {tau/L:6.3f} {tau/Ns:6.3f}")
r=np.array([[x[1],x[2],x[3],x[4]] for x in rows],dtype=float)
for j,nm in enumerate(['L','Ns','ell']):
    xx=r[:,j]; yy=r[:,3]
    k=(xx@yy)/(xx@xx); res=yy-k*xx
    print(f"fit tau = k*{nm}: k={k:.4f}, rms rel err={np.sqrt(np.mean((res/yy)**2)):.4f}, max rel={np.max(abs(res/yy)):.4f}")

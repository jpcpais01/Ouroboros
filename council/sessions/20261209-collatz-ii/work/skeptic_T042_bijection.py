# Skeptic T042: audit of Architect T026 §3(a): for a non-periodic a, the endpoint map
# {admissible backward words from a} -> B(a) is a bijection.  T(n)=n/2 even, (3n+1)/2 odd.
# Check: (1) all words of length <= L have distinct endpoints (injectivity);
#        (2) every endpoint e satisfies T^len(e) = a (word is admissible / lands in B(a));
#        (3) every n <= X with T^k n = a for some k <= L is an endpoint (surjectivity, truncated).
# Control: periodic a (1, 2) must FAIL injectivity.
import sys
def T(n): return n//2 if n%2==0 else (3*n+1)//2
def words(a, L):
    layer=[a]; ends={a:0}; nwords=1; dup=0
    for k in range(1,L+1):
        nxt=[]
        for y in layer:
            ch=[2*y]
            if y%3==2: ch.append((2*y-1)//3)
            for c in ch:
                nwords+=1
                if c in ends: dup+=1
                else: ends[c]=k
                nxt.append(c)
        layer=nxt
    return nwords, ends, dup
def check(a, L, X):
    nw, ends, dup = words(a, L)
    bad_adm = sum(1 for e,k in ends.items() if (lambda e,k: [e:=T(e) for _ in range(k)] and e)(e,k)!=a and k>0)
    miss=0; hits=0
    for n in range(1, X+1):
        m=n
        for k in range(L+1):
            if m==a:
                hits+=1
                if n not in ends: miss+=1
                break
            m=T(m)
    return nw, len(ends), dup, bad_adm, hits, miss
L=int(sys.argv[1]) if len(sys.argv)>1 else 30; X=int(sys.argv[2]) if len(sys.argv)>2 else 200000
print(f"L={L} X={X}")
for a in [1,2,5,7,10,16,23,40,4616,27]:
    print(a, "words=%d distinct_ends=%d dup=%d nonadmissible=%d hits<=X=%d missing=%d"%check(a,L,X))

# VISIONARY T017: additive energy E(S)=#{a+b=c+d} of the twin solutions (group F_2^k x F_2^k, + = XOR), vs |S|^3
import ast, collections, random
def energy(S):
    r=collections.Counter((a[0]^b[0],a[1]^b[1]) for a in S for b in S)
    return sum(v*v for v in r.values())
for f in ['visionary_T017_twin_coset_k5.out','visionary_T017_twin_coset_k6.out']:
    for line in open(f):
        if line.startswith('FOUND'):
            S=ast.literal_eval(line.split('S=')[1].strip()); n=max(max(p) for p in S)+1; N=len(S)
            # random 2-regular comparison: two random permutations (may overlap; fine for a ballpark)
            R=set()
            while len(R)<N:
                R=set(); p1=list(range(n)); p2=list(range(n)); random.shuffle(p1); random.shuffle(p2)
                R={(x,p1[x]) for x in range(n)}|{(x,p2[x]) for x in range(n)}
            print(f"n={n} |S|={N}: E(S)/|S|^3 = {energy(S)/N**3:.3f}   random 2-regular: {energy(R)/N**3:.4f}")

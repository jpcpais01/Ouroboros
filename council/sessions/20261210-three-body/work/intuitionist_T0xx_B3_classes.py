# Free homotopy classes in the pants as cyclic lists of segments (a, b, h): from arc a to arc b in hemisphere h
# (h alternates).  The group G^ = (S3 x <m>) x <time reversal> (order 24) acts:
#   3-cycle: relabel, hemispheres kept;  transposition (ij): relabel + flip hemispheres (rotation by pi about E_k axis);
#   m: flip hemispheres;  reversal: reverse the list, (a,b,h) -> (b,a,h).
# Stab(c) = elements mapping the cyclic list to a rotation of itself.  Also: pass/turn structure and CF digits.
import itertools
PERMS = list(itertools.permutations(range(3)))
def sign(p): return 1 if sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3)) % 2 == 0 else -1
def segs(s):
    n = len(s); return [(s[i], s[(i+1) % n], i % 2) for i in range(n)]
def act(S, p, mirror, rev):
    flip = (sign(p) == -1) ^ mirror
    T = [(p[a], p[b], h ^ flip) for (a, b, h) in S]
    if rev: T = [(b, a, h) for (a, b, h) in reversed(T)]
    return T
def rotations(S): return [S[k:] + S[:k] for k in range(len(S))]
def stab(s):
    S = segs(s); R = rotations(S); out = []
    for p in PERMS:
        for mirror in (0, 1):
            for rev in (0, 1):
                if act(S, p, mirror, rev) in R: out.append((p, mirror, rev))
    return out
def digits(s):
    n = len(s); turn = [s[(i-1) % n] == s[(i+1) % n] for i in range(n)]
    # blocks of segments sharing a vertex: segment i = (s_i -> s_{i+1}); a new block starts at segment i if position i is a pass
    starts = [i for i in range(n) if not turn[i]]
    if not starts: return None
    d = [((starts[(k+1) % len(starts)] - starts[k]) % n) or n for k in range(len(starts))]
    return d, starts
def nonstutter_cyclic(n):
    for s in itertools.product(range(3), repeat=n):
        if s[0] != 0: continue
        if all(s[i] != s[(i+1) % n] for i in range(n)): yield s
if __name__ == '__main__':
    for n in (6, 8, 10):
        seen = set(); trivial = []
        for s in nonstutter_cyclic(n):
            key = min(tuple(x) for x in rotations(segs(s)))
            if key in seen: continue
            seen.add(key)
            st = stab(s); dg = digits(s)
            if dg is None: continue
            if len(st) == 1: trivial.append((s, dg[0]))
        print(f"n={n}: {len(seen)} classes (up to rotation), {len(trivial)} with trivial stabiliser")
        for s, d in trivial[:6]: print("   ", ''.join(map(str, s)), "digits", d)
    s = (0, 1, 0, 1, 2, 0, 2, 1, 2, 1)
    print("eight 012012 stab size:", len(stab((0, 1, 2, 0, 1, 2))))

# Free-range MRT: when 3^o < 2^j, can the additive term c_j <= 2^j((3/2)^o - 1) (drop_bound)
# rescue T^j a >= a for a >= 2^j?  Needs (2^j - 3^o) * 2^j <= 2^j((3/2)^o - 1), i.e. 2^j - 3^o <= 1.5^o - 1.
# Exact integer check for the largest o with 3^o < 2^j (worst case), j <= 3000.
from fractions import Fraction
bad=[]
for j in range(1,3001):
    o=0
    while 3**(o+1) < 2**j: o+=1
    if 3**o >= 2**j: continue
    gap = 2**j - 3**o
    # compare gap with (3/2)^o - 1 = (3^o - 2^o)/2^o
    if gap * 2**o <= 3**o - 2**o: bad.append((j,o))
print("near-tie failures (a>=2^j could be rescued):", bad[:20], "count", len(bad))

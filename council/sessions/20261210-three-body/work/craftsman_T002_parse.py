"""Parse Li & Liao 2017 (arXiv:1705.00527v4) supplementary tables:
695 planar equal-mass zero-angular-momentum periodic orbits with isosceles-collinear ICs:
r1=(-1,0)=-r2, v1=v2=(v1,v2), r3=0, v3=-2(v1,v2), G=m=1.
Output: work/data/liliao2017.json with class, number, v1, v2, T, Tstar, Lf, word."""
import re, json, sys, os
here = os.path.dirname(os.path.abspath(__file__))
L = open(os.path.join(here, 'data/liliao2017_arxiv1705.00527v4.txt')).read().split('\n')
# locate sections
def idx(pat):
    return next(i for i, l in enumerate(L) if pat in l)
p0 = idx('Table S. XVII.'); w0 = idx('Table S. XXXI.')
cls_re = re.compile(r'^\s*(I{1,2}\.[ABC])i\.c\.\s*$')
params = {}
cur = None
for l in L[p0:w0]:
    m = cls_re.match(l)
    if m: cur = m.group(1); continue
    m = re.match(r'^\s*(\d+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+([\d.]+)\s+([\d.]+)\s+(\d+)\s*$', l)
    if m and cur:
        n = int(m.group(1))
        params[(cur, n)] = dict(cls=cur, num=n, v1=float(m.group(2)), v2=float(m.group(3)),
                                T=float(m.group(4)), Tstar=float(m.group(5)), Lf=int(m.group(6)))
        cur = None
words = {}
cur = None; key = None
for l in L[w0:]:
    m = cls_re.match(l)
    if m: cur = m.group(1); key = None; continue
    m = re.match(r'^\s*(\d+)\s+([abAB]+)\s*$', l)
    if m and cur:
        key = (cur, int(m.group(1))); words[key] = m.group(2); cur = None; continue
    m = re.match(r'^\s*([abAB]+)\s*$', l)
    if m and key is not None:
        words[key] += m.group(1); continue
out = []
for k, p in params.items():
    p = dict(p); p['word'] = words.get(k)
    out.append(p)
out.sort(key=lambda p: (p['cls'], p['num']))
bad = [p for p in out if p['word'] is None or len(p['word']) != p['Lf']]
print('params', len(params), 'words', len(words), 'mismatch Lf vs len(word):', len(bad))
for p in bad[:20]: print(p['cls'], p['num'], p['Lf'], None if p['word'] is None else len(p['word']))
json.dump(out, open(os.path.join(here, 'data/liliao2017.json'), 'w'), indent=0)

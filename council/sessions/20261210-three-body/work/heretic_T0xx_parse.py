# Parse Li-Liao 2017 (arXiv:1705.00527v4) tables (r1=(-1,0)=-r2, r3=0, v1=v2=(v1,v2), v3=-2(v1,v2), G=m=1):
# v1, v2, T, T*, L_f and the free-group words. Input: arXiv TeX source. Output: heretic_liao2017.csv
import re, sys, csv
src = sys.argv[1] if len(sys.argv) > 1 else '/tmp/hdl/liao2017.tex'
t = open(src, encoding='latin-1').read()
num = r'\s*(-?\d+\.\d+)\s*'
ic = {}
for m in re.finditer(r'(I+\.[ABC])\$\^\{i\.c\.\}_\{(\d+)\}\$\s*&' + num + '&' + num + '&' + num + '&' + num + r'&\s*(\d+)\s*\\\\', t):
    ic[(m.group(1), int(m.group(2)))] = (float(m.group(3)), float(m.group(4)), float(m.group(5)), float(m.group(6)), int(m.group(7)))
words = {}
lab = re.compile(r'(I+\.[ABC])\$\^\{i\.c\.\}_\{(\d+)\}\$\s*&\s*(?=[abAB])')
for m in lab.finditer(t):
    rest = t[m.end():]
    stop = re.search(r'\n\s*(?:I+\.[ABC]\$|\\(?!\\))', rest)   # next row label or a TeX command line
    seg = rest[:stop.start()] if stop else rest
    wd = re.sub(r'(\\\\|&|\s)', '', seg)
    assert re.fullmatch(r'[abAB]+', wd), (m.group(1), m.group(2), seg[:80])
    words[(m.group(1), int(m.group(2)))] = wd
keys = sorted(set(ic) & set(words))
print(len(ic), 'rows;', len(words), 'words;', len(keys), 'matched')
bad = [k for k in keys if len(words[k]) != ic[k][4]]
print('L_f mismatches:', bad[:5], len(bad))
with open('heretic_liao2017.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['cls', 'n', 'v1', 'v2', 'T', 'Tstar', 'Lf', 'word'])
    for k in keys:
        w.writerow([k[0], k[1], *ic[k], words[k]])

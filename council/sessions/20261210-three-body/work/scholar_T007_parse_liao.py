# Parse Li-Liao 2017 (arXiv 1705.00527v4) equal-mass, L=0 table (T, T*, L_f) and join
# with the free-group words from github.com/sjtu-liao/three-body (three-body-free-group-word.md).
# Usage: python3 -I scholar_T007_parse_liao.py <tex> <words.md> <out.csv>
import re, sys, csv
tex, md, out = sys.argv[1:4]
rows = {}
pat = re.compile(r'^\s*(I+\.[A-C])\$\^\{i\.c\.\}_\{(\d+)\}\$\s*&\s*([-\d.]+)\s*&\s*([-\d.]+)\s*&\s*([-\d.]+)\s*&\s*([-\d.]+)\s*&\s*(\d+)')
for line in open(tex, encoding='utf8', errors='replace'):
    m = pat.match(line)
    if m:
        cl, n, v1, v2, T, Ts, Lf = m.groups()
        rows[(cl, int(n))] = dict(cls=cl, n=int(n), v1=float(v1), v2=float(v2), T=float(T), Tstar=float(Ts), Lf=int(Lf))
txt = open(md, encoding='utf8').read()
wpat = re.compile(r'<th>(I+\.[A-C])<sup>.*?>(\d+)</sub></th>\s*<td>([abAB]+)</td>', re.S)
words = {(c, int(n)): w for c, n, w in wpat.findall(txt)}
print('table rows', len(rows), 'words', len(words))
with open(out, 'w', newline='') as f:
    wr = csv.writer(f); wr.writerow(['cls','n','v1','v2','T','Tstar','Lf','word'])
    k = 0
    for key in sorted(rows):
        if key in words:
            r = rows[key]; w = words[key]
            if len(w) != r['Lf']: print('Lf mismatch', key, len(w), r['Lf'])
            wr.writerow([r['cls'], r['n'], r['v1'], r['v2'], r['T'], r['Tstar'], r['Lf'], w]); k += 1
print('joined', k)

# Parse Li-Jing-Liao 2018 (arXiv:1709.04775, PASJ 70:64) unequal-mass catalogue:
#  v1,v2,T,T*,Lf from the arXiv TeX source (Tables S I-XXIX), words from github sjtu-liao/three-body
#  (three-body-unequal-mass-free-group-word.md). Joined on (class, number, m3).
# usage: python3 craftsman_T018_parse_unequal.py <tex> <md>   -> work/data/liao2018_unequal_mass.csv
import re, sys, csv
tex, md = sys.argv[1], sys.argv[2]
W = __file__.rsplit('/', 1)[0]
num = {}
for line in open(tex):
    m = re.match(r'\s*(I+\.[A-D])\$_\{(\d+)\}\^\{i\.c\.\}\$\(([\d.]+)\)\s*&\s*([-\d.]+)\s*&\s*([-\d.]+)\s*&\s*([-\d.]+)\s*&\s*([-\d.]+)\s*&\s*(\d+)', line)
    if m:
        k = (m.group(1), int(m.group(2)), m.group(3))
        num.setdefault(k, m.groups()[3:])
s = open(md).read()
words = {}
for h, w in re.findall(r'<th>(.*?)</th>\s*<td>(.*?)</td>', s, re.S):
    c = re.match(r'(I+\.[A-D])', h).group(1); n = int(re.search(r'margin-left:-15px">(\d+)</sub>', h).group(1))
    m3 = re.search(r'\(([\d.]+)\)', h).group(1)
    words[(c, n, m3)] = re.sub(r'\s+', '', w)
keys = sorted(set(num) & set(words), key=lambda k: (float(k[2]), k[0], k[1]))
print('numeric rows', len(num), 'words', len(words), 'joined', len(keys))
bad = 0
with open(W + '/data/liao2018_unequal_mass.csv', 'w', newline='') as f:
    wr = csv.writer(f); wr.writerow(['cls', 'n', 'm3', 'v1', 'v2', 'T', 'Tstar', 'Lf', 'word'])
    for k in keys:
        v1, v2, T, Ts, Lf = num[k]; w = words[k]
        bad += (len(w) != int(Lf))
        wr.writerow([k[0], k[1], k[2], v1, v2, T, Ts, Lf, w])
print('len(word)!=Lf in', bad, 'rows')

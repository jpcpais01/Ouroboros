# Parse Hristov et al. databases: 821 figure-eight satellites (arXiv:2203.02793, db2.fmi.uni-sofia.bg/3body821)
# and 462 trivial choreographies (arXiv:2210.00594, db2.fmi.uni-sofia.bg/3bodychor462).
# usage: python3 craftsman_T018_parse_sofia.py <dir with the html + digits files>
# Writes work/data/sofia_sat821.csv and work/data/sofia_chor462.csv (vx, vy, T, T* to 30 digits; k; stable; choreo).
import re, sys, csv
D = sys.argv[1]; W = __file__.rsplit('/', 1)[0]
def table(html, ncols):
    s = open(html, errors='replace').read()
    rows = re.findall(r'<tr>(.*?)</tr>', s, re.S)
    out = []
    for r in rows:
        cells = [re.sub(r'<[^>]+>', '', c).strip() for c in re.findall(r'<td[^>]*>(.*?)</td>', r, re.S)]
        if cells and cells[0].isdigit(): out.append(cells)
    return out
for name, html, dig, kind in [('sat821', 'http___db2.fmi.uni-sofia.bg_3body821_.html', 'sat821_digits150.txt', 'sat'),
                               ('chor462', 'http___db2.fmi.uni-sofia.bg_3bodychor462_.html', 'chor462_digits180.txt', 'chor')]:
    tab = table(D + '/' + html, 0)
    nums = [l.split() for l in open(D + '/' + dig) if l.strip()]
    print(name, 'table rows', len(tab), 'numeric rows', len(nums), 'example', tab[0])
    with open(W + f'/data/sofia_{name}.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['N', 'vx', 'vy', 'T', 'Tstar', 'k', 'stable', 'choreo'])
        for t, x in zip(tab, nums):
            if kind == 'sat': N, k, st, ch = t[0], t[3], t[4] == 'Yes', t[5] == 'Yes'
            else: N, k, st, ch = t[0], t[3], t[4] == 'Yes', True
            w.writerow([N] + [('%.30e' % 0 if False else x_[:34] + x_[x_.index('e'):]) for x_ in x[:4]] + [k, int(st), int(ch)])

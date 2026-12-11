# HERETIC T036 (stand-behind round): recompute every number of writeup.md §5-§6 that is a
# formula of Theorem T applied to the tumbling tensor, from the certified centres of Theorem E.
from mpmath import mp, mpf, sqrt
mp.dps = 40
chi = mpf('-14.36405130590127019112048363')
bs  = mpf('1.4600127764692630555300545035170')
bl  = mpf('-3.9348515313551817621524487540837')
print("order chi < bl < 0 < bs :", chi < bl < 0 < bs)
# (f)/B1: vertical pair of the planar family, per theta^2
K3 = (1 - bs/chi)*(1 - bl/chi)
print("B1  phi_v^2/theta^2      =", mp.nstr(K3, 20), "  writeup 0.799862109580287945")
print("B1  phi_v/|theta|        =", mp.nstr(sqrt(K3), 20), "  writeup 0.894350104590080509")
# (e)/B2: long axis (middle eigenvalue): rate per unit L*, per unit angle
lam = sqrt((bs - bl)*(bl - chi))
print("B2  rate per L*          =", mp.nstr(lam, 20), "  writeup 7.5009411158")
print("B2  rate per angle       =", mp.nstr(lam/abs(bl), 20), "  writeup 1.906283135726852813")
# short axis (maximum): elliptic angle per |theta|
ang = sqrt((bs - bl)*(bs - chi))/abs(bs)
print("B2  short-axis angle/|th| =", mp.nstr(ang, 20), "  writeup 6.32838107472519032")
# signs of det E_i
for name, b, o1, o2 in (("chi", chi, bs, bl), ("long", bl, bs, chi), ("short", bs, bl, chi)):
    print("det E (%5s) = %s" % (name, mp.nstr((b-o1)*(b-o2), 12)))
# §5.7: the eight at masses (1.02,1,0.97): s/theta^2 on the three axes
b = [mpf('-23.3020'), mpf('-3.7433'), mpf('1.1637')]
for i in range(3):
    j, k = [x for x in range(3) if x != i]
    print("three-mass eight, axis b=%8s : s/theta^2 = %s" % (mp.nstr(b[i], 6), mp.nstr((1-b[j]/b[i])*(1-b[k]/b[i]), 6)))
print("   writeup: 0.88128, -6.8494, 88.653")
# §5.8 item 2: I.B_1 branch points L_i/delta = chi/(chi-b_i), equal-mass tensor
chiB, b1, b2 = mpf('11.829'), mpf('-4.0335'), mpf('-2.1122')
print("I.B_1 branch points / delta:", mp.nstr(chiB/(chiB-b1), 6), mp.nstr(chiB/(chiB-b2), 6), "  writeup 0.74573, 0.84850")
# §9.5: tr B < 0 implies neg B >= 1, not conversely
print("H1 remark: B = diag(5,-1) has neg B = 1 and tr B = 4 > 0  => 'equivalently' in §9.5 is wrong")

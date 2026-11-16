import random, sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from indep_core import sym_next, num_next, val
random.seed(12345)
tested = 0; mism = 0; neg = 0
for trial in range(20000):
    c = random.randrange(10); e = random.randrange(2)
    z = []
    for j in range(10):
        a = random.choice([0, 0, 0, 1, 2]); b = random.randrange(-3, 4) if a else random.randrange(0, 3)
        z.append((a, b))
    try:
        img, need = sym_next(tuple(z), c, e)
    except AssertionError:
        neg += 1; continue
    t0 = max(need, max([(-b + a - 1)//a if a else 0 for a, b in z] + [0]))
    for t in range(t0, t0 + 6):
        zt = tuple(val(x, t) for x in z)
        if min(zt) < 0 or sum(zt) == 0: continue
        tested += 1
        if num_next(zt, c, e) != tuple(val(x, t) for x in img):
            mism += 1
            if mism < 5: print('MISMATCH', c, e, z, t, img, need)
print('tested', tested, 'mismatches', mism, 'rejected', neg)
# negative control: a wrong target must be rejected
from indep_core import check_edge
s = ((0,0),(0,1),(0,0),(0,0),(0,0),(0,1),(0,0),(0,1),(0,1),(1,-4))   # c=9 even fixed ray from certificate
check_edge(s, s, 9, 0, 5, 'true identity')
bad = list(s); bad[5] = (0, 2); bad[4] = (0, -1+1)
try:
    check_edge(s, tuple(bad), 9, 0, 5, 'false identity'); print('NEGATIVE CONTROL FAILED')
except AssertionError as ex:
    print('negative control correctly rejected:', str(ex)[:60])

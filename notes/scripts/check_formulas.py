#!/usr/bin/env python3
"""Exhaustive checks of the column formulas used in notes/structural-analysis.md.

  Theorem 3.1  shift transfer: if F_c(x) has no digit 9 then Q(F_{c+1}(x)) = Q(F_c(x));
               if F_c(x) has no digit 0 then Q(F_{c-1}(x)) = Q(F_c(x))
  Theorem 2.2  output histogram in all three regimes (A: v_max > c > v_min,
               B: v_max <= c, C: v_min >= c and v_max > c)
  Prop. 5.1    where zero digits come from, in each regime:
               A: B2 at d = c-1, B6 at d = 10-c
               B: the unborrowed run d = c (B3), B6 at d = 10-c
               C: B6 at d = 10-c (possibly one column late when e = 0 and
                  v_min = 10-c), the middle column (c = 1, e = 1), the first high
                  column when e = 0 and v_min = 11-c
               and at most two zeros whenever v_max > c.
Usage: check_formulas.py [M]   (all states with 1 <= m <= M, default 7)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "independent-checks")]
import itertools
from indep_core import realize, F, Q
from columns import columns
from fixed_point_solver import hist_A, hist_B, hist_C, boundary, mirror

M = int(sys.argv[1]) if len(sys.argv) > 1 else 7
cnt = {k: 0 for k in ('shift', 'shift_bad', 'A', 'A_bad', 'B', 'B_bad', 'C', 'C_bad',
                      'zeros', 'zero_bad', 'maxzero_vmax_gt_c')}

def zero_ok(regime, c, e, z, d, tag, vmin):
    if regime == 'A':
        return (tag == 'B2' and d == c - 1) or (tag == 'B6' and d == 10 - c)
    if regime == 'B':
        return (tag == 'B3' and d == c) or (tag == 'B6' and d == 10 - c)
    return ((tag == 'B6' and d == 10 - c) or (tag == 'Mid' and c == 1 and e == 1)
            or (tag == 'Hb' and e == 0 and d == vmin == 11 - c))

for m in range(1, M + 1):
    for comb in itertools.combinations_with_replacement(range(10), m):
        z = [0] * 10
        for v in comb: z[v] += 1
        if sum(z[1:]) == 0: continue
        for e in (0, 1):
            x = realize(tuple(z), e)
            outs = {c: F(x, c) for c in range(10)}
            for c in range(10):
                y = outs[c]
                if c < 9 and '9' not in y:
                    cnt['shift'] += 1; cnt['shift_bad'] += Q(outs[c + 1]) != Q(y)
                if c > 0 and '0' not in y:
                    cnt['shift'] += 1; cnt['shift_bad'] += Q(outs[c - 1]) != Q(y)
                if c == 0: continue
                vmax, vmin, vf, vg = boundary(z, c)
                s = mirror(z)
                real = [0] * 10
                for ch in y: real[int(ch)] += 1
                if vmax > c > vmin:
                    regime = 'A'; h = hist_A(s, e, c, vmax, vf, vg)
                elif vmax <= c:
                    regime = 'B'; h = hist_B(s, e, c, z[c], vg)
                else:
                    regime = 'C'; h = hist_C(s, e, c, vmax, vmin, vg, z)
                cnt[regime] += 1; cnt[regime + '_bad'] += real != h
                nz = 0
                for dig, d, half, tag in columns(z, c, e)[0]:
                    if dig == 0:
                        nz += 1; cnt['zeros'] += 1
                        cnt['zero_bad'] += not zero_ok(regime, c, e, z, d, tag, vmin)
                if vmax > c:
                    cnt['maxzero_vmax_gt_c'] = max(cnt['maxzero_vmax_gt_c'], nz)
print(f"M = {M}")
print(f"shift transfer   : {cnt['shift']} cases, failures {cnt['shift_bad']}")
for g in 'ABC':
    print(f"regime {g} formula : {cnt[g]} states, failures {cnt[g + '_bad']}")
print(f"zero sources     : {cnt['zeros']} zero digits, failures {cnt['zero_bad']}")
print(f"most zeros in one output with v_max > c: {cnt['maxzero_vmax_gt_c']}")
bad = cnt['shift_bad'] + cnt['A_bad'] + cnt['B_bad'] + cnt['C_bad'] + cnt['zero_bad'] + (cnt['maxzero_vmax_gt_c'] > 2)
print('RESULT:', 'PASS' if bad == 0 else 'FAIL'); sys.exit(1 if bad else 0)

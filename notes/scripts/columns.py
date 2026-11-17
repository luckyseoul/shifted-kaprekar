"""Column-by-column evaluation of F on a paired-difference state z, labelling the
source of every output digit (bulk column, B1 borrow start, B2 borrow end, B3 zero
run, B6 carry start, middle, chain through middle)."""
def columns(z, c, e):
    D = []
    for v in range(9, -1, -1):
        D += [v] * z[v]
    m = len(D)
    coef = [c - d for d in D] + ([c] if e else []) + [c + d for d in reversed(D)]
    dval = D + ([None] if e else []) + list(reversed(D))
    half = ['L'] * m + (['M'] if e else []) + ['H'] * m
    out, k = [], 0
    for i, (a, d, h) in enumerate(zip(coef, dval, half)):
        v = a + k
        dig = v % 10
        k2 = v // 10
        bulk = None
        if h == 'L':
            bulk = (c - d - 1) % 9 + 1 if True else None
        elif h == 'H':
            bulk = (c + d - 1) % 9 + 1
        else:
            bulk = (c - 1) % 9 + 1
        tag = 'bulk'
        if dig != bulk:
            if h == 'L' and k == 0 and k2 == -1: tag = 'B1'
            elif h == 'L' and k == -1 and k2 == 0: tag = 'B2'
            elif h == 'L' and k == 0 and k2 == 0 and dig == 0: tag = 'B3'
            elif h == 'H' and k == 0 and k2 == 1: tag = 'B6'
            elif h == 'M': tag = 'Mid'
            elif h == 'H' and k == -1: tag = 'Hb'   # borrow carried through the middle
            else: tag = f'other({h},{k},{k2})'
        out.append((dig, d, h, tag))
        k = k2
    eps = k
    return out, eps

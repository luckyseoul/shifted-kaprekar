"""Independent complete check: weak compositions, column counts, Kahn peeling."""
from collections import deque
from pathlib import Path
import json
from math import comb
from multiplicity_map import transition, ordinary_transition, difference_counts

def compositions(total,parts):
    if parts==1:
        yield (total,)
    else:
        for first in range(total+1):
            for tail in compositions(total-first,parts-1):yield (first,)+tail

def main():
    n=22;c=7;m=11;fixed='7654332108776443220988'
    states=list(compositions(m,10))
    assert len(states)==comb(m+9,9) and len(set(states))==len(states)
    ids={z:i for i,z in enumerate(states)}
    zero=ids[(m,)+(0,)*9]
    root=ids[difference_counts(fixed)]
    edge=[];degree=[0]*len(states)
    for i,z in enumerate(states):
        target=transition(z,c,0)
        assert target==ordinary_transition(z,c,0)
        j=ids[target];edge.append(j)
        if i!=zero:
            assert j!=zero
            degree[j]+=1
    queue=deque(i for i,d in enumerate(degree) if i!=zero and d==0)
    removed=[]
    while queue:
        i=queue.popleft();removed.append(i)
        degree[edge[i]]-=1
        if degree[edge[i]]==0:queue.append(edge[i])
    cyclic={i for i,d in enumerate(degree) if d}
    assert cyclic=={root} and edge[root]==root
    depth=[0]*len(states)
    for i in removed[::-1]:depth[i]=depth[edge[i]]+1
    assert max(depth)==48
    d=[j for j in range(9,-1,-1) for _ in range(states[root][j])]
    text=''.join(map(str,d))+'0'*(n-m)
    value=(int(text)-int(text[::-1])+c*((10**n-1)//9))%10**n
    assert str(value).zfill(n)==fixed
    witness='7777777775000000000000';current=witness;steps=0
    while current!=fixed and steps<=49:
        a=''.join(sorted(current))
        current=str((int(a[::-1])-int(a)+c*((10**n-1)//9))%10**n).zfill(n)
        steps+=1
    assert current==fixed and steps==49
    result=dict(digits=n,c=c,constant=fixed,nonzero_states=len(states)-1,
                all_edges_checked_against_ordinary_arithmetic=True,
                maximum_quotient_depth=48,sharp_numeric_bound=49,witness=witness,
                nonrepdigit_starts_covered=10**n-10,verification='PASS')
    Path('n22-independent-verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':
    if not __debug__:raise SystemExit('Run without -O')
    main()

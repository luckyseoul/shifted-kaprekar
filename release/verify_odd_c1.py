#!/usr/bin/env python3
"""Unbounded standard-library verification of the odd-width c=1 exclusion."""
import json
from pathlib import Path
from multiplicity_map import Affine,ZERO,symbolic_transition,ordinary_transition,nonnegative_threshold,positivity_threshold
from verify_global_obstruction import require,distinguish,step

def verify(data=None):
    if data is None:data=json.loads(Path('odd-c1-obstruction-certificate.json').read_text())
    entries=data['residue_certificates']
    require(data['period_m']==3 and data['odd_tail_min_n']==25,'Wrong cutoff')
    require(len(entries)==3 and {r['residue'] for r in entries}=={0,1,2},'Residue gap')
    identities=0;finite_boundary=0
    for entry in entries:
        r=entry['residue'];T=entry['min_parameter'];require(T==4,'Wrong parameter cutoff')
        states=[tuple(Affine(*v) for v in row) for row in entry['states']]
        require(len(states)==2,'Wrong fixed pair')
        for z in states:
            require(sum(z,ZERO)==Affine(3,r),'Wrong total mass')
            require(all(nonnegative_threshold(v)<=T for v in z),'Negative count')
            require(positivity_threshold(sum(z[1:],ZERO))<=T,'Repdigit state')
            image,tail=symbolic_transition(z,1,1)
            require(image==z,'Not an affine fixed identity')
            for t in range(T,tail):
                values=tuple(v.value(t) for v in z)
                require(ordinary_transition(values,1,1)==values,'Boundary identity fails')
                finite_boundary+=1
            for t in [max(T,tail),max(T,tail)+1,max(T,tail)+39]:
                values=tuple(v.value(t) for v in z)
                require(ordinary_transition(values,1,1)==values,'Arithmetic cross-check fails')
            identities+=1
        require(distinguish(*states,T),'The two fixed states may coincide')
    expected=set(range(5,25,2));seen=set()
    for row in data['finite_odd_witnesses']:
        n=row['digits'];values=row['values']
        require(row['c']==1 and n not in seen,'Wrong/repeated finite case');seen.add(n)
        require(len(values)>=2 and len(values)==len(set(values)),'Bad witness size')
        require(all(len(x)==n and len(set(x))>1 for x in values),'Bad witness domain')
        if row['kind']=='two fixed points':
            require(len(values)==2 and all(step(x,1)==x for x in values),'Bad fixed pair')
        else:
            require(row['kind']=='nontrivial cycle','Bad witness kind')
            require(all(step(x,1)==y for x,y in zip(values,values[1:]+values[:1])),'Bad cycle')
    require(seen==expected,'Finite odd-width gap')
    return dict(theorem='No odd n>=5 has a universal c=1 attractor.',
                affine_fixed_identities=identities,distinct_pairs=3,
                finite_affine_boundaries=finite_boundary,finite_odd_widths=len(seen),
                two_fixed_points_every_odd_n_at_least=19,verification='PASS')

if __name__=='__main__':
    result=verify();Path('odd-c1-verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))

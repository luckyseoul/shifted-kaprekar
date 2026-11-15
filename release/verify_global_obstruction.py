#!/usr/bin/env python3
"""Verify the all-width modulus-three obstruction; standard library only.

The proof is unbounded: exact affine identities and linear sign inequalities
certify every parameter at or above each threshold. Ordinary integer samples
are independent checks, not the basis for extrapolation.
"""
from pathlib import Path
import json
from multiplicity_map import (Affine, ZERO, symbolic_transition,
    positivity_threshold, nonnegative_threshold, ordinary_transition)

def require(condition,message):
    if not condition:raise ValueError(message)

def distinguish(a,b,T):
    for x,y in zip(a,b):
        d=x-y
        if d==ZERO:continue
        if d.a<0 or (d.a==0 and d.b<0):d=Affine(-d.a,-d.b)
        if positivity_threshold(d)<=T:return True
    return False

def step(text,c):
    n=len(text);s=''.join(sorted(text))
    return str((int(s[::-1])-int(s)+c*((10**n-1)//9))%10**n).zfill(n)

def verify(path='global-mod3-obstruction-certificate.json',samples=True):
    data=json.loads(Path(path).read_text())
    excluded={0,2,3,5,6,8,9}
    require(set(data['excluded_shifts'])==excluded,'Wrong excluded shifts')
    require({(r['c'],r['parity']) for r in data['tails']}=={(c,p) for c in excluded for p in [0,1]},'Missing parity class')
    expected=set();identities=0;pairs=0;sample_checks=0
    for tail in data['tails']:
        c=tail['c'];p=tail['parity'];period=tail['period_m'];N=tail['all_m_threshold']
        entries=tail['residue_certificates']
        require(len(entries)==period and {r['residue'] for r in entries}==set(range(period)),'Residue coverage')
        last_uncovered=[]
        for r in entries:
            residue=r['residue'];T=r['min_parameter']
            states=[tuple(Affine(*v) for v in row) for row in r['states']]
            require(len(states)==2 and all(len(s)==10 for s in states),'Wrong pair shape')
            for state in states:
                require(sum(state,ZERO)==Affine(period,residue),'Wrong mass')
                require(all(nonnegative_threshold(v)<=T for v in state),'Negative input count')
                require(positivity_threshold(sum(state[1:],ZERO))<=T,'Repdigit state')
                image,bound=symbolic_transition(state,c,p)
                require(image==state and bound<=T,'Unproved affine fixed state')
                identities+=1
                if samples:
                    for t in [T,T+1,T+37]:
                        numeric=tuple(v.value(t) for v in state)
                        require(ordinary_transition(numeric,c,p)==numeric,'Ordinary arithmetic mismatch')
                        sample_checks+=1
            require(distinguish(*states,T),'Fixed states may coincide')
            pairs+=1
            require(r['min_m']==residue+period*T,'Wrong threshold metadata')
            last_uncovered.append(residue+period*(T-1))
        require(N>max(last_uncovered),'Tail cutoff leaves a residue uncovered')
        for m in range(1,N):
            n=2*m+p
            if n>=5:expected.add((n,c))
    seen=set()
    for witness in data['finite_exception_witnesses']:
        n=witness['digits'];c=witness['c'];values=witness['values']
        require((n,c) not in seen,'Repeated exception')
        seen.add((n,c))
        require(all(len(x)==n and len(set(x))>1 for x in values),'Bad witness domain')
        require(len(values)>=2 and len(set(values))==len(values),'Non-distinct witness')
        if witness['kind']=='two fixed points':
            require(len(values)==2 and all(step(x,c)==x for x in values),'Wrong fixed points')
        elif witness['kind']=='nontrivial cycle':
            require(all(step(x,c)==y for x,y in zip(values,values[1:]+values[:1])),'Wrong cycle')
        else:raise ValueError('Unknown witness kind')
    require(seen==expected,'Finite exceptions incomplete')
    report=dict(theorem='For every n>=5, universality implies c=1 mod 3.',
                affine_fixed_state_identities=identities,distinct_fixed_pairs=pairs,
                finite_exceptions=len(seen),ordinary_arithmetic_cross_checks=sample_checks,
                excluded_shifts=sorted(excluded),verification='PASS')
    return report

if __name__=='__main__':
    if not __debug__:raise SystemExit('Run Python without -O')
    result=verify()
    Path('global-mod3-verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

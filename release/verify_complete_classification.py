#!/usr/bin/env python3
"""Verify the complete n>=2, c=0,...,9 classification (n<=4 by exhaustive enumeration), with stdlib only."""
import json,time
from pathlib import Path
from multiplicity_map import (Affine,ZERO,symbolic_transition,ordinary_transition,
    nonnegative_threshold,positivity_threshold)
from verify_global_obstruction import verify as verify_old,require,distinguish,step
from verify_even_c1 import verify as verify_even
from verify_odd_c1 import verify as verify_odd
from verify_three_universal_cases import verify as verify_positive
from verify_small_widths import verify as verify_small

def verify_remaining(tails=None,finite=None):
    if tails is None:tails=json.loads(Path('compact-remaining-tail-cover.json').read_text())
    if finite is None:finite=json.loads(Path('remaining-finite-witnesses.json').read_text())
    positives={(7,4),(13,7),(22,7)}
    require(len(tails)==4 and {(r['c'],r['parity']) for r in tails}=={(c,p) for c in [4,7] for p in [0,1]},'Tail class gap')
    expected=set();identities=0;pairs=0;cutoffs=[]
    for tail in tails:
        c=tail['c'];p=tail['parity'];L=tail['period_m'];N=tail['all_m_threshold']
        require(isinstance(L,int) and L>=1 and isinstance(N,int) and N>=3,'Invalid tail parameters')
        entries=tail['residue_certificates']
        require(len(entries)==L and {r['residue'] for r in entries}==set(range(L)),'Tail residue gap')
        last=[]
        for row in entries:
            r=row['residue'];T=row['min_parameter'];last.append(r+L*(T-1))
            states=[tuple(Affine(*v) for v in raw) for raw in row['states']]
            require(len(states)==2 and all(len(z)==10 for z in states),'Wrong fixed-pair dimensions')
            for z in states:
                require(sum(z,ZERO)==Affine(L,r),'Wrong tail mass')
                require(all(nonnegative_threshold(v)<=T for v in z),'Negative tail count')
                require(positivity_threshold(sum(z[1:],ZERO))<=T,'Repdigit tail')
                image,bound=symbolic_transition(z,c,p)
                require(image==z,'Unproved unbounded fixed identity')
                for t in range(T,bound):
                    counts=tuple(v.value(t) for v in z)
                    require(ordinary_transition(counts,c,p)==counts,'Unproved finite ray boundary')
                for t in [T,T+1,T+23]:
                    counts=tuple(v.value(t) for v in z)
                    require(ordinary_transition(counts,c,p)==counts,'Ordinary tail arithmetic mismatch')
                identities+=1
            require(distinguish(*states,T),'Tail fixed points may coincide');pairs+=1
            require(row['min_m']==r+L*T,'Bad cutoff metadata')
        require(N>max(last),'Mass cutoff leaves a residue uncovered')
        cutoffs.append(dict(c=c,parity=p,minimum_width=2*N+p,modulus_m=L))
        for m in range(2,N):
            n=2*m+p
            if n>=5 and (n,c) not in positives:expected.add((n,c))
    require(finite['unresolved']==[],'Unresolved finite cases')
    seen=set();edges=0
    for row in finite['witnesses']:
        n=row['digits'];c=row['c'];values=row['values']
        require((n,c) not in seen,'Duplicate finite case');seen.add((n,c))
        require(len(values)>=2 and len(set(values))==len(values),'Wrong witness size')
        require(all(len(x)==n and x.isdecimal() and len(set(x))>1 for x in values),'Wrong witness domain')
        if row['kind']=='two fixed points':
            require(len(values)==2 and all(step(x,c)==x for x in values),'Wrong fixed pair')
        else:
            require(row['kind']=='nontrivial cycle','Wrong witness kind')
            require(all(step(x,c)==y for x,y in zip(values,values[1:]+values[:1])),'Wrong literal cycle')
        edges+=len(values)
    require(seen==expected,'Finite boundary coverage gap')
    return dict(affine_fixed_identities=identities,distinct_pairs=pairs,
                finite_parameter_cases=len(seen),literal_edges=edges,tail_cutoffs=cutoffs,verification='PASS')

def verify_all(run_positive=True):
    start=time.monotonic()
    reports=dict(small_widths=verify_small(),excluded_seven_shifts=verify_old(),c1_even=verify_even(),c1_odd=verify_odd(),remaining=verify_remaining())
    if run_positive:
        cases=[(7,4,3974085,1000000,(219,21,22)),
               (13,7,7642097543088,1111110000000,(5004,26,27)),
               (22,7,7654332108776443220988,7777777775000000000000,(167959,48,49))]
        for n,c,f,w,expected in cases:require(verify_positive(n,c,f,w)==expected,'Wrong universal graph result')
    negative=reports['excluded_seven_shifts']['finite_exceptions']+reports['c1_odd']['finite_odd_widths']+1+reports['remaining']['finite_parameter_cases']
    identities=reports['excluded_seven_shifts']['affine_fixed_state_identities']+reports['c1_odd']['affine_fixed_identities']+reports['remaining']['affine_fixed_identities']
    pairs=reports['excluded_seven_shifts']['distinct_fixed_pairs']+reports['c1_odd']['distinct_pairs']+reports['remaining']['distinct_pairs']
    return dict(theorem='For all n>=2 and c in {0,...,9}, universality holds exactly at (3,0), (4,0), (7,4), (13,7), (22,7); for n>=5 exactly at (7,4), (13,7), (22,7).',
                small_width_pairs_enumerated=reports['small_widths']['parameter_pairs'],
                finite_negative_parameter_cases=negative,unbounded_fixed_identities=identities,
                unbounded_cycle_edges=7,expected_smt_queries=identities+pairs+7+21,
                positive_cases_reverified=run_positive,verification='PASS',
                seconds=time.monotonic()-start,components=reports)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Run without -O')
    report=verify_all();Path('complete-classification-verification.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

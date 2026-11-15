from pathlib import Path
import json
from multiplicity_map import *
from verify_global_obstruction import distinguish,step,require

def verify():
    r=json.loads(Path('even-c1-obstruction-certificate.json').read_text())
    T=r['min_parameter']
    cycle=[tuple(Affine(*v) for v in s) for s in r['cycle']]
    require(len(cycle)==7,'Wrong cycle length')
    require(T==4,'Unexpected threshold')
    for i,s in enumerate(cycle):
        require(sum(s,ZERO)==Affine(1,0),'Wrong mass')
        require(positivity_threshold(sum(s[1:],ZERO))<=T,'Repdigit state')
        out,bound=symbolic_transition(s,1,0)
        require(out==cycle[(i+1)%7] and bound<=T,'Wrong unbounded transition')
        for other in cycle[:i]:require(distinguish(s,other,T),'States coincide')
        for m in [4,5,19,101]:
            require(ordinary_transition(tuple(v.value(m) for v in s),1,0)==tuple(v.value(m) for v in cycle[(i+1)%7]),'Ordinary arithmetic mismatch')
    require(len(r['finite_exceptions'])==1,'Wrong exception count')
    e=r['finite_exceptions'][0]
    require(e['digits']==6 and e['c']==1,'Wrong exception')
    require(len(e['values'])==2 and len(set(e['values']))==2,'Wrong fixed pair')
    require(all(len(x)==6 and len(set(x))>1 and step(x,1)==x for x in e['values']),'Invalid fixed point')
    return dict(theorem=r['theorem'],unbounded_cycle_period=7,minimum_even_width=8,
                boundary_width=6,verification='PASS')

if __name__=='__main__':
    if not __debug__:raise SystemExit('Run without -O')
    result=verify()
    Path('even-c1-verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

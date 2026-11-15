"""Regenerate and independently check all 199 unbounded proof queries."""
import json,time
from pathlib import Path
from independent_smt_check import Z3,fixed_model,distinct_model

def main():
    if not __debug__:raise SystemExit('Run without -O')
    solver=Z3();results=[];start=time.monotonic();directory=Path('smt-checks');directory.mkdir(exist_ok=True)
    def check(name,script):
        (directory/name).write_text(script)
        answer=solver.check(script)
        if answer!='unsat':raise ValueError((name,answer))
        results.append(dict(file=name,result=answer))
    def pairs(tails,prefix):
        for tail in tails:
            c=tail['c'];p=tail['parity'];L=tail['period_m']
            for row in tail['residue_certificates']:
                r=row['residue'];T=row['min_parameter']
                for i,state in enumerate(row['states']):
                    check(f'{prefix}c{c}-p{p}-r{r}-fixed{i}.smt2',fixed_model(state,c,p,L,r,T))
                check(f'{prefix}c{c}-p{p}-r{r}-distinct.smt2',distinct_model(*row['states'],T))
    pairs(json.loads(Path('global-mod3-obstruction-certificate.json').read_text())['tails'],'')
    extra=json.loads(Path('even-c1-obstruction-certificate.json').read_text());cycle=extra['cycle'];T=extra['min_parameter']
    for i,state in enumerate(cycle):
        check(f'c1-even-cycle-edge{i}.smt2',fixed_model(state,1,0,1,0,T,cycle[(i+1)%7]))
        for j in range(i):check(f'c1-even-cycle-distinct-{j}-{i}.smt2',distinct_model(cycle[j],state,T))
    odd=json.loads(Path('odd-c1-obstruction-certificate.json').read_text())
    pairs([dict(c=1,parity=1,period_m=3,residue_certificates=odd['residue_certificates'])],'odd-')
    pairs(json.loads(Path('compact-remaining-tail-cover.json').read_text()),'remaining-')
    assert len(results)==199
    report=dict(solver='Z3 '+solver.version,queries=len(results),all_unsat=True,
                method='Column runs plus sorted-digit interval intersections; finite carry boundaries checked by ordinary integers.',
                seconds=time.monotonic()-start,results=results)
    Path('complete-independent-smt-audit.json').write_text(json.dumps(report,indent=2)+'\n')
    print('PASS',len(results),'independent unbounded queries; seconds',round(report['seconds'],3))

if __name__=='__main__':main()

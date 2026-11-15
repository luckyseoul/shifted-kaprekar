"""Replace discovered tail cones with simple explicit two-parameter formulas."""
import json
from pathlib import Path
from multiplicity_map import *
from verify_global_obstruction import distinguish

def counts4(a,b,p):
    d=a+a-b+1+p
    return (a,Affine(0,2),b,d,b,d,b,ZERO,a+a-1+p,Affine(0,2))

def counts7(a,b,p):
    return (a,b-a-a+2-p,b,Affine(0,4),a+a-1+p,b-a-a+1-p,b,Affine(0,2),b,Affine(0,2))

def main():
    tails=[]
    for c in [4,7]:
        for p in [0,1]:
            L=7 if c==4 else 5;entries=[]
            for r in range(L):
                if c==4:
                    B=5+3*p;offset=(r-B-1)//7
                    a=Affine(1,offset);b=Affine(0,r-7*offset-B)
                    states=[counts4(a,b,p),counts4(a-1,b+7,p)]
                    T=max(positivity_threshold(z[0]) for z in states)
                    T=max(T,*(positivity_threshold(z[2]) for z in states),*(positivity_threshold(z[3]) for z in states))
                else:
                    B=10-p;a=(B-r)%5
                    if a<1-p:a+=5
                    states=[counts7(Affine(0,aa),Affine(1,(r+aa-B)//5),p) for aa in [a,a+5]]
                    T=max(positivity_threshold(z[2]) for z in states)
                T=max(T,*(nonnegative_threshold(v) for z in states for v in z))
                for z in states:
                    assert sum(z,ZERO)==Affine(L,r)
                    out,tail=symbolic_transition(z,c,p);assert out==z
                    for t in range(T,tail):
                        zz=tuple(v.value(t) for v in z);assert ordinary_transition(zz,c,p)==zz
                assert distinguish(*states,T)
                entries.append(dict(residue=r,min_parameter=T,min_m=L*T+r,
                                    states=[[[v.a,v.b] for v in z] for z in states]))
            N=1+max(row['min_m']-L for row in entries)
            tails.append(dict(c=c,parity=p,period_m=L,missing_residues=[],all_m_threshold=N,
                              residue_certificates=entries))
            print(c,p,'period',L,'mass cutoff',N,'width cutoff',2*N+p)
    Path('compact-remaining-tail-cover.json').write_text(json.dumps(tails,indent=2)+'\n')
    finite=json.loads(Path('remaining-finite-witnesses.json').read_text())
    old={(r['digits'],r['c']):r for r in finite['witnesses']};positives={(7,4),(13,7),(22,7)};new=[]
    for row in tails:
        for m in range(2,row['all_m_threshold']):
            n=2*m+row['parity'];c=row['c']
            if n<5 or (n,c) in positives:continue
            new.append(old[n,c])
    Path('remaining-finite-witnesses.json').write_text(json.dumps(dict(witnesses=new,unresolved=[]),indent=2)+'\n')
    print('finite remaining cases',len(new))

if __name__=='__main__':main()

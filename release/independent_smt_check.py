"""Independent unbounded verification using digit-interval intersections.

Uses the public Z3 C API through ctypes. The SMT models do not use the affine
transition implementation or its greedy pairing algorithm. Saved .smt2 files
can also be checked with a standalone Z3 executable.
"""
import ctypes
import ctypes.util
import json
from pathlib import Path
import time

class Z3:
    def __init__(self):
        self.lib=ctypes.CDLL(ctypes.util.find_library('z3'))
        self.lib.Z3_mk_config.restype=ctypes.c_void_p
        self.lib.Z3_mk_context.argtypes=[ctypes.c_void_p]
        self.lib.Z3_mk_context.restype=ctypes.c_void_p
        self.lib.Z3_del_config.argtypes=[ctypes.c_void_p]
        self.lib.Z3_eval_smtlib2_string.argtypes=[ctypes.c_void_p,ctypes.c_char_p]
        self.lib.Z3_eval_smtlib2_string.restype=ctypes.c_char_p
        self.lib.Z3_del_context.argtypes=[ctypes.c_void_p]
        self.lib.Z3_get_full_version.restype=ctypes.c_char_p
        self.version=self.lib.Z3_get_full_version().decode()
    def check(self,script):
        cfg=self.lib.Z3_mk_config();ctx=self.lib.Z3_mk_context(cfg)
        self.lib.Z3_del_config(cfg)
        try:
            return self.lib.Z3_eval_smtlib2_string(ctx,script.encode()).decode().strip()
        finally:self.lib.Z3_del_context(ctx)

def plus(xs):
    xs=list(xs)
    return '0' if not xs else xs[0] if len(xs)==1 else '(+ '+' '.join(xs)+')'

def minimum(a,b):return f'(ite (<= {a} {b}) {a} {b})'
def maximum(a,b):return f'(ite (>= {a} {b}) {a} {b})'
def term(a,b):return f'(+ (* {a} t) {b})'

def fixed_model(state,c,p,L,r,T,target=None):
    # On this tail every varying run has at least three columns, so its carry
    # has settled. The at-most-two boundary parameter values are checked below
    # with ordinary decimal integers, independently of either count evaluator.
    if target is None:target=state
    tail=max([T]+[max(0,(3-b+a-1)//a) for a,b in state if a>0])
    for t in range(T,tail):
        counts=[a*t+b for a,b in state]
        assert min(counts)>=0 and sum(counts)==L*t+r
        d=[j for j in range(9,-1,-1) for _ in range(counts[j])]
        n=2*len(d)+p
        source=''.join(map(str,d))+'0'*(n-len(d))
        x=(int(source)-int(source[::-1])+c*((10**n-1)//9))%10**n
        a=sorted(map(int,str(x).zfill(n)))
        result=[0]*10
        for i in range(n//2):result[a[-1-i]-a[i]]+=1
        assert result==[a*t+b for a,b in target]
    lines=['(set-option :timeout 5000)','(set-logic QF_LIA)','(declare-const t Int)',f'(assert (>= t {tail}))']
    counter=0
    def define(expr):
        nonlocal counter
        name=f'v{counter}';counter+=1
        lines.append(f'(define-fun {name} () Int {expr})')
        return name
    z=[define(term(a,b)) for a,b in state]
    m=define(f'(+ (* {L} t) {r})')
    n=define(f'(+ (* 2 {m}) {p})')
    h=['0']*10;carry=0
    for sign,order in [(-1,range(9,-1,-1)),(1,range(10))]:
        if sign==1 and p:
            value=c+carry
            h[value%10]=define(f'(+ {h[value%10]} 1)')
            carry=value//10
        for d in order:
            aa,bb=state[d]
            count=z[d];A=c+sign*d
            if aa==0 and bb==0:continue
            first=min(bb,2) if aa==0 else 2
            assert aa>0 or bb>0
            for _ in range(first):
                value=A+carry;digit=value%10;carry=value//10
                h[digit]=define(f'(+ {h[digit]} 1)')
            if aa==0 and bb<=2:continue
            value=A+carry;digit=value%10
            assert value//10==carry
            h[digit]=define(f'(+ {h[digit]} (- {count} 2))')
    cumulative=[define(plus(h[:i])) for i in range(11)]
    out=[]
    for difference in range(10):
        overlaps=[]
        for a in range(10-difference):
            b=a+difference
            upper=minimum(minimum(cumulative[a+1],f'(- {n} {cumulative[b]})'),m)
            lower=maximum(maximum(cumulative[a],f'(- {n} {cumulative[b+1]})'),'0')
            overlaps.append(define(maximum(f'(- {upper} {lower})','0')))
        out.append(define(plus(overlaps)))
    bad=[f'(< {x} 0)' for x in z]
    bad += [f'(not (= {plus(z)} {m}))',f'(<= {plus(z[1:])} 0)',f'(not (= {plus(h)} {n}))']
    bad += [f'(not (= {a} {term(*b)}))' for a,b in zip(out,target)]
    lines.append('(assert (or '+' '.join(bad)+'))')
    lines.append('(check-sat)')
    return '\n'.join(lines)+'\n'

def distinct_model(a,b,T):
    lines=['(set-option :timeout 5000)','(set-logic QF_LIA)','(declare-const t Int)',f'(assert (>= t {T}))']
    lines += [f'(assert (= {term(*x)} {term(*y)}))' for x,y in zip(a,b)]
    lines.append('(check-sat)')
    return '\n'.join(lines)+'\n'

def main():
    cert=json.loads(Path('global-mod3-obstruction-certificate.json').read_text())
    directory=Path('smt-checks');directory.mkdir(exist_ok=True)
    solver=Z3();results=[];started=time.perf_counter()
    for tail in cert['tails']:
        c=tail['c'];p=tail['parity'];L=tail['period_m']
        for entry in tail['residue_certificates']:
            r=entry['residue'];T=entry['min_parameter']
            for i,state in enumerate(entry['states']):
                name=f'c{c}-p{p}-r{r}-fixed{i}.smt2'
                script=fixed_model(state,c,p,L,r,T)
                (directory/name).write_text(script)
                answer=solver.check(script)
                assert answer=='unsat',(name,answer)
                results.append(dict(file=name,result=answer))
            name=f'c{c}-p{p}-r{r}-distinct.smt2'
            script=distinct_model(*entry['states'],T)
            (directory/name).write_text(script)
            answer=solver.check(script);assert answer=='unsat',(name,answer)
            results.append(dict(file=name,result=answer))
        print('PASS c',c,'parity',p,'all unbounded affine families and distinctions',flush=True)
    extra=json.loads(Path('even-c1-obstruction-certificate.json').read_text())
    cycle=extra['cycle'];T=extra['min_parameter']
    for i,state in enumerate(cycle):
        name=f'c1-even-cycle-edge{i}.smt2'
        script=fixed_model(state,1,0,1,0,T,cycle[(i+1)%len(cycle)])
        (directory/name).write_text(script)
        answer=solver.check(script);assert answer=='unsat',(name,answer)
        results.append(dict(file=name,result=answer))
        for j in range(i):
            name=f'c1-even-cycle-distinct-{j}-{i}.smt2'
            script=distinct_model(cycle[j],state,T)
            (directory/name).write_text(script)
            answer=solver.check(script);assert answer=='unsat',(name,answer)
            results.append(dict(file=name,result=answer))
    print('PASS c1 even: seven cycle edges and 21 distinctions',flush=True)
    report=dict(solver='Z3 '+solver.version,method='column runs plus sorted-digit interval intersections',
                queries=len(results),all_unsat=True,seconds=time.perf_counter()-started,results=results)
    Path('independent-unbounded-smt-audit.json').write_text(json.dumps(report,indent=2)+'\n')
    print('PASS',len(results),'unbounded queries UNSAT',flush=True)

if __name__=='__main__':main()

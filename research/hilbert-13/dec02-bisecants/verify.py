"""Verify the focal group from the stored rational flags without using earlier code."""
from importlib import import_module
from itertools import combinations
from pathlib import Path
import json

h=import_module("check-flex-plane")
test=import_module("check-focal-pencil")
p=h.P


def rank(rows):
    rows=[list(r) for r in rows]
    n=0
    for j in range(len(rows[0])):
        k=next((k for k in range(n,len(rows)) if rows[k][j]%p),None)
        if k is None:
            continue
        rows[k],rows[n]=rows[n],rows[k]
        d=pow(rows[n][j],-1,p)
        for k in range(n+1,len(rows)):
            c=rows[k][j]*d%p
            rows[k]=[(a-c*b)%p for a,b in zip(rows[k],rows[n])]
        n+=1
    return n


def check_flag(rows):
    x,b0,b1,c0,c1=rows
    assert len(set(x))==7 and 0 not in x
    assert all(sum(a**k for a in x)%p==0 for k in (1,2,3))
    assert sum(a**4 for a in x)%p
    assert rank([x,b0,c0])==rank([x,b1,c1])==3
    assert rank(rows)==5
    # No exceptional rank drop at an algebraic finite parameter.
    divisor=None
    for inds in combinations(range(7),3):
        vals=[]
        for s in (0,1,2):
            cols=[[x[i],(b0[i]+s*b1[i])%p,(c0[i]+s*c1[i])%p] for i in inds]
            vals.append(h.determinant(cols))
        q=test.pol(test.interp(vals))
        divisor=q if divisor is None else divisor.gcd(q)
        if divisor.degree()==0:
            break
    assert divisor.degree()==0
    reference=[[pow(h.ZETA,i*j,p) for i in range(7)] for j in (1,2,3)]
    return (6-rank([x,b0,c0]+reference))%2


def main():
    h.scan()
    candidates=set(range(97))
    parities=set()
    chiralities=set()
    has_89=False
    with (Path(__file__).parent/"focal-witnesses.json").open() as f:
        witness=json.load(f)
    for rows,expected in witness:
        chiralities.add(check_flag(rows))
        test.x,test.b0,test.b1,test.c0,test.c1=rows
        disc,cubic=test.main()
        sq=disc.sqf_list()[1]
        assert sorted((m,f.degree()) for f,m in sq)==[(1,120),(2,72)]
        simple=next(f for f,m in sq if m==1)
        assert cubic.degree()==24 and cubic.gcd(cubic.diff()).degree()==0
        assert simple.gcd(cubic).degree()==24
        residual=simple.exquo(cubic)
        cycles=h.types(residual)
        assert list(cycles)==expected
        sizes={0}
        for n in cycles:
            sizes |= {s+n for s in sizes}
        candidates &= sizes
        parities.add((96-len(cycles))%2)
        has_89 |= 89 in cycles
        print("ordered input",rows[0],"cycles",cycles)
    assert len(chiralities)==1 and has_89
    assert candidates=={0,96} and parities=={0,1}
    print("common subset sizes",sorted(candidates),"sign bits",sorted(parities),
          "one common chirality",chiralities)


if __name__=="__main__":
    main()

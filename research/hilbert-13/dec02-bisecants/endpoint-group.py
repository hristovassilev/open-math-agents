"""Compute Frobenius swaps within the quadratic pairs by norms of discriminants."""
from importlib import import_module
import json
from pathlib import Path

sec=import_module("check-bisecants")
t,h,p=sec.t,sec.h,sec.p
here=Path(__file__).parent


def coefficients(rows):
    x,b0,b1,c0,c1=rows
    tables=[[] for _ in range(5)]
    for s in range(8):
        frame=list(zip(x,[(a+s*b)%p for a,b in zip(b0,b1)],
                       [(a+s*b)%p for a,b in zip(c0,c1)]))
        vals=[sec.remainders(frame,v) for v in range(8)]
        for i,degree in enumerate((6,7,1,2,3)):
            tables[i].append(t.interp([w[i] for w in vals[:degree+1]]))
    return [[t.pol(t.interp(list(co))) for co in zip(*tab)] for tab in tables]


def characters(rows):
    vals=[sec.at(rows,s) for s in range(85)]
    R=t.pol(t.interp([v[0] for v in vals]))
    F=t.pol(t.interp([v[1] for v in vals[:5]]))
    factors=R.exquo(F**3).factor_list()[1]
    tbl=coefficients(rows)
    out=[]
    for f,m in factors:
        def trim(a):
            while a and a[-1].is_zero:
                a.pop()
            return a
        def rem(a,b):
            a=a.copy()
            inv=b[-1].invert(f)
            while len(a)>=len(b):
                c=(a[-1]*inv)%f
                shift=len(a)-len(b)
                for i,k in enumerate(b):
                    a[shift+i]=(a[shift+i]-k*c)%f
                trim(a)
            return a
        a,b=[trim([v%f for v in g]) for g in tbl[:2]]
        while b:
            a,b=b,rem(a,b)
        if len(a)==1:
            # The unique common root is at v = infinity.
            assert (tbl[0][-1]%f).is_zero and (tbl[1][-1]%f).is_zero
            A,B,C=[g[-1]%f for g in tbl[2:]]
        else:
            assert len(a)==2
            v=(-a[0]*a[1].invert(f))%f
            def ev(g):
                out=t.pol([0])
                for k in reversed(g):
                    out=(out*v+k)%f
                return out
            A,B,C=[ev(g) for g in tbl[2:]]
        delta=(B*B-4*A*C)%f
        norm=int(f.resultant(delta))%p
        assert norm
        chi=pow(norm,(p-1)//2,p)
        out.append((f.degree(),int(chi==p-1)))
    return sorted(out)


if __name__=="__main__":
    existing=json.loads((here/'focal-witnesses.json').read_text())
    extra=json.loads((here/'endpoint-extra.json').read_text())
    wanted=[[(1,0),(1,1),(70,1)],[(2,0),(33,1),(37,1)],
            [(1,0),(1,1),(3,0),(16,0),(20,0),(31,0)],
            [(4,1),(5,1),(18,1),(45,1)]]
    signs=set()
    for (rows,_),expected in zip((existing[0],existing[1],existing[3],extra),wanted):
        _,degrees,bad=sec.test(rows)
        signed=characters(rows)
        assert signed==expected and degrees==tuple(n for n,s in signed) and bad==0
        sign=(len(signed)%2,sum(s for n,s in signed)%2)
        signs.add(sign)
        print(rows[0],signed,'block sign and total swap bits',sign,flush=True)
    assert signs=={(1,0),(0,1),(0,0)}

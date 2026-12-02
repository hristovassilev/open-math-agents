"""Audit the relative pair-swap group in the 72-direction cover."""
from pathlib import Path
import sys,json
from importlib import import_module
here=Path(__file__).resolve().parent
source=here/'prerequisites'
if not source.exists(): source=here.parent/'adaptive-next'
sys.path.insert(0,str(source))
b=import_module('check-bisecants')
h,t,p=b.h,b.t,b.p
def test(rows):
    vals=[b.at(rows,s) for s in range(85)]
    R,F=[t.pol(t.interp([v[i] for v in vals[:n+1]])) for i,n in enumerate((84,4))]
    Q=R.exquo(F**3).monic()
    assert R.degree()==84 and F.degree()==4 and Q.degree()==72
    assert Q.gcd(F).degree()==0 and Q.gcd(Q.diff()).degree()==0
    u=[];v=[];D=[[] for _ in range(5)]
    for s in range(74):
        x,b0,b1,c0,c1=rows
        frame=list(zip(x,[(a+s*k)%p for a,k in zip(b0,b1)],[(a+s*k)%p for a,k in zip(c0,c1)]))
        ev=[b.remainders(frame,j) for j in range(8)]
        r=t.interp([k[0] for k in ev[:7]]);z=t.interp([k[1] for k in ev[:8]])
        mat=[[0]*j+z[::-1]+[0]*(4-j) for j in range(5)]
        mat+=[[0]*j+r[::-1]+[0]*(5-j) for j in range(6)]
        for j,out in ((10,u),(11,v)):out.append(h.determinant([a[:10]+[a[j]] for a in mat]))
        if s<5:
            delta=t.interp([(a[3]**2-4*a[2]*a[4])%p for a in ev[:5]])
            for k,d in enumerate(delta):D[k].append(d)
    U,V=t.pol(t.interp(u[:72])),t.pol(t.interp(v[:72]))
    assert all(int(U.eval(i))%p==u[i] and int(V.eval(i))%p==v[i] for i in range(72,74))
    assert U.gcd(Q).degree()==0
    delta=sum((t.pol(t.interp(D[k]))*(((-V)**k)%(Q))*((U**(4-k))%Q))%Q for k in range(5))%Q
    assert Q.gcd(delta).degree()==0
    factors=Q.factor_list()[1]; pattern=[]
    for fac,e in factors:
        norm=int(fac.resultant(delta))%p
        pattern.append((fac.degree(),1 if pow(norm,168,p)==1 else -1))
    print('endpoint cycle signs by direction cycle',sorted(pattern),'total',(-1)**sum(c<0 for z,c in pattern),'direction sign',(-1)**(72-len(pattern)),flush=True)
    return sorted(pattern)
if __name__=='__main__':
    base=[r for r,_ in json.loads((source/'focal-witnesses.json').read_text())]
    extra=json.loads((here/'pair-extra.json').read_text())
    expected=[
       [(1,-1),(1,1),(70,-1)],
       [(2,1),(33,-1),(37,-1)],
       [(1,-1),(1,1),(3,1),(16,1),(20,1),(31,1)],
       [(1,-1),(4,1),(30,-1),(37,1)]]
    for rows,signed in zip([base[0],base[1],base[3],extra],expected):
        assert import_module('verify').check_flag(rows)==1
        assert test(rows)==signed

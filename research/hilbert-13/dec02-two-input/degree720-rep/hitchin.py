"""Evaluate the invariant quartic of the surviving three-form on both residue pencils."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "degree720-mod"))
from test720 import frames, test, px, models, p, x, t
from itertools import combinations
from math import prod
import sympy as sp
import numpy as np


def parity(ii):
    return (-1) ** sum(a > b for a,b in combinations(ii,2))


def quartic(components):
    # The matrix K is given by (i_v omega) wedge omega = i_K(v) vol.
    K = [[0]*6 for _ in range(6)]
    for I, a in components.items():
        for j, v in enumerate(I):
            R = I[:j]+I[j+1:]
            for J, b in components.items():
                if set(R).isdisjoint(J):
                    prod = R + J
                    w = next(w for w in range(6) if w not in prod)
                    term = a*b*(-1)**(j+w)*parity(prod)
                    K[w][v] = (K[w][v]+term)%p
    M = sp.Matrix(K); square=(M*M).applyfunc(lambda x: x%p)
    assert square == square[0,0]*sp.eye(6)
    return int(square[0,0])


def sum_fourth_powers(vals,h,f,trace):
    """Sum the fourth powers of the 35 alternating letter-triple coordinates."""
    n=7
    full=[px(1)]+h
    gram=sp.Matrix([[trace(v*w) for w in full] for v in full])
    dual=np.array(gram.inv_mod(p),dtype=np.int64) @ np.array(
        [[int(v.nth(i))%p for i in range(n)] for v in full],dtype=np.int64)%p
    coeffs=np.zeros((n,n,n),dtype=np.int64)
    from itertools import permutations
    for I,c in vals.items():
        for J in permutations(I):
            coeffs[tuple(j+1 for j in J)]=parity(J)*c%p
    a=np.einsum('ijk,ia,jb,kc->abc',coeffs,dual,dual,dual,optimize=True)%p
    traces=np.array([trace(px(x**j)) for j in range(n)],dtype=np.int64)
    rel=np.array([-int(f.nth(j))%p for j in range(n)],dtype=np.int64)
    def square(a):
        z=np.zeros((2*n-1,)*3,dtype=np.int64)
        for i,j,k in np.ndindex(a.shape):
            z[i:i+n,j:j+n,k:k+n]+=a[i,j,k]*a
        z%=p
        for axis in range(3):
            y=z.swapaxes(axis,0)
            for j in reversed(range(n,2*n-1)):
                y[j-n:j]=(y[j-n:j]+y[j][None,:,:]*rel[:,None,None])%p
        return z[:n,:n,:n]
    r=square(square(a))
    return int(np.einsum('ijk,i,j,k',r,traces,traces,traces)%p)*pow(6,-1,p)%p


def normalized_quartics(label, data):
    frame, F, N, hs = frames(*data,return_functions=True)
    triples,cols,ker=test(frame,'ext',3,get_kernel=True)
    hvals={}
    for (i,k),v in zip(cols,ker[0]):
        I=triples[i]
        if 0 in I:
            assert not v
        else:
            J=tuple(j-1 for j in I)
            hvals[J]=hvals.get(J,0)+int(v)*t**k
    b2,b6=data[-2:]
    samples=[];power_samples=[]
    for q in range(8):
        f=px(F.subs(t,q))
        if not N.eval(q)%p or f.gcd(f.diff()).degree():continue
        def trace(h):return sum(int((h*px(x**k)%f).nth(k)) for k in range(7))%p
        h=[px(v.subs(t,q)*pow(int(N.eval(q))%p,-1,p))%f for v in hs[1:]]
        h=[v-px(trace(v)*pow(7,-1,p)) for v in h]
        gram=sp.Matrix([[trace(v*w) for w in h] for v in h]); det=int(gram.det())%p
        vals={I:int(sp.sympify(poly).subs(t,q))%p for I,poly in hvals.items()}
        mult=prod(q-c for c in b2+[b6])**2%p
        val=quartic(vals)*pow(det,-1,p)*mult%p
        samples.append((q,val))
        power_samples.append((q,mult*sum_fourth_powers(vals,h,f,trace)%p))
    (q1,a),(q2,b)=samples[:2]
    slope=(a-b)*pow(q1-q2,-1,p)%p; const=(a-slope*q1)%p
    assert all((slope*q+const)%p==v for q,v in samples)
    print(label,'samples',samples,'polynomial',slope,const)
    if slope:print('root',-const*pow(slope,-1,p)%p)
    (q1,a),(q2,b)=power_samples[:2]
    slope2=(a-b)*pow(q1-q2,-1,p)%p; const2=(a-slope2*q1)%p
    assert all((slope2*q+const2)%p==v for q,v in power_samples)
    print('coordinate-fourth polynomial',slope2,const2,'independence determinant',
          (slope*const2-const*slope2)%p)


if __name__ == '__main__':
    for label,*data in models:
        normalized_quartics(label,data)

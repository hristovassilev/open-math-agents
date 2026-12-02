"""Infinitesimal abstract-moduli rank of the quintic normalization curve."""
from math import comb
import numpy as np
import check

p=check.P
degrees=(2,3,4)
bases=[list(check.mons(d)) for d in degrees]
forms=[f for _,f in check.equations()[:3]]
def vector(fs):
    return [f.get(k,0) for f,basis in zip(fs,bases) for k in basis]
def var(i):
    return tuple(int(k==i) for k in range(5))

orbit=[]
for i in range(5):
    for j in range(5):
        orbit.append(vector([check.mul({var(j):1},check.derivative(f,i)) for f in forms]))
for i,d in enumerate(degrees):
    for j,e in enumerate(degrees[:i+1]):
        for mon in check.mons(d-e):
            fs=[{}, {}, {}]
            fs[i]=check.mul({mon:1},forms[j])
            orbit.append(vector(fs))

def rank(cols):
    # Independent elimination with explicit pivots, preserving all integer residues.
    matrix=np.array(cols,dtype=np.int64)%p
    r=0
    for j in range(matrix.shape[1]):
        candidates=np.flatnonzero(matrix[r:,j])
        if len(candidates)==0: continue
        pivot=r+candidates[0]
        matrix[[r,pivot]]=matrix[[pivot,r]]
        matrix[r]=(matrix[r]*pow(int(matrix[r,j]),-1,p))%p
        matrix[r+1:]=(matrix[r+1:]-matrix[r+1:,j,None]*matrix[r])%p
        r+=1
        if r==len(matrix): break
    return r
print('ambient coefficient count',len(orbit[0]),'orbit inputs',len(orbit),'orbit rank',rank(orbit))
for param in ['A','B','C']:
    old=getattr(check,param)
    # All coefficient polynomials have weight <= 20 with parameter weights 4,5,6.
    # Degree-five interpolation therefore differentiates them exactly.
    weights=[(-1)**(j+1)*comb(5,j)*pow(j,-1,p)%p for j in range(1,6)]
    deriv=np.zeros(120,dtype=np.int64)
    for t,w in enumerate([(-sum(weights))%p]+weights):
        setattr(check,param,(old+t)%p)
        fs=[f for _,f in check.equations()[:3]]
        deriv+=w*np.array(vector(fs),dtype=np.int64)
    setattr(check,param,old)
    orbit.append((deriv%p).tolist())
    print('including derivative',param,'rank',rank(orbit))

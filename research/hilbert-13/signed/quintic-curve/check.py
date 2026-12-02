"""Certificate of smoothness of the trace-normalization curve for degree-five changes."""
from itertools import combinations, permutations
from math import factorial
import os
import sys
import numpy as np
from numba import njit

P = int(os.environ.get("H13_CHECK_PRIME", "31"))
if P not in (31, 37):
    raise ValueError("The audited primes are 31 and 37.")
A, B, C = 1, 2, 3

def mons(d, n=5):
    if n == 1:
        yield (d,)
    else:
        for i in range(d, -1, -1):
            for u in mons(d-i, n-1):
                yield (i,) + u

def add(f,g,m=1):
    h = dict(f)
    for k,v in g.items(): h[k]=(h.get(k,0)+v*m)%P
    return {k:v for k,v in h.items() if v}
def mul(f,g):
    h={}
    for m,t in f.items():
        for n,s in g.items():
            k=tuple(a+b for a,b in zip(m,n))
            h[k]=(h.get(k,0)+s*t)%P
    return {k:v for k,v in h.items() if v}
def derivative(f,j):
    return {m[:j]+(m[j]-1,)+m[j+1:]:(v*m[j])%P for m,v in f.items() if m[j]}

def traces():
    # Compute Tr X^k in the degree-seven quotient using Newton identities.
    c=(1,0,0,0,A,B,C,1)
    t=[7]
    for k in range(1,21):
        s = sum(c[j]*t[k-j] for j in range(1,min(k,8)))
        t.append((-s-(k*c[k] if k<=7 else 0))%P)
    return t

def equations():
    t = traces()
    forms=[]
    for d in (2,3,4):
        form={}
        for m in mons(d):
            # monomial coefficients in Tr( sum U_j (X^j-Tr(X^j)/7) )^d
            h=[1]
            fac=factorial(d)
            for j,e in enumerate(m,1):
                fac//=factorial(e)
                for _ in range(e):
                    hn=[0]*(len(h)+j)
                    for i,v in enumerate(h):
                        hn[i]-=v*t[j]*pow(7,-1,P)
                        hn[i+j]+=v
                    h=[v%P for v in hn]
            a=(fac*sum(v*w for v,w in zip(h,t)))%P
            if a: form[m]=a
        forms.append(form)
    gen=list(zip((2,3,4),forms))
    J=[[derivative(f,j) for j in range(5)] for f in forms]
    for cols in combinations(range(5),3):
        minor={}
        for p in permutations(cols):
            sign=(-1)**sum(p[i]>p[j] for i,j in combinations(range(3),2))
            minor=add(minor,mul(mul(J[0][p[0]],J[1][p[1]]),J[2][p[2]]),sign)
        gen.append((6,minor))
    return gen

def check_companion_matrix():
    """Cross-check Newton's traces and all three moment forms using matrix powers."""
    companion = np.zeros((7, 7), dtype=np.int64)
    companion[1:, :-1] = np.eye(6, dtype=np.int64)
    companion[:, 6] = [-1, -C, -B, -A, 0, 0, 0]
    powers = [np.eye(7, dtype=np.int64)]
    for _ in range(20):
        powers.append((powers[-1] @ companion) % P)
    trace_values = [int(matrix.trace()) % P for matrix in powers]
    assert trace_values == traces()

    forms = equations()[:3]
    for seed in range(40):
        point = np.random.default_rng(seed).integers(0, P, 5).tolist()
        change = sum(coefficient * (powers[j] - trace_values[j] * pow(7, -1, P) * powers[0])
                     for j, coefficient in enumerate(point, 1)) % P
        value = change
        for degree, form in forms:
            value = (value @ change) % P
            expected = 0
            for monomial, coefficient in form.items():
                term = coefficient
                for x, e in zip(point, monomial):
                    term = term * pow(x, e, P) % P
                expected += term
            assert expected % P == int(value.trace()) % P
    print("40 direct companion-matrix cross-checks passed", flush=True)


@njit
def rank_mod(matrix, inverses):
    n = matrix.shape[1]
    pivots=np.zeros((n,n),dtype=np.int16)
    occupied=np.zeros(n,dtype=np.uint8)
    rank=0
    for i in range(matrix.shape[0]):
        row=matrix[i]
        for j in range(n):
            m=row[j]
            if m==0: continue
            if occupied[j]:
                for k in range(j+1,n):
                    row[k]=(row[k]+(P-m)*pivots[j,k])%P
            else:
                f=inverses[m]
                for k in range(j,n):
                    pivots[j,k]=(row[k]*f)%P
                occupied[j]=1
                rank+=1
                break
        if rank==n: break
    return rank

def certify(d):
    basis=list(mons(d))
    lookup={m:i for i,m in enumerate(basis)}
    rows=[]
    for deg,f in equations():
        for u in mons(d-deg):
            row=np.zeros(len(basis),dtype=np.int16)
            for v,c in f.items():
                row[lookup[tuple(a+b for a,b in zip(u,v))]]=c
            rows.append(row)
    mat=np.array(rows,dtype=np.int16)
    inv=np.array([0]+[pow(i,-1,P) for i in range(1,P)],dtype=np.int16)
    print('degree',d,'matrix',mat.shape,flush=True)
    r=rank_mod(mat, inv)
    print('rank',r,'codimension',mat.shape[1]-r,flush=True)
    return r==mat.shape[1]

if __name__=='__main__':
    print('prime',P,'parameters',A,B,C,flush=True)
    check_companion_matrix()
    for d in map(int,sys.argv[1:] or ['9','10','11','12','13','14']):
        if certify(d): break

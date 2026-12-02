"""Exact incidence, square-class and triple-residue witnesses for the signed septic."""
from itertools import combinations, permutations, product
from math import prod

p = 251
def image(P,g):
    return tuple(sorted(tuple(sorted(g[i] for i in L)) for L in P))
def mask(I):
    return sum(1 << i for i in I)
def det(A):
    A=[r[:] for r in A]
    d=1
    for k in range(len(A)):
        j=next((j for j in range(k,len(A)) if A[j][k]%p),None)
        if j is None:return 0
        if j!=k:
            A[k],A[j]=A[j],A[k]
            d=-d
        v=A[k][k]%p; d=d*v%p
        for j in range(k+1,len(A)):
            q=A[j][k]*pow(v,-1,p)%p
            A[j]=[(x-q*y)%p for x,y in zip(A[j],A[k])]
    return d%p
base={tuple(sorted((i-1,j-1,(i^j)-1))) for i,j in combinations(range(1,8),2)}
parities=[set(),set()]
for g in permutations(range(7)):
    parities[sum(x>y for x,y in combinations(g,2))%2].add(image(base,g))
pos,neg=map(sorted,parities)
assert len(pos)==len(neg)==15
W=[0]+[mask(i for i,P in enumerate(pos) if set(P).isdisjoint(Q)) for Q in neg]
V=[0]+[mask(j for j,w in enumerate(W) if w>>i&1) for i in range(15)]
for code in (W,V):
    assert len(set(code))==16 and all(x^y in code for x,y in product(code,repeat=2))
assert all(sum(x^y==v for x,y in combinations(V,2))==8 for v in V[1:])

def sample(a,b,c):
    roots=[r for r in range(p) if (r**7+a*r**3+b*r*r+c*r+1)%p==0]
    assert len(roots)==7
    dx=[[-r**k*pow((7*r**6+3*a*r*r+2*b*r+c)%p,-1,p)%p for k in (3,2,1)] for r in roots]
    vals=[]; jac=[]
    for P in pos:
        vals.append(sum(prod(roots[i] for i in L) for L in P)%p)
        jac.append([sum(dx[i][k]*prod(roots[j] for j in L if i!=j) for L in P for i in L)%p for k in range(3)])
    return roots,vals,jac

roots,theta,J=sample(1,7,10)
I=next(I for I in combinations(range(15),3) if
       all(theta.count(theta[i])==1 for i in I) and
       V[I[0]+1]^V[I[1]+1]!=V[I[2]+1] and det([J[i] for i in I]))
shifts=[theta[i] for i in I]
basis=[next(w for w in W if [(w>>i)&1 for i in I]==[int(k==j) for k in range(3)]) for j in range(3)]
def show():
    print('roots modulo 251:', roots)
    print('signed line sums:',theta)
    print('three indices, signed shifts over Z:',I,shifts)
    print('selected Jacobian rows, determinant:',[J[i] for i in I], det([J[i] for i in I]))
    print('square-class exponent masks restricting to the identity:',basis)
    print('primal code words:',W)
    print('dual code words:',V)
if __name__=='__main__': show()

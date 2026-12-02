"""An exact ordinary-reduction test for absolute simplicity of the genus-nine Jacobian."""
from itertools import product
from pathlib import Path
import sys
import numpy as np
import sympy as sp
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'elliptic'))
import elliptic
from elliptic import octic

p=71
elliptic.p=octic.p=p
octic.omega=pow(int(sp.primitive_root(p)),(p-1)//7,p)
z=sp.Symbol('z')

def form_at(u,roots,frame):
    _,_,b0,b1,c0,c1=frame
    b=elliptic.add(b0,b1,u); c=elliptic.add(c0,c1,u)
    L=[0]*2; Q=[0]*3; R=[0]*4
    for x,v,w in zip(roots,b,c):
        lin=[v,w]; quad=elliptic.mul(lin,lin)
        L=elliptic.add(L,lin,3*x*x); Q=elliptic.add(Q,quad,3*x); R=elliptic.add(R,elliptic.mul(lin,quad),1)
    return elliptic.add(elliptic.mul(Q,Q),elliptic.mul(L,R),-4)

def biform(roots):
    frame=elliptic.moving_planes(roots)
    vals=[form_at(k,roots,frame) for k in range(5)]
    return np.array([[int(elliptic.interpolate([v[j] for v in vals]).nth(i))%p for j in range(5)] for i in range(5)],dtype=np.int64)

def get_matrix(form):
    power=np.ones((1,1),dtype=np.int64)
    for step in range(p-1):
        m=power.shape[0]; out=np.zeros((m+4,m+4),dtype=np.int64)
        for i,j in product(range(5),repeat=2):
            out[i:i+m,j:j+m] += form[i,j]*power
        power=out%p
    ind=list(product(range(1,4),repeat=2))
    return sp.Matrix([[int(power[p*i-k,p*j-l]) for k,l in ind] for i,j in ind])

def smooth(roots):
    frame=elliptic.moving_planes(roots)
    vals=[elliptic.fiber(k,roots,frame) for k in range(13)]
    I,J=[elliptic.interpolate([v[i] for v in vals[:n+1]]) for i,n in ((0,8),(1,12))]
    D=4*I**3-J**2
    return D.degree()==24 and D.gcd(D.diff()).degree()==0

def prime_to_p_order(x,field_order,modulus):
    def modpow(k):
        ans=sp.Poly(1,z,modulus=p);v=x
        while k:
            if k%2:ans=(ans*v).rem(modulus)
            v=(v*v).rem(modulus);k//=2
        return ans
    degree=field_order-1
    for ell,m in sp.factorint(degree).items():
        for j in range(m):
            if modpow(degree//ell).as_expr()!=1:break
            degree//=ell
    return degree

if __name__=='__main__':
    roots=[32,13,21,59,10,34,44]
    assert all(sum(x**k for x in roots)%p==0 for k in (1,2,3))
    assert smooth(roots)
    f=biform(roots)
    M=get_matrix(f)
    h=sp.Poly(M.charpoly(z).as_expr(),z,modulus=p)
    assert h.is_irreducible
    a=sp.Poly(z,z,modulus=p)
    order=prime_to_p_order(a,p**9,h)
    pair_orders=[order//int(sp.gcd(order,p**q-1)) for q in range(1,9)]
    assert min(pair_orders)>2*324**2
    # Compare Frobenius trace independently by counting all P1 × P1 points.
    projective_points=[(1,t) for t in range(p)]+[(0,1)]
    def on_curve(A,B,C,D):
        return sum(int(f[i,j])*A**(4-i)*B**i*C**(4-j)*D**j
                   for i,j in product(range(5),repeat=2)) % p == 0
    count=sum(on_curve(A,B,C,D) for A,B in projective_points for C,D in projective_points)
    assert count == 79 and (p+1-count-int(M.trace()))%p==0
    print('ordered x',roots,'Fp-points',count,'Hasse polynomial',h.all_coeffs(),
          'root order',order,'pairwise residue-quotient orders',pair_orders,'biform',f.tolist())
    print('Hasse-Witt matrix',M.tolist())

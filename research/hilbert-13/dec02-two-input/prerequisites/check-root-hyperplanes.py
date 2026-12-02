"""An exact smooth codimension-two section of the ordered-root threefold."""
import itertools
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy import GF

p=1009
z=next(a for a in range(2,p) if pow(a,7,p)==1)
v=[pow(z,i,p) for i in range(7)]
perm=(1,2,0,4,3,6,5)
assert sum(perm[i]>perm[j] for i,j in itertools.combinations(range(7),2))%2==0
rows=[[1]*7,v,[v[i] for i in perm]]
N=DomainMatrix.from_Matrix(sp.Matrix(rows)).convert_to(GF(p)).nullspace().to_Matrix()
assert N.shape==(4,7)
a=sp.symbols('a:4')
f=[sum(int(k)*s for k,s in zip(col,a)) for col in N.T.tolist()]
def P(f):
    return sp.Poly(f,*a,modulus=p).as_expr()
q=P(sum(x*x for x in f))
c=P(sum(x**3 for x in f))
minor=[P(q.diff(a[i])*c.diff(a[j])-q.diff(a[j])*c.diff(a[i])) for i,j in itertools.combinations(range(4),2)]
for i,s in enumerate(a):
    sub={s:1,**{h:0 for h in a[:i]}}
    eq=[h.subs(sub) for h in [q,c,*minor]]
    if i==3:
        assert any(int(u)%p for u in eq)
    else:
        gb=sp.groebner(eq,*a[i+1:],modulus=p,order='grevlex')
        assert list(gb)==[1], (i,gb)
print("zeta =",z,"even permutation =",perm,". All four singular charts empty.")

# Check the infinite families in the classification of finite doubly transitive
# groups up to degree 900. Include all prime powers, even where parameters of
# a particular classical family have additional restrictions.
assert len(sp.factorint(900))>1
degrees=set()
for q0 in range(2,900):
    if len(sp.factorint(q0))!=1:
        continue
    v0=1+q0
    while v0<=900:
        degrees.add(v0)
        v0=1+q0*v0
    degrees.add(q0**3+1)
    if list(sp.factorint(q0))==[2]:
        degrees.add(q0*q0+1)
for m in range(3,12):
    for s in (-1,1):
        degrees.add(2**(m-1)*(2**m+s))
assert 900 not in degrees.union([11,12,15,22,23,24,28,176,276])
print("At degree 900 the only doubly transitive possibilities are A900 and S900.")

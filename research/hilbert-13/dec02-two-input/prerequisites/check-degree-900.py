"""Exact calculation on the two marked septic pencils over F_1009."""
from itertools import product
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy import GF

p = 1009
x, t, y = sp.symbols('x t y')
data = [
 (485, [424,741,198,652,451,8,0,1],[179,57,667,490,405],[467,921,857],[255,300,814],778),
 (488, [856,368,171,113,936,348,0,1],[466,986,337,665,900],[787,699,173],[404,785,989],244)
]
def poly(coeff,z):
    return sum(c*z**i for i,c in enumerate(coeff))
def tx(v):
    return sp.Poly(v,t,modulus=p)
def pec(v):
    return sp.Poly(v,x,modulus=p)

def solve(model, c0,c1,c2,branches,c6):
    F=poly(c0,x)+t*poly(c1,x)+t**2*poly(c2,x)-t**3
    disc=tx(sp.discriminant(F,x)).monic()
    for z in branches: disc=disc.exquo(tx((t-z)**2))
    disc=disc.exquo(tx((t-c6)**4))
    N=disc.sqf_part().monic()
    assert N.degree()==4 and N*N==disc
    # The penultimate subresultant has degree one in x.
    sub=sp.Poly(sp.subresultants(F,sp.diff(F,x),x)[-2],x)
    assert sub.degree()==1
    r=(-tx(sub.nth(0))*sp.invert(tx(sub.nth(1)),N))%N
    # Monic quotient of F by x-r in Fp[t]/N.
    co=[tx(sp.Poly(F,x).nth(i))%N for i in range(8)]
    q=[tx(0)]*7
    q[6]=co[7]
    for i in reversed(range(1,7)):
        q[i-1]=(co[i]+r*q[i])%N
    assert (co[0]+q[0]*r)%N==tx(0)
    # u/N has pole at most 6P and vanishes at least at 2Q+R+S.
    mons=[(i,j) for i in range(7) for j in range(6) if 3*i+7*j<=34]
    f6=pec(F.subs(t,c6))
    tang=f6.gcd(f6.diff()).monic()
    assert tang.degree()==4
    cols=[]
    for i,j in mons:
        block=[]
        for k in range(6):
            rem=(tx(t**j)*((int(i==k))-int(i==6)*q[k]))%N
            block.extend(int(rem.nth(z))%p for z in range(4))
        rem=pec(x**i*pow(c6,j,p))%tang
        block.extend(int(rem.nth(z))%p for z in range(4))
        cols.append(block)
    matrix=DomainMatrix.from_Matrix(sp.Matrix(cols).T).convert_to(GF(p))
    ker=matrix.nullspace().to_Matrix()
    assert ker.rows==1
    coeff=[int(k)%p for k in ker.row(0)]
    lead=next(k for k in coeff if k)
    coeff=[k*pow(lead,-1,p)%p for k in coeff]
    u=sum(k*x**i*t**j for k,(i,j) in zip(coeff,mons))
    # Compute elementary symmetric functions by the characteristic polynomial.
    vals=[]
    for z in [1,2,3]:
        den=int(N.eval(z))*(z-c6)%p
        uz=pec(u.subs(t,z)*pow(den,-1,p)).as_expr()
        fz=pec(F.subs(t,z)).as_expr()
        h=sp.Poly(sp.resultant(fz,y-uz,x),y,modulus=p)
        assert h.degree()==7 and h.LC()==1 and h.nth(6)==0
        e2,e3=int(h.nth(5))%p,-int(h.nth(4))%p
        vals.append((e2*(z-c6)%p,e3*(z-c6)%p))
    assert len(set(vals))==1
    print(model, "N(t) =",N.as_expr(),"; monomials =",len(mons),"; rank =",len(mons)-ker.rows,
          "; residues of e2,e3 =",vals[0],flush=True)
    assert all(vals[0])
    print("numerator terms",[(i,j,k) for (i,j),k in zip(mons,coeff) if k])

for row in data:
    solve(*row)

"""Verify versal simultaneous contacts on the two marked models at p=1009.
Requires Python 3 and SymPy. All traces use ordinary quotient-algebra matrices.
"""
from math import prod
import sympy as sp

p = 1009
x, t = sp.symbols('x t')
field = sp.GF(p)

models = [
(485,412,
[[424,741,198,652,451,8,0,1],[179,57,667,490,405],[467,921,857],[-1]],
[[1,999,99,968,862],[591,675,454,519,576],[873,932,458,324,453],[145,138,96,685],[939,849,327,902],[2,367,641],[375,936,657]],
[382,47,231,1],[983,692,854,778,1],[488,551,339,296,1],638,864,
[255,300,814,778],[469,194,388,-384,1]),
(488,966,
[[856,368,171,113,936,348,0,1],[466,986,337,665,900],[787,699,173],[-1]],
[[1,156,380,346,315],[6,415,581,659,528],[503,213,855,495,261],[839,209,387,889],[606,598,827,700],[661,815,222],[203,829,614]],
[624,531,469,1],[747,301,825,540,1],[813,2,116,815,1],929,60,
[404,785,989,244],[22,-216,322,-116,1])]

def univariate(coeffs):
    return sum(a*x**i for i,a in enumerate(coeffs))

def poly(g):
    return sp.Poly(g,x,modulus=p)

def check(model,t0,frows,urows,ac,bc,w,second,fourier,branch,nodes):
    assert t0 not in branch and sum(k*t0**i for i,k in enumerate(nodes))%p
    f=sum(univariate(row)*t**i for i,row in enumerate(frows))
    u=sum(sum(a*x**i*t**j for j,a in enumerate(row)) for i,row in enumerate(urows))
    a,b=map(lambda v:poly(univariate(v)),(ac,bc))
    s,h=w[0],poly(univariate(w[1:]))
    def at(g):
        return poly(g.subs(t,t0))
    f0=at(f)
    assert a*b==f0 and sp.gcd(f0,f0.diff()).degree()==0
    inv=sp.invert(at(f.diff(x)),f0)
    xp=(-at(f.diff(t))*inv)%f0
    xpp=(-(at(f.diff(t,2))+2*at(f.diff(x,t))*xp+at(f.diff(x,2))*xp**2)*inv)%f0
    v=at(u)
    vp=(at(u.diff(t))+at(u.diff(x))*xp)%f0
    vpp=(at(u.diff(t,2))+2*at(u.diff(x,t))*xp+at(u.diff(x,2))*xp**2+at(u.diff(x))*xpp)%f0
    def tr(g,c):
        return sum(int(((poly(x**j)*g)%c).nth(j)) for j in range(c.degree()))%p
    def row(g):
        return [tr(g,a)]+[tr(g*poly(x**j),b) for j in range(4)]
    def dot(aj,bj):
        return sum(c*d for c,d in zip(aj,bj))%p
    assert all((3*s**j+tr(h**j,b))%p==0 for j in range(1,4))
    assert all(dot(row(g),w)==0 for g in (poly(1),v,vp))
    assert dot(row(vpp),w)==second!=0
    assert (3*tr(v*v,a)-tr(v,a)**2)%p==fourier!=0
    constraints=[ [j*3*pow(s,j-1,p)%p]+[j*tr(h**(j-1)*poly(x**k),b)%p for k in range(4)] for j in range(1,4) ]
    mat=sp.Matrix(constraints+[row(v)])
    minors=[int(mat[:,[j for j in range(5) if j!=i]].det())%p for i in range(5)]
    assert any(minors)
    root_product=s**3*int(sp.resultant(b,h))%p
    assert root_product
    print(model,'t',t0,'pairing with second derivative',second,
          'twice Fourier product',fourier,'four-by-four minors',minors,'root product',root_product)

if __name__=='__main__':
    for case in models:
        check(*case)

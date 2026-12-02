"""Check the elliptic pencil on the septic line, using both spin and quartic invariants."""
from itertools import combinations
from pathlib import Path
import sys
root = Path(__file__).resolve().parents[1]
for sibling in ('spin', 'spin'):
    if (root / sibling / 'octic.py').is_file():
        sys.path.insert(0, str(root / sibling))
        break
import octic
import sympy as S

p = octic.p
x = [123,93,85,108,38,103,124]
# Trace-zero basis of the septuple representation.
V = [[int(i == j)-int(i == 6) for i in range(7)] for j in range(6)]

def mv(m, v):
    return [octic.dot(row, v) for row in m]

def pair_matrix(spin):
    return list(zip(*(mv(octic.C(v, octic.even, octic.odd), spin) for v in V)))

def linear_combination(a, vecs):
    return [sum(c*d for c,d in zip(a,col)) % p for col in zip(*vecs)]

def moving_planes(roots):
    s0,s1 = octic.kernel(octic.C(roots, octic.even, octic.odd))
    A,B = pair_matrix(s0), pair_matrix(s1)
    constraints = [list(row)+[0]*6 for row in A] + [[0]*6+list(row) for row in B]
    constraints += [list(b)+list(a) for b,a in zip(B,A)]
    sections = octic.kernel(constraints)
    assert len(sections) == 4

    # The pairs give linear lifts of a constant basis of (S_z / <x>)(1).
    choices = [(linear_combination(z[:6], V), linear_combination(z[6:], V)) for z in sections]
    (b0,b1),(c0,c1) = next((v,w) for v,w in combinations(choices,2) if len(octic.rref([roots,v[0],w[0]])[1]) == 3)
    return s0,s1,b0,b1,c0,c1

def mul(a,b):
    cs = [0] * (len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            cs[i+j] += u*v
    return [v%p for v in cs]

def add(a,b,k):
    return [(u+k*v)%p for u,v in zip(a,b)]

def fiber(t, roots, planes):
    unused_s0,unused_s1,b0,b1,c0,c1 = planes
    b = add(b0,b1,t); c = add(c0,c1,t)
    # Sum (x_i*U + b_i*V + c_i*W)^3 = L*U² + Q*U + R.
    L = [0]*2; Q = [0]*3; R = [0]*4
    for k, v,w in zip(roots,b,c):
        lin = [v,w]; quad = mul(lin,lin); cube = mul(lin,quad)
        L = add(L,lin,3*k*k); Q = add(Q,quad,3*k); R = add(R,cube,1)
    a,b,c,d,e = add(mul(Q,Q),mul(L,R),-4)
    i = (12*a*e - 3*b*d+c*c) % p
    j = (72*a*c*e+9*b*c*d-27*a*d*d-27*b*b*e-2*c**3) % p
    U = L[1]; Vv = -L[0]
    flex = (Q[0]*U*U+Q[1]*U*Vv+Q[2]*Vv*Vv) % p
    return i,j,flex

t=S.Symbol('t')
def interpolate(vals):
    d=len(vals)
    a=[([pow(v,k,p) for k in range(d)] + [y]) for v,y in enumerate(vals)]
    rr,h=octic.rref(a);assert h==list(range(d))
    return S.Poly.from_list([row[-1] for row in reversed(rr)],t,modulus=p)

def coefficients(f):
    return [int(f.nth(i))%p for i in range(f.degree()+1)]

if __name__=='__main__':
    planes=moving_planes(x)
    s0,s1=planes[:2]
    vals = [fiber(k,x,planes) for k in range(30)]
    I,J,F = [interpolate([v[idx] for v in vals[:n+1]]) for idx,n in enumerate((8,12,4))]
    assert all(all(poly.eval(k)%p == v[idx] for idx,poly in enumerate((I,J,F))) for k,v in enumerate(vals))
    Oc = S.Poly.from_list(octic.octic(s0,s1)[::-1],t,modulus=p)
    assert Oc.monic() == I.monic()
    D = 4*I**3 - J**2
    print('p,x',p,x,'spin section basis',s0,s1)
    for label,poly in [('spin octic',Oc),('I',I),('J',J),('discriminant',D),('flex',F)]:
        print(label,'coefficients rising',coefficients(poly),'degree',poly.degree(),'gcd with derivative degree',poly.gcd(poly.diff()).degree())
    print('gcd(I,J)',I.gcd(J).degree(),'gcd(I,F)',I.gcd(F).degree(), 'gcd(D,F)',D.gcd(F).degree(), 'octics ratio',int(I.LC())*pow(int(Oc.LC()),-1,p)%p)
    assert D.degree()==24 and D.gcd(D.diff()).degree()==0
    assert F.degree()==4 and F.gcd(F.diff()).degree()==0 and I.gcd(F).degree()==0 and D.gcd(F).degree()==0
    W=3*I.diff()*J-2*I*J.diff()
    # Numerator of the branch-value polynomial, reconstructed by 19 evaluations.
    # We use u = J²/I³ as the j-coordinate up to a fractional-linear substitution.
    assert all((J**2-k*I**3).degree()==24 for k in range(19))
    branch=interpolate([int(W.resultant(J**2-k*I**3))%p for k in range(19)])
    print('extra ramification',W.degree(),W.gcd(W.diff()).degree(),W.gcd(I*J*D).degree(), 'branch degree/double roots',branch.degree(),branch.gcd(branch.diff()).degree(), 'values at 0,4',int(branch.eval(0))%p,int(branch.eval(4))%p)
    assert W.degree()==18 and W.gcd(W.diff()).degree()==0 and W.gcd(I*J*D).degree()==0
    assert branch.degree()==18 and branch.gcd(branch.diff()).degree()==0 and branch.eval(0)%p and branch.eval(4)%p

"""Exact tangent-section tests on the two marked plane septics over F_1009."""
from itertools import combinations
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy import GF

p=1009
d=next(k for k in range(2,p) if pow(k,(p-1)//2,p)==p-1)
class K(tuple):
    def __new__(cls,a,b=0):
        if isinstance(a,cls): return a
        return super().__new__(cls,(a%p,b%p))
    def __add__(a,b):
        b=K(b);return K(a[0]+b[0],a[1]+b[1])
    __radd__=__add__
    def __neg__(a): return K(-a[0],-a[1])
    def __sub__(a,b):return a+(-K(b))
    def __rsub__(a,b):return K(b)+(-a)
    def __mul__(a,b):
        b=K(b);return K(a[0]*b[0]+d*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    __rmul__=__mul__
    def __truediv__(a,b):
        b=K(b);return a*K(b[0],-b[1])*pow((b[0]**2-d*b[1]**2)%p,-1,p)
    def __pow__(a,n):
        y=K(1)
        while n:
            if n%2:y=y*a
            a=a*a;n//=2
        return y

models=[
 (485, [[424,741,198,652,451,8,0,1],[179,57,667,490,405],[467,921,857],[-1]],
 [[1,999,99,968,862],[591,675,454,519,576],[873,932,458,324,453],[145,138,96,685],[939,849,327,902],[2,367,641],[375,936,657]]),
 (488, [[856,368,171,113,936,348,0,1],[466,986,337,665,900],[787,699,173],[-1]],
 [[1,156,380,346,315],[6,415,581,659,528],[503,213,855,495,261],[839,209,387,889],[606,598,827,700],[661,815,222],[203,829,614]])
]

def value(mon,x,t,dx=0,dt=0):
    return sum(k*(i if dx else 1)*(j if dt else 1)*x**(i-dx)*t**(j-dt)
               for i,j,k in mon if i>=dx and j>=dt)

def rational_row(v):
    assert all(v[i][1]==0 for i in range(3))
    for i in (3,5): assert v[i][0]==v[i+1][0] and (v[i][1]+v[i+1][1])%p==0
    return [v[0][0],v[1][0],v[2][0],2*v[3][0],2*d*v[3][1],2*v[5][0],2*d*v[5][1]]

def forms(rows):
    N=DomainMatrix.from_Matrix(sp.Matrix(rows)).convert_to(GF(p)).nullspace().to_Matrix()
    v=sp.symbols('a:'+str(N.rows)); u=[sum(int(k)*s for k,s in zip(col,v)) for col in N.T.tolist()]
    z = u[:3]
    a,b,c,e = u[3:]
    def P(f):return sp.Poly(f,*v,modulus=p).as_expr()
    q=P(sum(h*h for h in z)+2*(a*a+d*b*b+c*c+d*e*e))
    f=P(sum(h**3 for h in z)+2*(a**3+3*d*a*b*b+c**3+3*d*c*e*e))
    return v,q,f

def smooth(rows):
    a,q,c=forms(rows);assert len(a)==4
    def P(f):return sp.Poly(f,*a,modulus=p).as_expr()
    minors=[P(q.diff(a[i])*c.diff(a[j])-q.diff(a[j])*c.diff(a[i])) for i,j in combinations(range(4),2)]
    for i,v in enumerate(a):
        sub={v:1,**{h:0 for h in a[:i]}}
        eq=[h.subs(sub) for h in [q,c,*minors]]
        if i==3:
            if not any(int(u)%p for u in eq): return False
        elif list(sp.groebner(eq,*a[i+1:],modulus=p,order='grevlex'))!=[1]: return False
    return True

def check_model(which, coefficients, numerator):
    equation = [(i,j,k) for j,row in enumerate(coefficients) for i,k in enumerate(row) if k]
    section = [(i,j,k) for i,row in enumerate(numerator) for j,k in enumerate(row) if k]
    t, branch, node_poly, expected = {
        485: (4, 778, [469,194,388,-384,1], 736),
        488: (216, 244, [22,-216,322,-116,1], 528),
    }[which]
    assert t != branch and sum(k*t**i for i,k in enumerate(node_poly)) % p
    x = sp.symbols('x')
    fibre = sp.Poly(sum(k*x**i*t**j for i,j,k in equation), x, modulus=p)
    factors = fibre.factor_list()[1]
    assert sorted((h.degree(), e) for h,e in factors) == [(1,1)]*3 + [(2,1)]*2

    roots = [K(-int(h.nth(0))) for h,e in factors if h.degree() == 1]
    for factor, multiplicity in factors:
        if factor.degree() == 2:
            b, c = map(int, (factor.nth(1), factor.nth(0)))
            scaled_discriminant = (b*b-4*c)*pow(d, -1, p) % p
            v = int(sp.sqrt_mod(scaled_discriminant,p))
            roots.extend(K(-b, sign*v)/2 for sign in (1,-1))
    assert len(set(roots)) == 7 and all(value(equation,r,t) == K(0) for r in roots)

    u = [value(section,r,t) for r in roots]
    derivative = []
    for root in roots:
        root_derivative = -value(equation,root,t,dt=1) / value(equation,root,t,dx=1)
        derivative.append(value(section,root,t,dt=1) + value(section,root,t,dx=1)*root_derivative)
    assert sum(u,K(0)) == sum(derivative,K(0)) == K(0)

    tangent_rows = [rational_row(v) for v in ([K(1)]*7, u, derivative)]
    assert smooth(tangent_rows)
    permutation = (0,1,2,4,3,6,5)
    second_rows = [rational_row([v[i] for i in permutation]) for v in (u, derivative)]
    both_rows = tangent_rows + second_rows
    variables, quadratic, cubic = forms(both_rows)
    assert len(variables) == 2
    a, b = variables
    resultant = sp.resultant(quadratic.subs(b,1), cubic.subs(b,1), a)
    assert int(resultant) % p == expected
    at_infinity = {a:1, b:0}
    assert any(int(f.subs(at_infinity)) % p for f in (quadratic, cubic))
    print(which, 't', t, 'square root of', d, 'roots', roots,
          'permutation', permutation, 'resultant', expected)
    print('Rows', [[i%p for i in row] for row in both_rows])

for model in models:
    check_model(*model)

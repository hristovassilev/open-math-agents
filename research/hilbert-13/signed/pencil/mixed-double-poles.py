"""Exact rank and ramification checks for the two kinds of cubic double pole."""
from fractions import Fraction
from itertools import combinations_with_replacement
import sympy as s

x,q=s.symbols("x q")
for d,repeat,checks in [
    (x**2*(x+1),x,[((0,1,3,4,5),s.Rational(7,64))]),
    (x*(x-1)**2,x-1,[((0,1,2,3,4),-21*(81*q-32)/512),
                        ((0,2,3,4,5),-21*(413*q-128)/512)]),
]:
    n=q*x**7+1
    h=s.cancel((n.diff(x)*d-n*d.diff(x))/repeat)
    rows=[]
    for pol in [d**2,n*d,n**2,x**2*d,x*d]:
        rem=s.Poly(s.rem(pol,h,x),x)
        rows.append([s.cancel(rem.nth(i)) for i in range(8)])
    for indices,want in checks:
        found=s.factor(s.Matrix(rows)[:,indices].det(method="domain-ge"))
        assert s.simplify(found-want)==0
        print(d,indices,found)

signatures=[]
for same in [False,True]:
    for m in range(4,232):
        if (same and m%2) or (not same and m%2==0):
            continue
        exceptional=1 if same else 2
        max_points=(m-2)//4+2 if same else m//4+1
        allowed=[(e,i) for e,i in [(2,2),(3,2),(3,4),(4,4),(5,4),(6,4),(7,6)] if m%e==0]
        for k in range(3-exceptional,6):
            for ordinary in combinations_with_replacement(allowed,k):
                area=-2+Fraction(3,4)*exceptional+sum(1-Fraction(1,e) for e,i in ordinary)
                if not 0<m*area<=Fraction(11,2):
                    continue
                genus=(4*exceptional+sum(i for e,i in ordinary)-12)//2
                free=2*m+4-exceptional*(m-max_points)-sum(m-m//e for e,i in ordinary)
                if genus<0 or 19>m*genus+m-1 or free<0 or free+k+exceptional-3<2:
                    continue
                signatures.append((m,exceptional,ordinary,free))
expected=[(21,2,((3,4),),2), (24,1,((3,4),(3,4)),3),
          (28,1,((2,2),(7,6)),2), (30,1,((3,4),(3,4)),3),
          (36,1,((3,4),(3,4)),2), (42,1,((3,4),(3,4)),2)]
assert signatures==expected
for row in signatures:
    print("Degree, number of exceptional targets, ordinary orders/indices, free:",row)

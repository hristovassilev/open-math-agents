"""Verify the trace identities for the explicit quadratic splitting of the spin line."""
import sympy as sp

a,b,c,x = sp.symbols("a b c x")
f = sp.Poly(x**7+a*x**3+b*x**2+c*x+1, x)
powers = [7]
for m in range(1,9):
    recent = sum(f.nth(7-j)*powers[m-j] for j in range(1,min(8,m)))
    powers.append(sp.expand(-recent-(m*f.nth(7-m) if m<=7 else 0)))

def trace(value):
    return sp.factor(sum(k*powers[m] for (m,),k in sp.Poly(value,x).terms()))

h = x**4 + 4*a/7 - 5*b*x**3/(4*a) + (25*b**2-24*a*c)*x**2/(16*a**2)
d = (768*a**5 + 7840*a**2*b + 4032*a**2*c**2 - 12600*a*b**2*c + 4375*b**4)/(1792*a**4)
assert [trace(h), trace(x*h), trace(x**2*h)] == [0,0,0]
assert sp.cancel(trace(h**2)-4*a*d) == 0 and trace(x**4) == -4*a
assert d.subs({a:1,b:0,c:0}) == sp.Rational(3,7)
print("All five trace identities passed. The radicand at (1,0,0) is 3/7.")

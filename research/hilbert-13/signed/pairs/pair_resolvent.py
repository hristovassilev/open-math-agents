"""A degree-21 pair-sum resolvent and its rational reconstruction over Q(a,b,c)."""
import sympy as sp

s, t, X, a, b, c = sp.symbols("s t X a b c")
f = X**7 + a*X**3 + b*X**2 + c*X + 1
remainder = sp.Poly(sp.rem(f, X**2-s*X+t, X), X)
u = -remainder.nth(1)
v = -remainder.nth(0)
chain = sp.subresultants(u, v, t)
linear = chain[-2]
R = chain[-1]
assert sp.degree(R,s) == 21 and sp.LC(sp.Poly(R,s)) == -1
assert sp.degree(linear,t) == 1
A, B = sp.Poly(linear,t).all_coeffs()
assert sp.expand(A - (-42*s**10 + 42*a*s**6 + 14*b*s**5 - 42*c*s**4 + 14*s**3
                       + 4*a**2*s**2 - 4*a*b*s + b**2)) == 0
assert sp.expand(B - (14*s**12 + 8*a*s**8 + 17*b*s**7 + 14*c*s**6 - 70*s**5
                     - 6*a**2*s**4 - 3*a*b*s**3 + (3*b**2-6*a*c)*s**2
                     + (2*a+3*b*c)*s-b)) == 0
special = {a:0,b:0,c:0}
r = sp.Poly(R.subs(special),s)
h = sp.Poly(A.subs(special),s)
assert r.as_expr() == -s**21+57*s**14+289*s**7-1
assert r.gcd(r.diff()).degree() == r.gcd(h).degree() == 0
print("Degree", sp.degree(R,s), "number of terms", len(sp.Poly(R,s,a,b,c).terms()))
print("Resolvent at a=b=c=0:", r.as_expr())
print("Linear subresultant at a=b=c=0:", sp.factor(linear.subs(special)))
print("gcd(R, dR/ds) at specialization:", r.gcd(r.diff()).as_expr())
print("gcd(R, coeff_t linear) at specialization:", r.gcd(h).as_expr())

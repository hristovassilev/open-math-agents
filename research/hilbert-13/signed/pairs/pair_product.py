"""Exact pair-product eliminant and inverse for the reduced septic."""
import sympy as sp

x, s, p, a, b, c = sp.symbols("x s p a b c")
f = x**7 + a*x**3 + b*x**2 + c*x + 1
remainder = sp.Poly(sp.rem(f, x**2 - s*x + p, x), x)
A, B = remainder.all_coeffs()
assert sp.expand(A-(s**6-5*p*s**4+6*p**2*s**2-p**3+a*(s**2-p)+b*s+c)) == 0
assert sp.expand(B-(1-p*(s**5-4*p*s**3+3*p**2*s+a*s+b))) == 0
chain = sp.subresultants(A, B, s)
R = sp.Poly(chain[-1], p)
linear = sp.Poly(chain[-2], s)
assert R.degree() == 21 and R.LC() == -1
assert linear.degree() == 1
R = -R
D, N = linear.all_coeffs()
# Cross-check by a second method, the characteristic polynomial of the second exterior power.
sample = {a: 1, b: 2, c: 3}
poly = sp.Poly(f.subs(sample), x)
companion = sp.zeros(7)
for j in range(6):
    companion[j+1,j] = 1
for i in range(7):
    companion[i,6] = -poly.nth(i)
from itertools import combinations
pairs = list(combinations(range(7), 2))
exterior = sp.Matrix(21, 21, lambda i, j: companion.extract(pairs[i], pairs[j]).det())
test = sp.Poly(R.as_expr().subs(sample), p)
assert test == sp.Poly(exterior.charpoly(p).as_expr(), p)
assert test.gcd(test.diff()).degree() == test.gcd(sp.Poly(D.subs(sample),p)).degree() == 0
print("Degree and terms:", R.degree(), len(sp.Poly(R.as_expr(),p,a,b,c).terms()))
print("Pair-product resolvent:", sp.collect(R.as_expr(),p))
print("At (1,2,3):", test.as_expr())
print("GCDs of sampled resolvent against its derivative and inverse denominator: 1, 1")

# A split finite-field fiber also tests the infinitesimal effect of moving the coefficients.
prime = 251
av, bv, cv = 0, 29, 220
roots = [u for u in range(prime) if (u**7+av*u**3+bv*u*u+cv*u+1)%prime == 0]
assert len(roots) == 7
derivatives = [tuple(-u**i * pow((7*u**6+3*av*u*u+2*bv*u+cv)%prime,-1,prime)%prime
                     for i in (3,2,1)) for u in roots]
entries = []
for i,j in pairs:
    v = roots[i] * roots[j] % prime
    dv = tuple((derivatives[i][k]*roots[j]+derivatives[j][k]*roots[i]) % prime for k in range(3))
    entries.append((v,dv))


def rank_mod(rows,ell):
    matrix = [r[:] for r in rows]
    rank = 0
    for j in range(len(matrix[0])):
        i = next((i for i in range(rank,len(rows)) if matrix[i][j]%ell),None)
        if i is None:
            continue
        matrix[i],matrix[rank] = matrix[rank],matrix[i]
        scale = pow(matrix[rank][j]%ell,-1,ell)
        matrix[rank] = [x*scale%ell for x in matrix[rank]]
        for i in range(rank+1,len(rows)):
            t = matrix[i][j]
            matrix[i] = [(x-t*y)%ell for x,y in zip(matrix[i],matrix[rank])]
        rank += 1
    return rank


def transformation_rank(entries,d):
    rows = []
    for z,dz in entries:
        rows.append([pow(z,i,prime) for i in range(2*d+1)]
                    + [v*pow(z,i,prime)%prime for v in dz for i in range(2*d-1)])
    return rank_mod(rows,prime)


print("Product-values distinct at finite fiber:", len(set(v for v,dv in entries)))
print("Möbius and quadratic transformation ranks:", *(transformation_rank(entries,d) for d in (1,2)))

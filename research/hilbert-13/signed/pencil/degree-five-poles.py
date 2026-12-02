"""Pencils with Q=x²+s x: moduli rank and possible pullback signatures."""
from fractions import Fraction
from itertools import combinations_with_replacement
import sympy as sp

x, s = sp.symbols("x s")
N, Q = x**7 + 1, x**2 + s*x
H = sp.expand(N.diff(x)*Q - N*Q.diff(x))
velocities = [Q**2, N*Q, N**2, x**3*Q, x*Q]
rows = []
for poly in velocities:
    rem = sp.Poly(sp.rem(poly, H, x), x)
    rows.append([rem.nth(i) for i in range(8)])
matrix = sp.Matrix(rows)
minor1 = sp.factor(matrix[:, [0, 1, 2, 3, 4]].det())
minor2 = sp.factor(matrix[:, [0, 2, 3, 4, 5]].det())
assert sp.degree(sp.gcd(minor1, minor2), s) == 0
print("Minors with no common zero:", minor1, minor2)

cases = []
for exceptional in [1, 2]:
    for m in range(4, 236):
        if exceptional == 2 and m % 5 == 0:
            continue
        order_index = [(e, i) for e, i in [(2,2),(3,2),(3,4),(4,4),(5,4),(6,4),(7,6)]
                       if m % e == 0]
        for k in range(3-exceptional, 7):
            for ordinary in combinations_with_replacement(order_index, k):
                area = -2 + exceptional*Fraction(4, 5)
                area += sum(1-Fraction(1,e) for e,_ in ordinary)
                if not 0 < m*area <= Fraction(28,5):
                    continue
                genus = (4*exceptional + sum(i for _,i in ordinary) - 12)//2
                if genus < 0 or 19 > m*genus + m - 1:
                    continue
                special_defect = m - (m-2)//5 - 2 if exceptional == 1 else 2*(m - m//5 - 1)
                free = 2*m+4 - special_defect - sum(m-m//e for e,_ in ordinary)
                if free >= 0 and free+exceptional+k-3 >= 2:
                    cases.append((m, exceptional, ordinary, free))
assert cases == [(7, 1, ((7,6),(7,6)), 2)] + [
    (m, 1, ((3,4),(3,4)), 2) for m in (21,24,27)]
print("Degree, distinct exceptional target branches, ordinary types, free ramification:", cases)

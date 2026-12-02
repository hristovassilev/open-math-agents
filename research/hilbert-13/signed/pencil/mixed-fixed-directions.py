"""Check the genus-four pencil at a named direction and enumerate its possible pullbacks."""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, permutations
from sympy import Poly, discriminant, gcd, symbols
from sympy.combinatorics import Permutation, PermutationGroup

x, t = symbols("x t")
denominator = x**3 + x**2 + x
numerator = x**7 + 1
jacobian = numerator.diff(x)*denominator - numerator*denominator.diff(x)
slope = x*denominator.diff(x) - denominator
for equation, degree in [(numerator + t*denominator, 9), (jacobian - t*slope, 10)]:
    branch = Poly(discriminant(equation, x), t)
    assert branch.degree() == degree and gcd(branch, branch.diff()).degree() == 0
    print("Degree and squarefreeness of finite branch divisor:", degree, True)
assert gcd(Poly(jacobian, x), Poly(slope, x)).degree() == 0

order_indices = [(2, 2), (3, 2), (3, 4), (4, 4), (5, 4), (6, 4), (7, 6)]
cycle_type = {
    (2, 2): (1, 1, 1, 2, 2), (3, 2): (1, 1, 1, 1, 3), (3, 4): (1, 3, 3),
    (4, 4): (1, 2, 4), (5, 4): (1, 1, 5), (6, 4): (2, 2, 3), (7, 6): (7,),
}
perms = [Permutation(list(s), size=7) for s in permutations(range(7))]
def cycles(s):
    return tuple(sorted(map(len, s.full_cyclic_form)))

signatures = {}
survivors = []
for special in [(2, 2), (4, 4), (6, 4)]:
    q, exceptional_index = special
    for m in range(5, 274):
        if m % q != q//2:
            continue
        ordinary = [(e, index) for e, index in order_indices if m % e == 0]
        for k in range(2, 6):
            for entries in combinations_with_replacement(ordinary, k):
                area = -2+1-Fraction(1,q) + sum(1-Fraction(1,e) for e, _ in entries)
                if not 0 < m*area <= Fraction(13,2):
                    continue
                gz = (exceptional_index + sum(i for _, i in entries) - 12)//2
                if gz < 0 or 23 > m*gz + m-1:
                    continue
                free = 2*m+6 - (m-m//q-1) - sum(m-m//e for e, _ in entries)
                if free < 0 or free+k-2 < 2:
                    continue
                assert k == 2
                signature = (special, *entries)
                if signature not in signatures:
                    a,b,c = (cycle_type[item] for item in signature)
                    g = next(p for p in perms if cycles(p) == a)
                    signatures[signature] = Counter(PermutationGroup([g,p]).order() for p in perms
                                                     if cycles(p)==b and cycles(g*p)==c)
                if signatures[signature][2520]:
                    survivors.append((m, tuple(i[0] for i in signature), free))

print("Orders of generated groups for each triangle:", signatures)
print("Remaining cases (degree, branch orders, free ramification):", survivors)
assert survivors == [(21, (2,7,7), 2), (42, (4,2,7), 2), (27, (6,3,3), 2)]

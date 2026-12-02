"""Ramification bounds and exact certificates for the generic septic pencil."""
from fractions import Fraction
from itertools import combinations_with_replacement, permutations

import sympy as sp


def branch_certificates():
    x, v, z = sp.symbols("x v z")
    denominator = x**3 + x**2 + x
    numerator = x**7 + v*x + 1
    critical = sp.expand(numerator.diff(x)*denominator - numerator*denominator.diff(x))
    variable_denominator = critical.diff(v)
    assert sp.gcd(critical.subs(v, 0), variable_denominator) == 1
    discriminant = sp.discriminant(critical, x)
    assert sp.degree(discriminant, v) == 10
    assert sp.degree(sp.gcd(discriminant, discriminant.diff(v)), v) == 0
    numerator = numerator.subs(v, 0)
    critical = critical.subs(v, 0)
    values = sp.resultant(critical, numerator + z*denominator, x)
    assert sp.degree(values, z) == 9
    assert sp.degree(sp.gcd(values, values.diff(z)), z) == 0
    velocities = [denominator**2, numerator*denominator, x**2*denominator,
                  x*denominator, numerator*x**2, numerator*x]
    rows = []
    for velocity in velocities:
        remainder = sp.Poly(sp.rem(velocity, critical, x), x)
        rows.append([remainder.nth(i) for i in range(9)])
    minor = sp.Matrix(rows)[:, :6].det()
    assert minor == -sp.Rational(7, 16)
    print("Finite simple critical-value counts: 10, 9. Moduli minor:", minor)


def signatures():
    possibilities = []
    for exceptional_order, exceptional_index in [(2, 2), (4, 4), (6, 4)]:
        for m in range(5, 274):
            if m % exceptional_order != exceptional_order // 2:
                continue
            options = [(e, i) for e, i in [(2, 2), (3, 2), (3, 4), (4, 4),
                                             (5, 4), (6, 4), (7, 6)] if m % e == 0]
            for k in range(2, 8):
                for ordinary in combinations_with_replacement(options, k):
                    delta = -1 - Fraction(1, exceptional_order)
                    delta += sum(1 - Fraction(1, e) for e, _ in ordinary)
                    if not 0 < m*delta <= Fraction(13, 2):
                        continue
                    g_z = (exceptional_index + sum(i for _, i in ordinary) - 12)//2
                    free = (2*m + 6 - (m - m//exceptional_order - 1)
                            - sum(m - m//e for e, _ in ordinary))
                    if g_z >= 0 and 23 <= m*g_z + m - 1 and free >= 0 and free + k - 2 >= 4:
                        possibilities.append((m, exceptional_order, ordinary, g_z, free))
    expected = [(63, 2, ((3, 4), (7, 6)), 0, 5),
                (105, 2, ((3, 4), (7, 6)), 0, 4),
                (30, 4, ((3, 4), (3, 4)), 0, 4)]
    assert possibilities == expected
    for case in possibilities:
        print("Degree, exceptional order, ordinary (order,index), target root genus, free:", case)


def triangle_groups():
    from sympy.combinatorics import Permutation, PermutationGroup
    from collections import Counter

    fixed = Permutation(0, 1, 2)(3, 4, 5).resize(7)
    for second, third, expected in [
        ({1: 3, 2: 2}, {7: 1}, {168: 36}),
        ({1: 1, 3: 2}, {1: 1, 2: 1, 4: 1}, {168: 72}),
    ]:
        counts = Counter()
        for perm in permutations(range(7)):
            candidate = Permutation(list(perm))
            if candidate.cycle_structure == second and (fixed*candidate).cycle_structure == third:
                counts[PermutationGroup([fixed, candidate]).order()] += 1
        assert counts == expected
        print("Orders and counts for the candidate generating pairs:", dict(counts))


if __name__ == "__main__":
    branch_certificates()
    signatures()
    triangle_groups()

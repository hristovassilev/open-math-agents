"""Degree-720 Euler characteristics, computed from eigenweights in Schur modules."""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import factorial


def schur_character(shape, cycles):
    # Frobenius coefficient in the Vandermonde times the power sums.
    n = len(shape)
    target = tuple(row + n - i - 1 for i, row in enumerate(shape))
    powers = Counter({(0,) * n: 1})
    for cycle in cycles:
        new = Counter()
        for exps, count in powers.items():
            for i in range(n):
                v = list(exps)
                v[i] += cycle
                if v[i] <= target[i]:
                    new[tuple(v)] += count
        powers = new
    total = 0
    for a in permutations(range(n)):
        # identity term is x_1^{n-1}x_2^{n-2}... .
        sig = (-1) ** sum(x > y for j, x in enumerate(a) for y in a[j + 1:])
        rem = tuple(target[i] - (n - 1 - a[i]) for i in range(n))
        total += sig * powers[rem]
    return total


def powers_of_cycles(cycles, k):
    from math import gcd
    return sum(([c // gcd(c, k)] * gcd(c, k) for c in cycles), [])


def cyclic_weights(shape, cycles, order):
    from cmath import exp, pi
    chars = [schur_character(shape, powers_of_cycles(cycles, k)) for k in range(order)]
    ev = [sum(chars[k] * exp(-2j * pi * k * j / order) for k in range(order)) / order
          for j in range(order)]
    weights = [round(z.real) for z in ev]
    assert all(abs(z - w) < 1e-9 for z,w in zip(ev,weights))
    return weights


def chi(d, table):
    # Local order in a frame of eigenweight j is the least r >= 0 with
    # r = j + m (mod e), for a divisor containing m reduced branch fibres.
    return d * Fraction(9, 7) - sum(
        Fraction((j + m) % e, e) * mult * number
        for number, e, m, ww in table for j, mult in enumerate(ww))


if __name__ == "__main__":
    shapes = [(7,), (6,1), (5,2), (4,3), (5,1,1), (4,1,1,1), (4,2,1), (3,2,2)]
    bs = [(3, 2, 1, [2,2,1,1,1]), (1, 6, 3, [3,2,2]), (1, 7, 2, [7])]
    for shape in shapes:
        tables = [(n,e,m,cyclic_weights(shape,c,e)) for n,e,m,c in bs]
        if shape == (4,1,1,1):
            for extra in ([1,2,4],[3,5,6]):
                half = [(n,e,m, [w//2 for w in ws] if e!=7 else
                         [1+int(j in extra) for j in range(e)]) for n,e,m,ws in tables]
                print(shape,extra,half,chi(10,half))
        else:
            print(shape,tables,chi(sum(tables[0][-1]),tables))

"""Necessary numerical signatures for descent of the signed septic pencil.

Only Python's standard library is used. The accompanying proof explains
the dimension, ramification and group conditions entering this enumeration.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement, permutations

def possible_signatures():
    choices = defaultdict(list)
    for m in range(4, 197):
        if m % 3 == 0:
            continue
        orders = [e for e in (2, 4, 5, 7) if m % e == 0]
        for k in range(2, 6):
            for es in combinations_with_replacement(orders, k):
                area = Fraction(-2) + Fraction(2, 3) + sum(1-Fraction(1,e) for e in es)
                if area <= 0 or m*area > Fraction(14,3):
                    continue
                indices = 4 + sum({2:2, 4:4, 5:4, 7:6}[e] for e in es)
                if indices < 12:
                    continue
                free = 2*m + 4 - (m - m//3 - 1) - sum(m - m//e for e in es)
                if free + k-2 < 2:
                    continue
                choices[(3,)+es].append((m, (indices-12)//2))
    return choices

def compose(x, y):
    return tuple(x[i] for i in y)

def cycle_type(p):
    seen = set()
    cycles = []
    for i in range(7):
        if i in seen:
            continue
        length = 0
        while i not in seen:
            seen.add(i)
            length += 1
            i = p[i]
        cycles.append(length)
    return tuple(sorted(cycles))

def generated_order(x, y):
    identity = tuple(range(7))
    reached, stack = {identity}, [identity]
    while stack:
        p = stack.pop()
        for g in (x, y):
            pg = compose(p, g)
            if pg not in reached:
                reached.add(pg)
                stack.append(pg)
    return len(reached)

def hurwitz_triples():
    double_three = (1, 2, 0, 4, 5, 3, 6)
    return Counter(generated_order(double_three, s) for s in permutations(range(7))
                   if cycle_type(s)==(1,1,1,2,2) and cycle_type(compose(double_three,s))==(7,))

if __name__ == "__main__":
    orders = hurwitz_triples()
    assert orders == {168:36}
    print("Orders in the (3,2,7) test:", dict(orders))
    possibilities = possible_signatures()
    for sig, values in possibilities.items():
        print(sig, "(degree, quotient genus)", values)
    possibilities.pop((3,2,7))
    survivors = sorted((m, gz, sig) for sig, data in possibilities.items()
                       for m,gz in data if 17 <= m*gz + m-1)
    assert survivors == [(7,2,(3,7,7))]
    print("After the hyperelliptic genus bound:", survivors)

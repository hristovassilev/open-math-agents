"""Check the integers and boundary cycle used in the 900-cover note."""

from math import comb, factorial, gcd, lcm


def permutation_order(permutation):
    seen = set()
    lengths = []
    for origin in range(len(permutation)):
        if origin in seen:
            continue
        vertex = origin
        length = 0
        while vertex not in seen:
            seen.add(vertex)
            vertex = permutation[vertex]
            length += 1
        lengths.append(length)
    return lcm(*lengths), sorted(lengths)


labels = 900
height_multiple = labels * (labels - 1)
splitting_degree = factorial(7)
denominator = lcm(4, 5, 6)
weights = tuple(denominator // order for order in (4, 5, 6))
score_multiple = height_multiple * denominator // gcd(
    height_multiple * denominator, splitting_degree
)
minimum_degree = (score_multiple + max(weights) - 1) // max(weights)
assert (height_multiple, weights, score_multiple, minimum_degree) == (
    809100, (15, 12, 10), 67425, 4495
)
assert 67**2 < minimum_degree <= 68**2
cycle_order, cycle_lengths = permutation_order([1, 2, 3, 0, 5, 4, 6])
assert cycle_order == 4 and cycle_lengths == [1, 2, 4]
assert sum(length - 1 for length in cycle_lengths) % 2 == 0
assert all(order % cycle_order for order in (1, 2, 6, 7))
lower_bound = comb(labels, labels // 2) // 2
assert lower_bound > splitting_degree
print(f"Root height multiple: {height_multiple:,}")
print(f"Integral pole score multiple: {score_multiple:,}")
print(f"Minimum degree of original coefficient curve: {minimum_degree:,}")
print("Simultaneous degree cutoff: 67")
print(f"Four-pole permutation cycles: {cycle_lengths}")
print(f"Marked-place residue lower bound has {len(str(lower_bound))} digits")

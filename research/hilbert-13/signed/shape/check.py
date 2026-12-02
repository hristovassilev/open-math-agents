"""Check the moments of unordered pair and triple sums for the reduced septic."""
from itertools import combinations
from math import comb

def coefficient(r, k):
    return sum((-1)**(j-1) * j**(k-1)*comb(7, r-j) for j in range(1,r+1))

tables={2:[-1,-9,-25,-57], 3:[-8,-10,40,302]}
for r, expected in tables.items():
    assert [coefficient(r,k) for k in range(4,8)]==expected

# Exact test on every subset of a split finite-field septic, scaled to
# constant term one in F_251 (seventh powering is bijective there).
p=251
roots=[i for i in range(p) if (i**7+29*i*i+220*i+1)%p==0]
assert len(roots)==7
for r in tables:
    sums=[sum(xs)%p for xs in combinations(roots,r)]
    for k in range(1,8):
        assert sum(s**k for s in sums)%p==(coefficient(r,k)*sum(x**k for x in roots))%p
    print(r, 'moments 4 through 7:', tables[r])

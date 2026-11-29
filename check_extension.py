"""Verify and print an extension of OEIS A007497. Python 3 standard library.

Usage: python3 check_extension.py extension-proof-data.json [--print-terms]
The supplied starting integer is the published a(1500) on OEIS. Every
subsequent factorization, primality proof, and divisor sum is checked here.
"""
import json
import sys
from functools import lru_cache
from math import gcd, prod
from pathlib import Path


def verify(data):
    term = data["initial_term"]
    through = data["through"]
    assert 1500 < through <= 1600
    assert len(data["factorizations"]) == through-1500
    certificates = data["prime_certificates"]

    @lru_cache(None)
    def prove_prime(p):
        assert type(p) is int and p >= 2
        if p == 2:
            return
        factors = certificates[str(p)]
        assert len({q for q, e, w in factors}) == len(factors)
        assert all(2 <= q < p and e > 0 for q, e, w in factors)
        assert prod(q**e for q, e, w in factors) == p-1
        for q, e, w in factors:
            prove_prime(q)
            assert pow(w, p-1, p) == 1
            assert gcd(pow(w, (p-1)//q, p)-1, p) == 1
        # For each prime r | p, the order of w modulo r contains
        # the entire q-part of p-1. Thus p-1 divides r-1, forcing r=p.

    # 8/3 < exp(1) < 11/4 by the Taylor series, so 7 < log n < 8.
    assert 11**7 < 1500*4**7 and 1600*3**8 < 8**8
    for n, factors in enumerate(data["factorizations"], start=1500):
        assert len({p for p, e in factors}) == len(factors)
        assert all(e > 0 for p, e in factors)
        assert prod(p**e for p, e in factors) == term
        for p, e in factors:
            prove_prime(p)
        next_term = prod((p**(e+1)-1)//(p-1) for p, e in factors)
        assert 4*term < next_term < 14*term
        assert next_term % 9 == 0
        yield n+1, next_term
        term = next_term


if __name__ == "__main__":
    assert __debug__, "Run without -O"
    rows = list(verify(json.loads(Path(sys.argv[1]).read_text())))
    if "--print-terms" in sys.argv[2:]:
        for n, a in rows:
            print(n, a)
    else:
        print(f"Certified {len(rows)} terms, indices {rows[0][0]} through {rows[-1][0]}.")

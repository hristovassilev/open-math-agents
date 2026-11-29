"""Verify A007497's upper-ratio certificate. Run with Python 3 and SymPy installed.

Only factor generation uses SymPy. The checker independently verifies all
factorizations and all claimed primalities. Every numerical decision uses
integer arithmetic. Run without -O so assertions remain enabled.
"""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt
from sympy import factorint

SCALE = 10**15
PREFIX = 250
CUTOFF = 20_000


def ceil_div(a, b):
    return -(-a // b)


def unit_log(a, b):
    """Return integers lo, hi enclosing SCALE*log(a/b), for 1 <= a/b <= 2."""
    assert b <= a <= 2*b
    # For u=(a-b)/(a+b) in [0,1/3], log(a/b)=2*atanh(u).
    lo_u = (a-b)*SCALE // (a+b)
    hi_u = ceil_div((a-b)*SCALE, a+b)
    lo_power, hi_power = lo_u, hi_u
    lo_sum = hi_sum = 0
    for j in range(15):
        lo_sum += lo_power // (2*j+1)
        hi_sum += ceil_div(hi_power, 2*j+1)
        lo_power = lo_power*lo_u**2 // SCALE**2
        hi_power = ceil_div(hi_power*hi_u**2, SCALE**2)
    # Omitted tail <= 2*(1/3)^31 / [31*(1-1/9)] < 1/SCALE.
    return 2*lo_sum, 2*hi_sum+1


LN2 = unit_log(2, 1)


def log_interval(a, b=1):
    """Return scaled, outward-rounded bounds on log(a/b) for a >= b > 0."""
    assert a >= b > 0
    k = a.bit_length() - b.bit_length()
    if a < b << k:
        k -= 1
    lo, hi = unit_log(a, b << k)
    return k*LN2[0]+lo, k*LN2[1]+hi


@lru_cache(None)
def certified_factors(m):
    factors = {int(p): int(e) for p, e in factorint(m).items()}
    product = 1
    for p, e in factors.items():
        assert e >= 1
        certify_prime(p)
        product *= p**e
    assert product == m
    return factors


@lru_cache(None)
def certify_prime(p):
    assert p >= 2
    if p in (2, 3):
        return
    # Full Lucas certificate, allowing a separate witness for each q | p-1.
    # For every prime r | p, the witness's order modulo r is divisible
    # by the full power of q in p-1. Hence p-1 divides r-1 and r=p.
    for q in certified_factors(p-1):
        for a in range(2, p):
            if pow(a, p-1, p) == 1 and gcd(pow(a, (p-1)//q, p)-1, p) == 1:
                break
        else:
            raise ValueError(f"No Lucas witness for {p} at {q}")


def verify_prefix():
    term = 2
    factors = Counter({2: 1})
    for n in range(1, PREFIX):
        next_term = 1
        next_factors = Counter()
        for p, e in factors.items():
            geometric = (p**(e+1)-1) // (p-1)
            next_term *= geometric
            next_factors.update(certified_factors(geometric))
        if n >= 2:
            assert SCALE*next_term < 2*log_interval(n)[0]*term
        term, factors = next_term, next_factors
    return log_interval(term)


def primes_below(limit):
    prime = bytearray([1])*limit
    prime[:2] = b'\x00\x00'
    for p in range(2, isqrt(limit-1)+1):
        if prime[p]:
            start = p*p
            prime[start::p] = b'\x00'*len(range(start, limit, p))
    return (p for p in range(2, limit) if prime[p])


def build_envelope():
    limit = 200_000
    tail_slope = Fraction(1, 2_000_000)
    items = []
    for p in primes_below(limit):
        cost = log_interval(p)[0]
        power = p
        while power <= 10**9:
            den = p*(power-1)
            gain = unit_log(den+p-1, den)[1]
            slope = Fraction(gain, cost)
            if slope > tail_slope:
                items.append((slope, cost, gain))
            power *= p
    items.sort(reverse=True)
    weights = [0]
    gains = [0]
    for _, cost, gain in items:
        weights.append(weights[-1]+cost)
        gains.append(gains[-1]+gain)

    def envelope(x):
        i = bisect_right(weights, x)-1
        slope = items[i][0] if i < len(items) else tail_slope
        return gains[i] + ceil_div((x-weights[i])*slope.numerator, slope.denominator)

    return envelope


def verify_tail_constants():
    # gamma <= H_k-log(k) for every k.
    k = 2000
    harmonic_upper = sum(ceil_div(SCALE, j) for j in range(1, k+1))
    gamma_upper = harmonic_upper-log_interval(k)[0]
    assert gamma_upper < log_interval(1782, 1000)[0]
    assert log_interval(404)[0] > 6*SCALE
    assert log_interval(CUTOFF)[0] > 99*SCALE//10
    assert log_interval(99, 5)[0] > 2*SCALE
    high_log_19_8 = log_interval(99, 5)[1]
    assert log_interval(high_log_19_8, SCALE)[1] < 11*SCALE//10
    assert 218*99-1782*11-1100 > 0


def main():
    assert __debug__, "Run without Python's -O option"
    assert 18*SCALE < 8*31*3**31
    assert log_interval(200_000)[0] > 10*SCALE and LN2[0] > SCALE//2
    term_lo, x = verify_prefix()
    assert term_lo > 404*SCALE
    envelope = build_envelope()
    worst = None
    for n in range(PREFIX, CUTOFF+1):
        if n == CUTOFF:
            assert x < n*log_interval(2*log_interval(n)[0], SCALE)[0]
        gain = envelope(x)
        margin = log_interval(2*log_interval(n)[0], SCALE)[0]-gain
        assert margin > 0, (n, margin)
        worst = min(worst, (margin, n)) if worst else (margin, n)
        x += gain
    verify_tail_constants()
    print(f"Verified exact prefix through a({PREFIX}) and envelope through n={CUTOFF}.")
    print(f"Smallest log margin {worst[0]}/{SCALE} at n={worst[1]}.")
    print("Verified numerical constants for Robin induction.")


if __name__ == "__main__":
    main()

"""Recover the complete discriminant of the (12,12) curve in one spin pencil."""
from importlib import import_module
from math import comb
import sympy as sp

h = import_module("check-flex-plane")
p = h.P
x = [123, 93, 85, 108, 38, 103, 124]
b0 = [65, 334, 24, 74, 297, 0, 217]
b1 = [147, 160, 197, 1, 0, 0, 169]
c0 = [252, 194, 116, 209, 204, 0, 36]
c1 = [8, 271, 292, 0, 1, 0, 102]
t = sp.Symbol("t")


def interp(vals):
    co = [0] * len(vals)
    falling = [1]
    fac = 1
    for j in range(len(vals)):
        factor = vals[0] * pow(fac, -1, p) % p
        for k, a in enumerate(falling):
            co[k] = (co[k] + a * factor) % p
        vals = [(b-a) % p for a, b in zip(vals, vals[1:])]
        falling = [((falling[k-1] if k else 0) -
                    j * (falling[k] if k < len(falling) else 0)) % p
                   for k in range(len(falling)+1)]
        fac = fac * (j+1) % p
    return co


def pol(co):
    return sp.Poly.from_list(co[::-1], t, modulus=p)


def roots_in_binary_cubic_fiber(b, c):
    def convolve(a, b):
        out = [0] * (len(a) + len(b) - 1)
        for i, m in enumerate(a):
            for j, n in enumerate(b):
                out[i+j] = (out[i+j] + m*n) % p
        return out
    moments = []
    for n in (1, 2, 3):
        moments.append([comb(3, n)*comb(n, j)*sum(
            a**(3-n)*u**(n-j)*v**j for a, u, v in zip(x,b,c)) % p
                        for j in range(n+1)])
    L, Q, R = moments
    A,B,C,D,E = [(u-4*v) % p for u, v in zip(convolve(Q,Q),convolve(L,R))]
    I = (12*A*E-3*B*D+C*C) % p
    J = (72*A*C*E+9*B*C*D-27*A*D*D-27*B*B*E-2*C**3) % p
    return (4*I**3-J*J) % p


def fiber(s):
    b = [(u+s*v) % p for u,v in zip(b0,b1)]
    c = [(u+s*v) % p for u,v in zip(c0,c1)]
    rows = list(zip(x,b,c))
    assert all(sum(row[j] for row in rows) % p == 0 for j in range(3))
    assert all(sum(row[j]*row[k] for row in rows) % p == 0
               for j in range(3) for k in range(3))
    vals = []
    for v in range(14):
        f = h.moment(rows,v,3)
        assert not f[-1]
        vals.append(h.resultant(f[:-1],h.moment(rows,v,4)))
    r = pol(interp(vals[:13]))
    assert int(r.eval(13)) % p == vals[13]
    # The homogeneous discriminant of a binary d-form remains valid
    # at a simple root at infinity, and vanishes if that root is multiple.
    if r.degree() == 12:
        disc = int(r.discriminant()) % p
    elif r.degree() == 11:
        disc = int(r.discriminant()) * int(r.LC())**2 % p
    else:
        disc = 0
    return disc, roots_in_binary_cubic_fiber(b,c)


def main():
    values = [fiber(s) for s in range(269)]
    disc = pol(interp([row[0] for row in values[:265]]))
    cubic = pol(interp([row[1] for row in values[:25]]))
    assert all(int(disc.eval(i)) % p == values[i][0] for i in range(265,269))
    assert all(int(cubic.eval(i)) % p == values[i][1] for i in range(25,269))
    sq = sorted((m,f.degree()) for f,m in disc.sqf_list()[1])
    print("binary degree, squarefree multiplicities/degrees",disc.degree(),sq)
    print("cubic discriminant degree, gcd with derivative, gcd with pencil",
          cubic.degree(),cubic.gcd(cubic.diff()).degree(),cubic.gcd(disc).degree())
    for f,m in disc.sqf_list()[1]:
        print("multiplicity",m,"common with cubic discriminant",f.gcd(cubic).degree())
    return disc,cubic


if __name__ == "__main__":
    main()

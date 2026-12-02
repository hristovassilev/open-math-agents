"""Exact certificates for SpinParity.md and SpinSignSingularity.md (Python 3 + SymPy)."""
from collections import deque
from itertools import product
from math import factorial, prod
import sympy as s


def orbit_forms(p):
    omega = pow(int(s.primitive_root(p)), (p - 1) // 7, p)
    even, odd = (0, 3, 5, 6), (1, 2, 4, 7)

    def cliff(x, source, target):
        f = [sum(x[k] * pow(omega, -k*j % 7, p) for k in range(7)) * pow(7, -1, p) % p
             for j in range(7)]
        mat = s.zeros(4)
        for col, mask in enumerate(source):
            for j in range(3):
                bit = 1 << j
                sign = (-1)**bin(mask & (bit - 1)).count('1')
                entry = 14*f[6-j] if mask & bit else f[1+j]
                mat[target.index(mask ^ bit), col] = sign * entry % p
        return mat

    vectors = [[int(k == i) - int(k == i+1) for k in range(7)] for i in range(6)]
    generators = []
    for v in vectors[1:]:
        mat = cliff(vectors[0], odd, even) * cliff(v, even, odd) * pow(2, -1, p)
        generators.append(tuple(tuple(int(a % p) for a in mat.col(i)) for i in range(4)))
    start = (2,3,5,9)
    forms, pending = {start}, deque([start])
    while pending:
        row = pending.popleft()
        for g in generators:
            v = tuple(sum(a*b for a,b in zip(row,col)) % p for col in g)
            v = min(v, tuple(-a % p for a in v))
            if v not in forms:
                forms.add(v)
                pending.append(v)
    assert len(forms) == 2520
    def paired_reflections(i, j):
        return cliff(vectors[i], odd, even) * cliff(vectors[j], even, odd)
    return forms, lambda x: cliff(x, even, odd), paired_reflections


def kernel(matrix, p):
    a = [[int(v) % p for v in matrix.row(i)] for i in range(4)]
    piv, r = [], 0
    for j in range(4):
        k = next((k for k in range(r,4) if a[k][j]), None)
        if k is None:
            continue
        a[r],a[k] = a[k],a[r]
        a[r] = [v * pow(a[r][j],-1,p) % p for v in a[r]]
        for k in range(4):
            if k != r:
                a[k] = [(v-a[k][j]*w) % p for v,w in zip(a[k],a[r])]
        r += 1
        piv.append(j)
    basis = []
    for j in range(4):
        if j not in piv:
            v = [int(i == j) for i in range(4)]
            for i,k in enumerate(piv):
                v[k] = -a[i][j] % p
            basis.append(v)
    return basis


def tangent_fiber():
    p = 127
    forms, cliff, _ = orbit_forms(p)
    x = [1,1,1,1,63,45,15]
    assert all(sum(y**i for y in x) % p == 0 for i in range(1,4))
    assert all((r**3+4*r**2+10*r+20) % p == 0 for r in x[4:])
    u, v = kernel(cliff(x), p)
    pairs = [(sum(a*b for a,b in zip(row,u)) % p, sum(a*b for a,b in zip(row,v)) % p)
             for row in forms]
    T = s.symbols('T')
    coeff = [int(s.binomial(8,j))*sum(a**(8-j)*b**j for a,b in pairs) % p for j in range(9)]
    f = s.Poly(sum(c*T**i for i,c in enumerate(coeff)), T, modulus=p)
    assert coeff == [4,36,8,80,18,120,14,32,88]
    assert f.discriminant() % p == 19
    print('Klein-four fixed fiber modulo 127:', coeff, '; discriminant 19')


def paired_fiber():
    p = 491
    forms, cliff, operator = orbit_forms(p)
    x = [-41,-41,192,192,94,94,1]
    assert all(sum(y**i for y in x) % p == 0 for i in range(1,4))
    assert all((16*r**3+8*r**2+6*r+5) % p == 0 for r in x[:6])
    u, v = kernel(cliff(x), p)
    V = s.Matrix([u,v]).T
    free = next((i,j) for j in range(4) for i in range(j) if V[[i,j],:].det() % p)
    base_inverse = V[list(free),:].inv_mod(p)
    pairs = [(sum(a*b for a,b in zip(row,u)) % p, sum(a*b for a,b in zip(row,v)) % p)
             for row in forms]
    T = s.symbols('T')
    cf = [int(s.binomial(8,j))*sum(a**(8-j)*b**j for a,b in pairs) % p for j in range(9)]
    f = s.Poly(sum(c*T**i for i,c in enumerate(cf)), T, modulus=p)
    assert cf == [359,186,482,60,321,372,111,203,463]
    assert f.discriminant() % p == 75
    print('Paired Klein-four fixed fiber modulo 491:', cf, '; discriminant 75')
    for i,j in ((0,2),(0,4),(2,4)):
        restricted = operator(i,j)*V
        m = (base_inverse * restricted[list(free),:]).applyfunc(lambda a: a % p)
        assert all(v % p == 0 for v in (V*m-restricted))
        h = s.Poly(m[1,0]+(m[1,1]-m[0,0])*T-m[0,1]*T**2,T,modulus=p)
        assert h.degree() == 2 and f.degree() == 8 and f.gcd(h).degree() == 0
        print('  involution fixed quadratic:', h.as_expr(), '; no shared zero')


def fourier_fiber():
    p = 337
    forms, _, _ = orbit_forms(p)
    monomials = {}
    for ex in product(range(9), repeat=4):
        if sum(ex) != 8:
            continue
        multinomial = factorial(8) // prod(factorial(i) for i in ex)
        c = multinomial*sum(prod(pow(a,i,p) for a,i in zip(row,ex)) for row in forms) % p
        if c:
            monomials[ex] = c
        if (3*ex[1] + 4*ex[2] + 5*ex[3]) % 7 != 3:
            assert c == 0
    for ex,c in monomials.items():
        r = sum(a*b for a,b in zip(ex,[1,6,3,0]))
        h = sum(a*b for a,b in zip(ex,[0,10,4,5]))
        assert r >= 6 and h >= 10
    A,B,C,D,J = [monomials[ex] for ex in
                  ((6,0,0,2),(3,0,1,4),(0,0,2,6),(0,1,0,7),(7,1,0,0))]
    assert (A,B,C,D,J) == (185,202,272,261,71)
    t,v = s.symbols('t v')
    g = A*t**6-B*t**3*(1+t)+C*(1+t)**2+D*(v+2*t)
    discr = s.Poly(s.discriminant(g,t), v, modulus=p)
    assert discr.degree() == 5 and discr.gcd(discr.diff()).degree() == 0
    print('Fourier discriminant, q=14, w=1 modulo 337:', discr.as_expr())


if __name__ == '__main__':
    tangent_fiber()
    paired_fiber()
    fourier_fiber()

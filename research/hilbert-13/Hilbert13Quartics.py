"""Exact certificates for quartic Tschirnhaus changes of X^7+aX^3+bX^2+cX+1.

Run with Python 3 and SymPy 1.14. No precomputed polynomials are used.
"""
from itertools import combinations_with_replacement
from collections import Counter
from math import factorial, prod
import sympy as sp

x, u, v, w, a, b, c = sp.symbols("x u v w a b c")
unknowns = (u, v, w)
parameters = (a, b, c)


def trace_equations():
    septic = sp.Poly(x**7 + a*x**3 + b*x**2 + c*x + 1, x)
    sums = [7]
    for k in range(1, 17):
        lower = sum(septic.nth(7-j)*sums[k-j] for j in range(1, min(k, 8)))
        sums.append(sp.expand(-lower - (k*septic.nth(7-k) if k <= 7 else 0)))
    basis = [sp.Poly(t, x) for t in (x, x**2, x**3, x**4 + 4*a/7)]
    coefficients = (u, v, w, 1)
    equations = []
    for k in (2, 3, 4):
        trace = 0
        for indices in combinations_with_replacement(range(4), k):
            multiplicity = factorial(k) // prod(factorial(n) for n in Counter(indices).values())
            monomial = prod(basis[i] for i in indices)
            value = sum(t*sums[d] for (d,), t in monomial.terms())
            trace += multiplicity*value*prod(coefficients[i] for i in indices)
        equations.append(sp.Poly(trace, *unknowns, *parameters).clear_denoms()[1].as_expr())
    return equations


def exact_eliminant(forms):
    linear = sp.Poly(forms[0], u)
    assert linear.degree() == 1
    numerator, denominator = -linear.nth(0), linear.nth(1)

    def clear_form(form):
        polynomial = sp.Poly(form, u)
        value = sum(t*numerator**k*denominator**(polynomial.degree()-k)
                    for (k,), t in polynomial.terms())
        return sp.Poly(value, v, w).primitive()[1].as_expr()

    raw = sp.Poly(sp.resultant(clear_form(forms[1]), clear_form(forms[2]), v), w)
    factors = raw.factor_list()[1]
    assert sorted((factor.degree(), exponent) for factor, exponent in factors) == [(1, 16), (24, 1)]
    return next(factor for factor, _ in factors if factor.degree() == 24)


def check_affine_chart(forms, prime):
    # The three leading forms are the traces for a change of degree at most three.
    top = []
    for k, f in zip((2, 3, 4), forms):
        poly = sp.Poly(f, *unknowns)
        top.append(sum(t*u**i*v**j*w**l for (i,j,l),t in poly.terms() if i+j+l == k))
    for point, remaining in [({w: 1}, (u, v)), ({w: 0, v: 1}, (u,))]:
        basis = sp.groebner([f.subs(point) for f in top], *remaining, modulus=prime)
        assert list(basis) == [1]
    assert any(int(f.subs({u: 1, v: 0, w: 0})) % prime for f in top)


def shape(forms, prime, rational_eliminant):
    polys = sp.groebner(forms, *unknowns, modulus=prime, order="grevlex").fglm(order="lex")
    assert len(polys) == 3
    assert (polys[0]-u).free_symbols <= {w} and (polys[1]-v).free_symbols <= {w}
    q = sp.Poly(polys[2], w, modulus=prime)
    assert q.degree() == 24 and q.gcd(q.diff()).degree() == 0
    assert rational_eliminant.set_modulus(prime).monic() == q
    return polys


def infinitesimal_check(equations, point, basis, prime):
    """Variation of w modulo infinitesimal projective transformations."""
    def poly(value):
        return sp.Poly(value, w, modulus=prime)
    U, V, W = poly(-basis[0].subs(u, 0)), poly(-basis[1].subs(v, 0)), poly(w)
    q = poly(basis[2])

    def evaluate(form):
        result = poly(0)
        for (i,j,k), t in sp.Poly(form.subs(point), *unknowns).terms():
            result += t*(U**i % q)*(V**j % q)*(W**k % q)
        return result % q

    def determinant(matrix):
        (i,j,k), (l,m,n), (o,p,r) = matrix
        return (i*(m*r-n*p) - j*(l*r-n*o) + k*(l*p-m*o)) % q

    jacobian = [[evaluate(f.diff(t)) for t in unknowns] for f in equations]
    inverse = determinant(jacobian).invert(q)
    derivatives = []
    for t in parameters:
        replaced = [row[:2] + [-evaluate(f.diff(t))] for row, f in zip(jacobian, equations)]
        derivatives.append(determinant(replaced)*inverse % q)
    matrix = sp.Matrix([[int(t.nth(i)) % prime for t in derivatives] for i in (3, 4, 5)])
    assert matrix.tolist() == [[13,18,36], [26,20,25], [13,21,6]]
    assert matrix.det() % prime == 36
    print("Tangent minor modulo 47:", matrix.tolist(), "determinant", matrix.det() % prime)

    # If a rational map R of degree d descends all the values, differentiation
    # gives P(w) + Q(w) D(w) = 0 with deg P <= 2d and deg Q <= 2d-2.
    d = 3
    columns = [W**j % q for j in range(2*d+1)]
    columns += [W**j * slope % q for slope in derivatives for j in range(2*d-1)]
    mat = sp.Matrix([[int(col.nth(j)) % prime for col in columns] for j in range(24)])
    from sympy.polys.matrices import DomainMatrix
    rank = DomainMatrix.from_Matrix(mat).convert_to(sp.GF(prime)).rank()
    assert rank == len(columns) == 22
    print("Cubic rational-map test, column rank modulo 47:", rank)


def main():
    equations = trace_equations()
    for values, residue in [((1,2,3), 1), ((1,2,4), 7)]:
        point = dict(zip(parameters, values))
        forms = [f.subs(point) for f in equations]
        q = exact_eliminant(forms)
        # The primitive eliminant may have either sign, which does not affect its discriminant.
        assert int(q.discriminant()) % 11 == residue
        print("Rational fiber", values, "degree", q.degree(), "discriminant mod 11", residue)
        check_affine_chart(forms, 47)
        basis = shape(forms, 47, q)
        if values == (1,2,3):
            for p, expected in [(47, [24]), (31, [1,23]), (97, [1,2,21])]:
                factors = q.set_modulus(p).factor_list()[1]
                assert all(e == 1 for _, e in factors) and sum(f.degree() for f, _ in factors) == 24
                assert sorted(f.degree() for f,_ in factors) == expected
                print("Factor degrees modulo", p, expected)
            infinitesimal_check(equations, point, basis, 47)


if __name__ == "__main__":
    main()

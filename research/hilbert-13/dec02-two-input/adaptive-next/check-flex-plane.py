"""Frobenius certificate for the simultaneous cubic and quartic on isotropic planes."""
from math import comb, factorial
from random import Random
import warnings
import sympy as sp
from sympy.utilities.exceptions import SymPyDeprecationWarning

warnings.filterwarnings("ignore", category=SymPyDeprecationWarning)
P = 337
ZETA = next(z for z in range(2, P) if pow(z, 7, P) == 1)
z = sp.Symbol("z")


def plane(params):
    a, b, c = params
    skew = [[0, a, b], [-a, 0, c], [-b, -c, 0]]
    return [[(pow(ZETA, i * (j + 1), P) +
              sum(skew[k][j] * pow(ZETA, -i * (k + 1), P)
                  for k in range(3))) % P for j in range(3)]
            for i in range(7)]


def moment(rows, v, degree):
    return [sum(comb(degree, k) * pow(a, k, P) *
                pow((b * v + c) % P, degree - k, P) for a, b, c in rows) % P
            for k in range(degree + 1)]


def determinant(matrix):
    ans = 1
    for i in range(len(matrix)):
        j = next((j for j in range(i, len(matrix)) if matrix[j][i] % P), None)
        if j is None:
            return 0
        if j != i:
            ans = -ans
            matrix[j], matrix[i] = matrix[i], matrix[j]
        pivot = matrix[i][i] % P
        ans = ans * pivot % P
        for j in range(i + 1, len(matrix)):
            fac = matrix[j][i] * pow(pivot, -1, P) % P
            matrix[j] = [(x - fac * y) % P for x, y in zip(matrix[j], matrix[i])]
    return ans % P


def resultant(f, g):
    n, m = len(f) - 1, len(g) - 1
    mat = [[0] * j + f[::-1] + [0] * (m - j - 1) for j in range(m)]
    mat += [[0] * j + g[::-1] + [0] * (n - j - 1) for j in range(n)]
    return determinant(mat)


def interpolate(values):
    out = sp.Poly(0, z, modulus=P)
    falling = sp.Poly(1, z, modulus=P)
    for i in range(len(values)):
        out += (values[0] * pow(factorial(i), -1, P) % P) * falling
        values = [(b - a) % P for a, b in zip(values, values[1:])]
        falling *= sp.Poly(z - i, z, modulus=P)
    return out


def section(params):
    rows = plane(params)
    assert all(sum(row[j] for row in rows) % P == 0 for j in range(3))
    assert all(sum(row[j] * row[k] for row in rows) % P == 0
               for j in range(3) for k in range(3))
    if not all(moment(rows, 0, n)[-1] for n in (3, 4)):
        return None
    values = [resultant(moment(rows, v, 3), moment(rows, v, 4))
              for v in range(15)]
    R = interpolate(values[:13])
    assert all(int(R.eval(i)) % P == values[i] for i in (13, 14))
    if R.degree() != 12 or R.gcd(R.diff()).degree() != 0:
        return None
    return R


def types(R):
    return tuple(sorted(f.degree() for f, exponent in R.factor_list()[1]))


def scan():
    rng = Random(720091)
    found = set()
    for _ in range(200):
        params = tuple(rng.randrange(P) for _ in range(3))
        R = section(params)
        if R is None:
            continue
        cycle = types(R)
        marks = set()
        if cycle == (12,):
            marks.add("12-cycle")
        if cycle == (1, 11):
            marks.add("11-cycle")
        if cycle.count(2) == 1 and all(d % 2 for d in cycle if d != 2):
            marks.add("transposition power")
        if marks - found:
            print(params, cycle, sorted(marks))
            found.update(marks)
        if len(found) == 3:
            return
    raise AssertionError(found)


if __name__ == "__main__":
    print("prime, seventh root", P, ZETA)
    scan()

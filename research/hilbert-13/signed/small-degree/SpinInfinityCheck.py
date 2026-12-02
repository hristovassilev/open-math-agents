"""Order-four infinity certificate; requires SpinParityCheck.py and SymPy."""
import sympy as s
from SpinParityCheck import kernel, orbit_forms

p = 337
forms, cliff, paired_reflections = orbit_forms(p)
x = [1,-1,1,-1,141,-141,0]
assert 141**2 % p == -2 % p
assert all(sum(z**k for z in x) % p == 0 for k in (1,2,3))
assert sum(z**4 for z in x) % p == 12
u,v = kernel(cliff(x),p)
V = s.Matrix([u,v]).T
pairs = [(sum(a*b for a,b in zip(row,u)) % p, sum(a*b for a,b in zip(row,v)) % p)
         for row in forms]
T = s.symbols('T')
cf = [int(s.binomial(8,j))*sum(a**(8-j)*b**j for a,b in pairs) % p for j in range(9)]
f = s.Poly(sum(c*T**i for i,c in enumerate(cf)),T,modulus=p)
assert cf == [92,318,36,167,60,124,83,209,138]
assert f.discriminant() % p == 180
A = paired_reflections(0,1)*paired_reflections(2,4)
M = (A*V)[[2,3],:].applyfunc(lambda z:z%p)
assert all(z % p == 0 for z in A*V-V*M)
M2 = (M**2).applyfunc(lambda z:z%p)
assert M2 == s.Matrix([[312,175],[20,25]])
print('Infinity coefficient list:',cf,'; discriminant 180')
print('Order-four matrix:',M.tolist(),'; square:', M2.tolist())

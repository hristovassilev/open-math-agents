# The 72 bisecants have independent quadratic endpoint choices

2 December 2026. For the intrinsic bisecants of the fourth-trace surface through the generic prepared septic point, the geometric Galois group on the 144 endpoints is the full wreath product of 72 copies of C₂ with S₇₂. In particular, after adjoining the fields of all 72 lines, the 72 endpoint discriminants are independent in the group of square classes.

**Computation.** The companion note proves that the directions have geometric monodromy S₇₂. On each direction the two endpoints are the roots of A u²+B u+C. At a good rational ordered input over the field of 337 elements, factor the residual degree-72 direction polynomial in t. For an irreducible degree-m factor, work in its residue field. Taking the gcd in v of the two remainder forms recovers the unique direction coordinate, or detects the point at infinity. The pair swaps after m Frobenius iterations exactly when the norm of B²−4AC to the prime field is a nonsquare. The verifier computes this norm as a univariate resultant. Every direction and both endpoints are separable at these samples.

In the following table a minus sign records a swap after traversing the indicated cycle once. The two bits in the last column are respectively the sign of the permutation of the lines and the parity of the total number of negative cycles.

| First coordinate of the fully recorded ordered input | Signed cycle lengths | Bits |
|---|---|---|
| 68 | 1+, 1−, 70− | 1,0 |
| 302 | 2+, 33−, 37− | 1,0 |
| 195 | 1+, 1−, 3+, 16+, 20+, 31+ | 0,1 |
| 120 | 4−, 5−, 18−, 45− | 0,0 |

**Arithmetic group.** The group lies in W=(C₂)⁷² ⋊ S₇₂ and surjects onto S₇₂ on the blocks. Raising the first permutation to its seventieth power fixes the two singleton blocks pointwise and flips all 70 other pairs. Thus the kernel contains a vector of weight 70. Its S₇₂ orbit generates the even-weight subspace: compare two 70-subsets differing in one letter to obtain every weight-two vector. If the kernel were only this even-weight subspace, the parity of the swaps would factor through S₇₂, hence would be either trivial or its sign. The observed sign pairs preclude both possibilities. Therefore the arithmetic group is W.

**Geometric group.** The geometric subgroup is normal in W and surjects onto S₇₂ by the bisecant computation. Conjugating a lift of any block transposition by a single flip and taking the commutator supplies the flip of both transposed blocks in the geometric subgroup. This gives the even-weight kernel geometrically. All listed Frobenius samples have the same degree over the same prime field. Their ratios therefore have geometric image, and the displayed independent differences of sign pairs show that the two sign characters are independent on the geometric group. The argument above for the odd kernel vector then gives the whole W. Good-reduction specialization gives the same group over the complex ordered root field as in the bisecant note. Passing to the product-normalizing cyclic extension of degree dividing seven preserves it because W has no nontrivial cyclic quotient of order dividing seven. The unsigned field acts through the same ambient wreath product, so has the same group.

**Reproduction.** Run “python3 check-bisecants.py” and “python3 endpoint-group.py” with SymPy. All tables and frames needed for those runs are included. The conclusion concerns the quadratic last step of this bisecant construction. It leaves open how to obtain a first bisecant with two-input operations.

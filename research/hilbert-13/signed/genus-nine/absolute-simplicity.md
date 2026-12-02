# The genus-nine auxiliary Jacobian is geometrically simple

The generic genus-nine curve (B) in the spin-elliptic construction has absolutely simple Jacobian. In particular (B) admits **no nonconstant map of any degree to a curve of genus one through eight**, even after algebraic extension. More generally its Jacobian has no nonzero map to an abelian variety of dimension at most eight. This rules out reversing the tetragonal correspondence by first passing to any lower-positive-genus quotient of this curve. It does not settle the original two-input conjecture.

## A good reduction

Take \(p=71\), and let the ordered septuple be ((32,13,21,59,10,34,44)). Its first three power sums vanish. In affine coordinates ((t,v)) on the parameter quadric, the coefficients (f_{ij}) of (t^i v^j), displayed by increasing (i) with (j) increasing across the rows, are

```
56 31 10 23 70
17 19 20 32 10
24 62 33 59 34
16  2 22 56 12
29 21 59 41  3
```

These were derived from (Q^2-4LR) by the modular spin-plane construction. The degree-24 discriminant is squarefree. Thus this is a smooth ((4,4)) curve, exactly as in the generic construction. Direct enumeration of all points of the two projective lines gives 79 points over \(\mathbf F_{71}\) and 5,147 over \(\mathbf F_{71^2}\). Both counts verify the corresponding Frobenius trace congruences independently.

For the nine pairs (1\le i,j\le3), the Hasse–Witt matrix, up to transpose, has entries given by the coefficient of (t^{71i-k}v^{71j-l}) in (f^{70}), indexed against (1\le k,l\le3). One can see this directly using (H^1(\mathcal O_B)\simeq H^2(\mathcal O_{\mathbf P^1\times\mathbf P^1}(-4,-4))) and its Čech basis (t^{-i}v^{-j}). The characteristic-(p) operation on these representatives raises them to the (p)-th power and multiplies by (f^{p-1}). Terms outside the basis range vanish in the Čech quotient. The prime base field eliminates distinctions between arithmetic twists of matrix entries. Its characteristic polynomial modulo 71 is

\[
h(z)=z^9+7z^8+6z^7+17z^6+10z^5+3z^4-33z^3-33z^2+z+20.
\]

It is irreducible. For the residue class of (z) in \(\mathbf F_{71}[z]/h\), its multiplicative order is 9,169,700,143,689,806. For any two distinct roots of (h), the order of their quotient is either 128,100,641,833 or 654,978,581,692,129. These are computed by elementary finite-field powering: if a root has order (m), the possible orders are (m/\gcd(m,71^k-1)) for (1\le k<9). The independently counted Frobenius traces are (-7\) over the prime field and \(-105\) over its square, giving (-7\equiv-7\) and (-105\equiv7^2-2\cdot 6\pmod {71}\).

## Consequences for geometric decomposition

The characteristic polynomial of Frobenius on the Jacobian has degree 18 and is congruent to (z^9 h(z)) modulo 71, by the Hasse–Witt congruence. There are nine unit roots; their reductions are the distinct roots of (h), so the Jacobian is ordinary. The other nine roots have valuation one and are paired with the units by \(\alpha\leftrightarrow71/\alpha\). Each rational irreducible factor of the Weil polynomial is itself closed under this pairing, since it is complex conjugation on Weil numbers. Therefore every such factor includes a unit root, and its reduction must be divisible by (h). As (h) appears exactly once, the Weil polynomial is irreducible over \(\mathbf Q\).

Two distinct unit roots cannot have ratio a root of unity. Such a root of unity would have degree at most (18^2=324), so its order (n) would satisfy (n\le2\varphi(n)^2\le209{,}952). The elementary inequality follows from the prime factorization formula for (\varphi): each odd prime-power contributes at least one to (\varphi(n)^2/n), and the 2-part contributes at least (1/2). But reduction of the ratio has order at least 128,100,641,833, hence its characteristic-zero order is at least that large. Two nonunits cannot have root-of-unity ratio either, by reciprocation. A unit and a nonunit have distinct valuations.

Every positive power of Frobenius therefore still has 18 distinct eigenvalues. Since the original 18 are conjugate over \(\mathbf Q\), so are their powers; the characteristic polynomial stays irreducible over every finite extension of constants. The Jacobian is thus simple over every finite extension of its residue field, hence absolutely simple.

The ordered-site parameter variety is smooth at this characteristic-71 point (the Jacobian of the first three power sums has rank three since there are seven distinct entries). The good-reduction curve and its Jacobian extend as a smooth proper family over an open neighborhood. A geometric idempotent of the generic Jacobian's rational endomorphism algebra would specialize injectively to the special-fiber algebra. Concretely one can use a valuation with center the displayed point, extend it to the finite field of definition of a multiple of the idempotent, and spread the homomorphism by good reduction; prime-to-71 torsion gives injectivity. A generic proper abelian subvariety would give a nontrivial idempotent by Poincaré reducibility. The absolutely simple special fiber therefore forces absolute simplicity for the geometric generic Jacobian as well. Any nonconstant map to a lower-positive-genus curve would give a nonzero homomorphism of Jacobians, which has now been excluded.

## Reproduction

Run `python3 jacobian.py` with NumPy and SymPy to derive the biform, test smoothness, power its polynomial using exact bounded integer convolution, factor the finite-field characteristic polynomial, check the stated orders, and count the 79 prime-field points. For an independent count over the quadratic field, run `c++ -O2 -std=c++17 count-square.cpp -o /tmp/genus9-square && /tmp/genus9-square`. This second program uses only the displayed coefficient table. The Hasse–Witt congruence and indexing conventions are discussed by [Achter and Howe](https://www.math.colostate.edu/~achter/math/hwcm0618.pdf) and [Beukers and Vlasenko](https://academic.oup.com/imrn/article/2021/12/8807/5843658).

The Jacobian's moduli give a second restriction on a theta-function route. The intrinsic genus-nine curve family has dimension three in moduli by uniqueness of its two tetragonal pencils and the branch-position rank test in the companion `README.md`. By Torelli the principally polarized Jacobian has the same moduli dimension. Nor can this generic Jacobian be isogenous, after an algebraic extension, to an abelian variety defined over a subfield of transcendence degree at most two over \(\mathbf C\). Indeed the kernel of an isogeny from such a variety is a subgroup of its finite torsion and is defined over the algebraic closure of that subfield. The quotient then descends there. Its principal polarization also descends over the algebraic closure, by invariance of homomorphisms of abelian varieties under algebraically closed ground-field extension (a polarization is a homomorphism to the dual). Torelli would give an abstract curve with moduli in at most two parameters, contrary to the rank test. Thus neither lower-dimensional factors nor an isogenous two-parameter presentation of the entire Jacobian supplies this construction.

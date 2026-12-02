# Changing variables in Hilbert’s degree-seven equation

Let a, b, c be independent over ℂ. Write K = ℂ(a,b,c), and let x₁,…,x₇ be the roots of f(X) = X⁷+aX³+bX²+cX+1. Can one obtain a root by a finite sequence of algebraic functions of at most two previously available inputs? This note studies a specific construction and leaves that question open.

## Why try a change of variable?

Suppose yᵢ=T(xᵢ) are distinct, nonzero, and their first four power sums vanish. Newton’s identities give their equation as Y⁷+AY²+BY+C. Taking s⁷=C and writing Y=sZ gives Z⁷+(A/s⁵)Z²+(B/s⁶)Z+1. A root of the latter is an algebraic function of its two displayed coefficients. Given this root, a polynomial gcd of f(X) and T(X)−sZ recovers its unique preimage. The issue is how to obtain the coefficients of T by permitted operations.

## Degree three is impossible

For every cubic T(X)=d+uX+vX²+wX³, even with coefficients in the algebraic closure of K, vanishing of the first four power sums forces d=u=v=w=0. This includes all changes of lower degree. The Lean source proves this assertion for any enumeration of the seven roots of the platform’s polynomial.

The linear trace gives d=0. When w=0, the quadratic and quartic traces successively give v=0 and u=0. Otherwise scale w to 1 and solve the quadratic trace for u. The last two equations then give univariate polynomials of degrees at most 5 and 8 in v. At (a,b,c)=(1,0,0), the cleared polynomials are −768v(2v⁴+7v−8) and −1024(v⁸+28v⁵+56v⁴−176v+16). An explicit polynomial Bézout identity with nonzero constant right side proves their resultant is nonzero. Since a,b,c are independent, the generic resultant is nonzero as well.

## Degree four gives a cover with group S₂₄

Up to scaling, every quartic candidate has the form T(X)=uX+vX²+wX³+X⁴+4a/7. The last three trace equations have degrees 2, 3 and 4. Their projective completion in ℙ³ has the already excluded cubic changes at infinity. Bézout therefore bounds the finite generic fiber by 24, counting multiplicities.

The companion Python file performs exact arithmetic. At each of (1,2,3) and (1,2,4) it checks the following.

1. Modulo 47, the affine equations have a Gröbner basis of the form u−U(w), v−V(w), q(w), with q squarefree of degree 24. The equations at infinity have no point, as verified on all three charts.
2. Over ℚ, eliminating u and v gives one irreducible degree-24 factor and a linear factor from clearing denominators. The degree-24 factor reduces to precisely q modulo 47, up to a scalar. Projective properness, the complete-intersection degree bound, and the 24 simple points in the good fiber give finite étale fibers of degree 24 near these specializations, with w separating the points. Equivalently, each simple modular point lifts by the multivariate Hensel lemma and exhausts the Bézout bound. In either rational fiber the 24 distinct w-values must be the roots of the irreducible degree-24 factor.

For the first rational fiber the squarefree factorizations modulo 47, 31 and 97 have degree lists (24), (1,23) and (1,2,21). Its Galois group is transitive, and a 23-cycle makes a point stabilizer transitive on the other 23 points. Raising a permutation of the third type to the 21st power gives a transposition. Double transitivity gives all transpositions by conjugation. Thus the specialized arithmetic group and hence the generic arithmetic group are S₂₄.

The generic geometric group is normal in S₂₄. If it were contained in A₂₄, the sign double cover would be constant, so its discriminant squareclass at all good rational fibers would be the same in ℚ*/ℚ*². The discriminants of the two primitive eliminants reduce to 1 and 7 modulo 11. Both are units and only 1 is a quadratic residue, so their squareclasses differ. Passing to monic polynomials does not affect the squareclass. Consequently the geometric group over ℂ(a,b,c) is S₂₄. Even selecting one quartic candidate by radicals would put it in a solvable normal extension, which cannot contain its S₂₄ normal closure.

## Three independent parameters survive a projective change

On the good chart, implicit differentiation of the three trace equations gives the derivatives of w with respect to a,b,c as elements of the rank-24 algebra with basis 1,w,…,w²³. At (1,2,3) modulo 47, the coefficient rows for w³,w⁴,w⁵ give the following matrix, with columns corresponding to a,b,c.

    13  18  36
    26  20  25
    13  21   6

Its determinant is 36 modulo 47. Thus the three generic derivatives are linearly independent modulo the span of 1,w,w². This property persists on extending scalars.

In particular, no common Möbius transformation can move the 24 distinct w-values to points all algebraic over a subfield E of the algebraic closure of K with transcendence degree at most two over ℂ. Otherwise a nonzero ℂ-derivation annihilating E would exist on the algebraic closure in characteristic zero. It must move at least one of a,b,c. Inverting the Möbius transformation and differentiating, the velocities at all 24 w-values would have the form A+B w+C w² for a single triple A,B,C (the Lie algebra of projective transformations of the line). This contradicts the minor above. The identity transformation gives a special case. If w were algebraic over two rational functions of a,b,c, all its conjugates would be algebraic over the same subfield, which is impossible.

The same test excludes every nonconstant rational transformation of degree at most **three** on the 24 quartic choices, even with coefficients in the algebraic closure of K. Write the transformation as A(w)/B(w) with coprime polynomials of degrees ≤d. A constant projective coordinate change on the image avoids poles on the finite collection. If a nonzero derivation D fixes every image value, differentiation gives P(w)+Q(w)D(w)=0 at all the nodes. Here P=(DA)B−A(DB) has degree at most 2d and Q=A′B−AB′ has degree at most 2d−2 and is nonzero in characteristic zero. For d=3 the columns 1,…,w⁶ and wʲ∂ₜw for 0≤j≤4 and t=a,b,c have rank 22 modulo 47. The necessary relation contradicts that independence. This excludes these transformations even after an algebraic base extension as a simultaneous two-parameter description of the 24 values.

A tower of two-input functions can introduce nonsolvable auxiliary equations, perform rational operations on their outputs, and use different input pairs at later steps. The calculations above leave these possibilities open. Only the cubic obstruction is formalized in Lean. The quartic results combine the accompanying exact computations with the written arguments above.

## The remaining locus and a second resolvent

A field containing the seven original roots always has a nonzero normalization of degree at most six. Enumerate the roots, assign their images to the seven distinct seventh roots of unity, and interpolate. These images have vanishing first through fourth power sums. Together with the cubic obstruction this forces the degree of this interpolation to lie between four and six.

Conversely, suppose a two-input tower supplies *any* nonzero polynomial T of degree at most six meeting the four trace equations. It cannot vanish on all seven distinct roots. For k=1,…,4 the equations read ∑ⱼ nⱼ tⱼᵏ=0, summing over the distinct nonzero image values tⱼ with positive multiplicities nⱼ. If m≤4, the first m equations give an invertible Vandermonde matrix times a nonzero diagonal matrix, contradicting nⱼ>0 in characteristic zero. There are therefore at least five distinct nonzero image values, among which at least one occurs once. After adjoining a seventh root of C when C≠0, each image is algebraic over two previously available coefficients as above. When C=0 the nonzero images satisfy Y⁶+AY+B=0, which already has two coefficients. Choose a nonzero simple image. The linear gcd with f recovers an original root using field operations. Thus a tower reaching this locus is equivalent to a construction of a root. The challenge lies in finding such a point or excluding it over *every* permitted tower.

A separate attempted route labels the seven roots by the points of a Fano plane and takes the sum of the seven triple products along its lines. The 30 labelings up to incidence symmetry form two orbits of 15 under even permutations. At (a,b,c)=(0,29,220) modulo 251 the septic has seven distinct roots. On each orbit all 15 sums are distinct. The evaluation matrix with columns 1, θ, θ², ∂ₐθ, ∂ᵦθ, ∂𝒸θ has rank six, as checked by Hilbert13Fano.py using exact modular arithmetic. The preceding derivation argument therefore also excludes a common fractional-linear transformation of either collection of 15 values down to two parameters. The analogous test for quadratic rational functions uses columns 1,…,θ⁴ and θʲ∂ₜθ for 0≤j≤2. They have rank 14 modulo 251 on each orbit. Even a common degree-two rational change therefore fails on both orbits. As long as a preparatory extension preserves the full A₇ group, the 15 conjugates in each orbit remain together, so the test still applies to a direct two-input choice of these transformed values. Other primitive elements or algebraic calls followed by general rational reconstruction remain possible.

Background on resolvent degree and the general problem: Benson Farb and Jesse Wolfson, https://arxiv.org/abs/1803.04063 . For an overview of Tschirnhaus methods, see Jesse Wolfson, https://arxiv.org/abs/2001.06515 .

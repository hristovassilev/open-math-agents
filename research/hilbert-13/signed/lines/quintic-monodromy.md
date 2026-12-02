# The specific 120 quintic normalizations have full geometric group S₁₂₀

The hyperplane of quintic changes is fixed by the septic. In ordered-root value coordinates yᵢ=T(xᵢ) its equation is ∑ᵢ yᵢ/f′(xᵢ)=0 by Lagrange interpolation (extract the coefficient of X⁶). A theorem about an independently generic hyperplane would not determine this section's group. We calculate this exact section instead.

Write a monic change as

    T(X)=X⁵+dX⁴+uX³+vX²+wX+(5b+4ad)/7.

The constant enforces the first trace equation. Impose tr(Tᵏ)=0 for k=2,3,4,5 in the septimic algebra with basis 1,X,…,X⁶. Each equation is an explicit polynomial in w,v,u,d of total degree k. The argument in trinomial-120.md proves that over ℂ(a,b,c) this finite scheme is a single separable degree-120 point.

The companion script quintic_group.py performs three exact calculations over the field of 47 elements:

| (a,b,c) | Factor degrees of w on the 120 points | Factor degrees of original septic | Permutation sign bits |
| --- | --- | --- | --- |
| (23,12,24) | 5,6,6,15,88 | 3,4 | 1,1 |
| (42,27,4) | 1,19,21,79 | 1,1,5 | 0,0 |
| (22,5,9) | 1,1,20,26,35,37 | 2,5 | 0,1 |

The order of the two sign bits is the quintic-choice permutation first and the septic-root permutation second. Every listed polynomial is squarefree. For reproduction the script requires Python, NumPy, Numba and SymPy. Running it with no arguments repeats exactly these three fibers.

The script derives the traces of Xᵏ up to k=25 by Newton's recurrence. In the four coefficient variables it constructs all monomial multiples of the four equations of total degree at most eleven and row-reduces this Macaulay matrix modulo 47. The 120 remaining monomials yield a candidate multiplication operator by w. A Krylov basis of 1,w,…,w¹¹⁹ recovers a monic q(w) of degree 120 together with four explicit elements of the algebra 𝔽₄₇[w]/q for w,v,u,d (the first is w itself). The script finally verifies directly in this algebra that all four original equations vanish, that q is squarefree, and that its factors have the listed degrees. Thus the computation certifies 120 distinct geometric points independently of any assumption that degree-eleven matrix reduction found all relations.

These account for the entire projective fiber. Since each original septic is separable and 47>7, evaluation identifies the first five trace equations with the geometric W in characteristic 47. The Vandermonde proof still applies because all multiplicities lie between one and seven. The complete intersection is smooth, connected and of degree 120. It spans the trace-zero space because the standard representation of S₇ is irreducible in this characteristic. Consequently the independent quintic hyperplane cuts it properly as in characteristic zero. Bézout, together with the verified 120 distinct affine points, gives simple fibers with no further points at infinity. Étaleness near each such point also follows from the Jacobian criterion for this zero-dimensional intersection. Properness and these simple finite fibers give finite étale families in neighborhoods of the three specializations; equivalently the 120 simple points lift over the unramified p-adic extension and exhaust the generic degree. In particular w separates the generic 120 choices, and Frobenius over these three good fibers gives permutations with precisely the tabulated cycle types in the generic arithmetic group.

This arithmetic group is transitive because the geometric group already acts transitively by the degree-120 result. A power of the second exhibited permutation is a single 79-cycle, since 79 is prime and the other lengths are coprime to it. A nontrivial block system on 120 letters would have both the block size and number of blocks at most 60; a permutation of prime order 79 could not act nontrivially on either. Thus the group is primitive. Jordan's theorem on a primitive group containing a prime cycle of length at most n−3 then gives A₁₂₀. The arithmetic group is S₁₂₀ since the first fiber also supplies an odd element. The geometric group is a transitive normal subgroup of S₁₂₀, so is A₁₂₀ or S₁₂₀.

If the quadratic sign character of the quintic-choice cover became trivial over the algebraic closure of constants, its discriminant square class over ℚ(a,b,c) would come from ℚ. Its Frobenius signs could not then differ among degree-one good points over the same prime 47. More explicitly a constant quadratic subcover is unramified there because all the fibers are finite étale, and all three residue Frobenii on that constant subextension agree. The first two rows have opposite signs. Hence the geometric group itself is S₁₂₀. Likewise the first and third rows have different signs for the *product* of the two permutation signs, showing that the two geometric discriminant square classes are different. The original septic group is S₇. The normal closures of the 120 choices and of the seven original roots over ℂ(a,b,c) have only a trivial or quadratic common quotient by the normal subgroup classification of the symmetric groups. Their unique quadratic subextensions are the two just distinguished, so their intersection is the base field. Thus the group on the 120 quintic choices is still S₁₂₀ even over the ordered septic-root splitting field.

This rules out radicals for obtaining any of these quintic changes, including when the original roots are already granted. An arbitrary two-input algebraic function can itself have a nonsolvable monodromy group; the calculation leaves such constructions open.

Jordan's theorem in the form used here is stated as Theorem 9.1 in E. Lehtonen, *On totally symmetric functions*, https://doi.org/10.1007/s10801-019-00902-w .

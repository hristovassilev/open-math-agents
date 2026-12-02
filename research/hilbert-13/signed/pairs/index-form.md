# A single equation for loss of irreducibility

Set f=X⁷+aX³+bX²+cX+1 and let x₁,…,x₇ be its seven distinct roots. For a transform T(X)=d₁X+⋯+d₆X⁶ define the homogeneous index form

    I(d₁,…,d₆) = ∏_{i<j} (T(xᵢ)−T(xⱼ))/(xᵢ−xⱼ).

Each factor is linear and its coefficients are polynomials in xᵢ,xⱼ. The product is symmetric under all permutations, hence it has coefficients in ℂ[a,b,c]. It is homogeneous of degree 21, and at T=X it equals one. A constant term in T cancels out. For any intermediate field E containing a,b,c, the following are equivalent.

1. The hypersurface I=0 in projective five-space has an E-rational point.
2. The septic f is reducible over E.

For the forward direction, suppose f stays irreducible. For any nonconstant T∈E[X] of degree at most six, z=T(x₁) cannot lie in E, since otherwise x₁ would satisfy T(X)−z of degree less than seven. From [E(x₁):E]=7 it follows that E(z)=E(x₁). Distinct E-embeddings of E(x₁) therefore have distinct values at z. Thus all seven T(xᵢ) are distinct and I≠0. This argument works for any separable irreducible polynomial of prime degree.

For the reverse direction, choose a proper factor T of f with degree at least two. There is one of degree at most six since f has degree seven. Two distinct roots of T are roots of f and both map to zero. Subtract the constant coefficient of T if necessary, which preserves this collision and yields the required nonzero projective point.

Over the splitting field this hypersurface is a union of 21 hyperplanes, one for each pair of roots. The pencil T=X²−sX restricts I to the product ∏_{i<j}(xᵢ+xⱼ−s), the bivariate-coefficient problem's pair-sum resolvent. With the conventions of pair_resolvent.py this is exactly R(s) since both polynomials have leading coefficient −1. Hence a point on this entire projective hypersurface obtained by a permitted tower would already suffice for a septic root in one further allowed call.

This formulation trades four trace conditions for one equation of higher degree. Obtaining any point over a permitted tower is unresolved.

## All rational lines give the same field extension

Suppose the splitting field M of the septic over E still has Galois group A₇ or S₇. Let Λ be any line defined over E in the projective space of transforms modulo constants, parametrized by two E-linearly independent coefficient vectors. For each unordered pair of roots, the corresponding hyperplane meets Λ in one M-point. Indeed if Λ were contained in that hyperplane, its E-rational points would give collisions, contradicting irreducibility.

These 21 intersection points are all distinct. Equality of two parameters would induce an invariant equivalence relation on unordered pairs. The stabilizer of a given pair has three orbits, consisting of that pair, the ten pairs sharing one vertex, and the ten disjoint pairs. This holds for A₇ as well as S₇, since a transposition of unused vertices can correct parity when mapping two pairs. The equivalence class containing a fixed pair must consequently have size 1, 11 or 21. Transitivity makes its size divide 21, excluding 11. If all 21 parameters coincide, the common parameter is fixed and gives an E-rational collision, also impossible.

Therefore the intersection parameter for each pair has exactly the same stabilizer as that pair. The pair sum xᵢ+xⱼ is one such parameter, from the pencil X²−sX. By the Galois correspondence, every other rational pencil gives exactly the same subfield E(xᵢ+xⱼ) of M for the same pair. In particular all such line sections are finite étale degree-21 schemes isomorphic over E, including after base changes that preserve A₇. Changing the pencil cannot yield a smaller auxiliary extension. Nonlinear parameter spaces and preparations which reduce the Galois group remain outside this argument.

# The common-bivector curves on the two alternating EPW sextics

Written research checkpoint, 2 December 2026. Everything below concerns each of the two complex Lagrangians constructed by Simone Billi and Tomasz Wawak. The arithmetic application uses the signed septic twist. The proof combines characteristic-zero geometry with rank certificates over the residue field of order 1009. The original conjecture and admissible selection of a point remain open.

## Result

Write G = Gr(2,V) with dim V = 6 and tautological bundle U. For either Billi–Wawak Lagrangian A, let D be the maximal-minor scheme of the map

    Λ²V / Λ²U  →  U* ⊗ (Λ³V / A),    θ ↦ (u ↦ u ∧ θ).

Over C, D is a reduced curve with one A₇-invariant irreducible component C of Plücker degree 1560 and one orbit of 210 smooth conics. The 360 Sylow-triangle edges are smooth points on C. Its normalization has rational A₇ quotient. A ratio of invariant Plücker sextics gives the quotient map, whose fibre over zero is exactly seven times the orbit of edges. The normalization has genus at least 136.

## The tangent and degree at an edge

Use the six-dimensional matrices in Billi–Wawak, conjugated to an eigenbasis of the product of their two generators. Over a local cyclotomic ring at 1009 the six eigenvalues are distinct. The order-seven class sum on Λ³V separates the two rank-ten summands even after reduction. Labels 485 and 488 below refer to its eigenvalues in that residue field. The triangle checkpoint gives one orbit of 360 edges on each sextic with stabilizer of order seven. The current calculation independently tests every coordinate two-plane for one Sylow subgroup. The three edges found in each case are permuted by its normalizer. Equivalently the normalizing C₃ permutes the three vertex characters, and a stabilizer containing this C₇ fixes an edge only inside the orbit stated in the triangle checkpoint.

At an edge the source of the bundle map has one more trivial C₇ character than the target. This forces rank at most 13 in characteristic zero. The character counts transfer because seven is invertible, the six eigencharacters are distinct and the two class-sum idempotents extend integrally. A 13-dimensional minor is a unit modulo 1009. On the eight-variable graph chart write M for the matrix in the complement obtained by omitting the edge basis vector in Λ²V. The differential is the map from the eight graph motions into Hom(ker M,coker M). Its rank is seven at all six coordinate edges tested. The rank-13 Schur complement has seven entries, giving a smooth curve germ and a unique component at each edge.

For the first component use edge (1,2), for the second (0,3), numbering the eigenvectors starting at zero in increasing order of their residue eigenvalues. The tangent character is respectively 394 and 105. Normalize one nonzero entry of the kernel vector θ to one and use a graph entry with nonzero tangent coefficient as t. The remaining twenty variables in M(t)θ(t)=0 have invertible Jacobian. The script recursively computes the unique series modulo t^510. The ranks of the coefficient matrices of degree 1, 2, 3 Plücker monomials are respectively 15, 105, 490 on each germ. Unit minors give the same lower bounds in characteristic zero, where the local ring has the same implicit parametrization. For the degree Δ of the component containing the edge, normalization and h⁰(L) ≤ deg L + 1 give 490 ≤ 3Δ + 1. Thus Δ ≥ 163.

## A degree bound that also controls excess components

Here A varies in the open subset of LG(10,20) of Lagrangians without decomposable vectors. Fix a general Plücker hyperplane H. In G ∩ H consider pairs (U,[θ]) in the projectivized rank-14 source. Write U = ⟨u,v⟩. The two vectors u∧θ,v∧θ must span an isotropic two-plane to lie in A. Dependence would imply, after changing basis, θ = u∧w modulo Λ²U, giving a nonzero decomposable element of A. The isotropy equation is u∧v∧θ² = 0. On each fibre this is the pullback of the nondegenerate rank-six Plücker quadric on Λ²(V/U). Its projectivization is an irreducible quadric of dimension twelve. The rank-two condition is open. Over these pairs the choices of A form a Lagrangian Grassmannian LG(8,16) of dimension 36, before removing the closed locus of Lagrangians with decomposables. The resulting total incidence is irreducible of dimension 7 + 12 + 36 = 55, equal to dim LG(10,20). It is proper over the chosen open set of A since the full closed incidence there has no dependent pair.

At a general hyperplane intersection with a generically transverse component in a fixed fibre, rank is 13, the kernel is unique and the seven local Schur equations together with H have full Jacobian in the Grassmannian variables. Thus the incidence is étale over the Lagrangian parameter at that point. The edge computation supplies such a component, so the projection is dominant and generically finite. The general fibre has no higher-corank point (which would yield a positive-dimensional fibre of kernel choices) and is reduced by generic smoothness. By the maximal-minor case of Thom–Porteous its degree is

    ∫_G h · c₇(U*⊗C¹⁰ − (Λ²V/Λ²U)) = 1980.

For the Chern roots a,b of U*, take h = a+b and the degree-seven part of (1+a)^10 (1+b)^10 (1−a−b). Grassmann integration extracts the coefficient of a^5 b^4 after multiplying by h(a−b). In particular, even when excess components have yet to be excluded, all generically transverse components in a particular fibre have sum of degrees at most 1980. Each of their distinct general hyperplane intersections lifts étale-locally to the general fibre.

The edge component's stabilizer contains C₇. The maximal subgroups of A₇ show that any proper subgroup containing C₇ has index at least 15. If the component moved, its conjugates would contribute at least 15 × 163 > 1980. It follows that C is invariant and contains all 360 edges. The action is faithful since A₇ is simple and moves the edges.

## What the involutions contribute

Each of the 105 double transpositions acts projectively on V with eigenspaces P and N of dimensions four and two. Up to scalar the relevant eigenspace of Λ³V is Λ³P ⊕ (P⊗det N), with its perfect symplectic pairing. The Lagrangian in it has dimension four. It avoids Λ³P because every trivector on a four-space is decomposable. After volume choices it is the graph of a symmetric form q on P. The script checks that q has rank four for both A.

For U in Gr(2,P), seek a kernel using θ = α + c·ν with α in Λ²P and ν a volume bivector of N. The equations are that the alternating form on P corresponding to α restricts on U × P to c q, up to a fixed sign. For c=0 this gives just the zero source class in this ansatz. For c=1 such an alternating extension exists precisely when q vanishes on U × U. Both rulings of the smooth quadric in P(P) therefore give Plücker conics in D. The verifier checks one point of each ruling, with full tangent rank seven and original rank thirteen. These points lift on the smooth scheme of maximal isotropic planes and the unit minors persist. An orbit computation on the spans of the conics gives 210 distinct planes modulo 1009, hence at least that many in characteristic zero. The construction gives at most two per involution. Thus all 210 are distinct, form one orbit, and contribute 420 to the degree bound. In particular Δ ≤ 1560.

## An invariant parameter on the edge curve

For a linear form l on Λ²V, sum (l ∘ g)^6 over the 2520 projective group elements using actual linear lifts. The centre of 3.A₇ acts trivially in this degree, so the result is an invariant section. In the graph chart the pivot Plücker coordinate is one. If the two edge eigenvalues are λᵢ,λⱼ and the free coordinate has character η, an invariant sextic's restriction f satisfies

    (λᵢ λⱼ)^6 f(ηt) = f(t).

Both charts give orders congruent to 5 modulo 7. This relation holds identically on the unique formal germ because t is a graph entry, hence an eigenparameter. Averaging fourteen explicitly seeded forms and expanding gives rank four on columns t^5,t^12,t^19,t^26 for each Lagrangian. The certificate uses powers of integers in the residue eigenbasis, which lift to the chosen local ring. The minor is a unit, and the permitted-order congruence lifts as a character identity. Gaussian elimination on these four columns in characteristic zero produces invariant sections s₅,s₁₂,s₁₉,s₂₆ of exactly the indicated orders at the selected edge and hence at every edge. Coefficients of later orders may be nonzero.

The nonzero section s₂₆ yields 6Δ ≥ 26 × 360 = 9360. Combined with the conic bound this forces Δ = 1560. On the normalization s₂₆ vanishes precisely at the edges, to order 26. Thus s₂₆/s₁₉ has exactly 360 zeros of order seven and degree 2520. Its invariance and the faithful group action imply

    C(normalization)^A₇ = C(s₂₆/s₁₉).

This determines the quotient over the constant field. It also identifies one full branch fibre with inertia seven.

## Exhaustion and a genus bound

For general H, the known components give exactly 1980 distinct transverse points above the special A. Any further positive-dimensional irreducible component would give another point of the incidence over this A outside the 1980. To see why even an excess component is impossible, choose a trait in the irreducible total incidence through such a point whose generic point maps to the finite étale locus of the projection. Pass to its strictly henselian completion. The 1980 transverse special points give 1980 distinct generic points by étale lifting. The trait itself gives a further generic point, distinct by separatedness. This contradicts the computed generic degree. Every component of the maximal-minor locus has codimension at most seven in the smooth eightfold. It follows that there are no isolated set-theoretic components either. Expected codimension now gives Cohen–Macaulayness by the maximal-minor theorem, and transverse generic points on all components give reducedness. This argument does not determine singularities where components intersect.

The faithful A₇ action on the normalization excludes genus zero or one by the finite subgroups of PGL₂ and the structure of elliptic curve automorphisms. With rational quotient and a known order-seven branch, Riemann–Hurwitz gives g = 1 + 1260(−2 + Σ(1−1/e)). The orders in A₇ are 2,3,4,5,6,7 for nonidentity elements. Among positive deficits below 3/28 only the signature (2,3,7) is possible in the presence of order seven. The permutation verifier fixes one 7-cycle and enumerates the 14 factorizations into an involution and an element of order three. Each generates a subgroup of order 168. Conjugation in S₇ covers both A₇ classes of 7-cycles. Hence g ≥ 136. The exact signature has not been determined.

## Consequence for the signed septic

C descends as a single geometrically integral component to the twist. The 210 conics descend as a single orbit, giving a degree-210 component-choice field while full A₇ persists. On the main component, the quotient coordinate survives twisting because the group acts trivially on it. Over the unramified part this gives a concrete matching problem: find a parameter over an admissible preparation for which the degree-2520 fibre is the input A₇-torsor, with the action convention fixed by the twist. Such a match gives a rational U on the twist. The surface point then follows by the preceding common-kernel quartic construction on its good open locus. A branch parameter for which the twist has a point requires separate stabilizer analysis. Existence of the quotient coordinate alone gives no match for the generic signed septic. The work establishes neither a Hilbert 13 solution nor a Lean result.

## Reproduction and attribution

From the extracted archive, run `python check.py`, `python invol.py` and `python groups.py` in that directory with Python 3 and NumPy. The three included output files are from the complete verified run. The extra endpoint and invariant rows are diagnostics. The proof uses the sextic pivots and the cubic jet bound. All residue arithmetic uses integers, including the exterior-power computations.

- Simone Billi and Tomasz Wawak, *Double EPW-sextics with actions of A₇ and irrational GM threefolds*, especially §2, for the matrices, Lagrangians and absence of decomposables. https://smf.emath.fr/system/files/filepdf/Billi_Wawak.pdf
- ATLAS of Finite Group Representations, *Alternating group A₇*, for the maximal subgroups. https://brauer.maths.qmul.ac.uk/Atlas/v3/alt/A7/
- The Sylow-triangle orbit and the quartic surface-point construction are prior project results. The archived code regenerates the rank, tangent, jet, conic and invariant calculations here from the two generator matrices.

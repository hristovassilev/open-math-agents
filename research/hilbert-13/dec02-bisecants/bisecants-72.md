# Seventy-two bisecants give a quadratic last step to the fourth trace

2 December 2026. Over the complex numbers let pⱼ(y)=Σyᵢʲ, let V be the trace-zero permutation space on seven letters with the dot product, and put X={p₂=p₃=0} and Y={p₂=p₃=p₄=0} in its projectivization. Take x to be the generic projective ordered input tuple, with p₄(x) nonzero. A bisecant here is a line through x contained in the trace quadric, whose residual pair of points on the trace cubic both lie on Y.

**Result.** There are exactly 72 such lines. They form one orbit with full symmetric geometric group S₇₂, even over the ordered input root field. Over the field of an individual line, a quadratic equation gives one of its two distinct fourth-moment normalizations; generically this quadratic is irreducible. The endpoint field has degree 144. All 72 lines and their endpoint pairs are intrinsic to the unsigned septic. No choice of ruling enters this definition.

## The direction equations

Fix x and choose a linear complement to its span inside x⊥. The directions d of lines on the quadric through x form a quadric surface in the projectivization of this complement. Over an algebraic closure it is a product of projective lines with hyperplane bundle O(1,1). With a representative d of the direction, write on the line

    p₃(ux+d) = A u² + B u + C,
    p₄(ux+d) = D u⁴ + E u³ + F u² + G u + H.

Here D=p₄(x) is nonzero. The coefficient of uʲ in a kth moment is homogeneous of degree k−j in d. The point x itself is the cubic's known point at infinity. A genuine bisecant with A nonzero is characterized by divisibility of the quartic by the quadratic. Clearing the remainder coefficients by A³ gives two sections

    r = D(2ABC−B³) + EA(B²−AC) − FA²B + GA³,
    z = D(AC²−B²C) + EABC − FA²C + HA³.

They have bidegrees (6,6) and (7,7), so their total proper intersection has length 84. If A=0 then r=−DB³, hence B=0. The locus A=B=0 consists generically of four reduced points, and C is nonzero at all four, as also tested by their binary resultants. Near such a point A,B are parameters. The equation z has nonzero linear term DC²A, so gives A=B²/C+O(B³). Substituting in r leaves a term DB³ with nonzero coefficient, giving local length three. This removes 12 extraneous units, leaving 72 lines.

## Direct verification of existence and distinctness

The computations use a split chart for the quadric of directions, writing d=v(b₀+t b₁)+c₀+t c₁ modulo x. The stored bases are verified by dot products, rank and polynomial minors; t,v are ruling coordinates. The degree-84 binary resultant in t of r,z in v has the factorization

    constant × (degree-four flex polynomial)³ × (squarefree degree-72 polynomial).

The degree-four factor is the resultant of A,B. It is squarefree, and it shares no root with the resultant of A,C. These assertions hold in all five displayed fibres, including homogenization at infinity. The direction-form degree bounds and the 84 distinct intersection units counted with multiplicity rule out a common component: a component dominating t would make the resultant identically zero, and a vertical common component forces a high multiple root of that resultant (if both forms vanish along a whole fibre, the Sylvester determinant has order at least six there). In each flex fibre the length-three base point exhausts the multiplicity and in each true fibre the length-one point exhausts it. Thus each of the 72 simple residual t-values gives exactly one direction over its own field.

The independent test of the endpoint discriminant computes the resultant in v of r and B²−4AC, and checks that it is coprime to the squarefree residual degree-72 factor. Its gcd has degree zero in every tested fibre. Hence both endpoints are distinct on each genuine line, and extraction of the quadratic is valid. The nonvanishing of all leading coefficients, minors, resultants and discriminants persists generically. Indeed one can lift the sample coordinates in smooth étale charts of the projective ordered input family and its frames; the latter amount to coordinates on the two split rulings and linear lifts of directions. The equations on the direction quadric and the lines themselves are intrinsic. The same computations prove good reduction of the 72-element finite étale direction scheme near the test points and over the generic characteristic-337 fibre.

A normalization y provides a septic root by the usual fourth-trace reduction. Newton's identities give the transformed equation T⁷+aT²+bT+c. If c is nonzero a seventh root normalizes it, leaving two input coefficients. When c vanishes one can use the two coefficients of the nonzero sextic factor. There are at least five distinct nonzero image values: fewer would contradict the Vandermonde equations from the first four power sums. At least one nonzero value occurs exactly once by counting the seven roots. The preimage of such a value is recovered by a polynomial gcd. Thus selecting a line and taking its quadratic endpoint really suffices. Selecting the line by a permitted tower remains the issue.

## Geometric monodromy

| Ordered input over the field of 337 elements | Degree-72 factor pattern |
|---|---|
| 68,90,285,308,146,161,290 | 1,1,70 |
| 302,283,260,246,22,238,334 | 2,33,37 |
| 109,198,48,264,84,122,186 | 1,1,5,9,56 |
| 195,185,201,324,43,100,300 | 1,1,3,16,20,31 |
| 157,139,303,5,106,131,170 | 1,4,7,12,20,28 |

The only subset sums common to all five cycle patterns are 0 and 72. This proves transitivity of the arithmetic group. A power of the second element is a 37-cycle. Both the number and the size of blocks in a nontrivial system on 72 letters are at most 36, ruling out imprimitivity. Jordan's theorem now implies that the group contains A₇₂. The two different signs at degree-one points over the same finite field exclude a constant sign character. Normality of geometric monodromy gives the entire S₇₂ geometrically. At the first input two rational lines even have opposite endpoint-discriminant signs:

| t,v | A,B,C modulo 337 | Quadratic character of B²−4AC |
|---|---|---|
| 163,8 | 282,285,334 | −1 |
| 232,305 | 2,169,2 | +1 |

Consequently the endpoint double cover of the geometrically irreducible line cover is itself geometrically connected. In particular the quadratic last step cannot generically be omitted over the individual line field.

These geometric conclusions lift to characteristic zero. One proof uses the smooth integral parameter model at 337 on which the line cover and its labelled-frame torsor are finite étale. After specializing at the generic point of the special fibre, the residue splitting group injects into the decomposition group. Extending the number field of constants first cannot alter the special geometric group; this proves the characteristic-zero geometric assertion. For endpoints the same argument applies to geometric connectedness of their degree-144 étale cover. Equivalently, a splitting into components after a finite extension of constants would extend over a normal DVR-local parameter model by idempotents, and would split the geometric special fibre. Product normalization to the ordered input roots adds an extension of degree dividing seven. The joint group for endpoints embeds in the wreath product of the sign group on 2 letters by S₇₂ and surjects on S₇₂, with elementary 2-group kernel, so it has no cyclic quotient of order seven. The product normalization consequently preserves the geometric assertions for both lines and endpoints.

Finally the complete configuration is invariant under every permutation of the seven coordinates: the lines lie in the trace quadric and their unordered endpoint divisors are defined by the cubic and quartic on the same lines. This gives descent to the unsigned coefficient field. The group there on the 72 lines can only be larger, so is still S₇₂. In either spin component the parameter t is the unique maximal plane of the ruling through a given line. Changing component re-parameterizes the same bisecants and does not introduce another set of 72 choices.

The group supplies a sharp relative-step bound when arity is unrestricted. At the first tower step where the residual group on lines ceases to contain A₇₂, the subgroup index divides the step degree and is at least 72. This follows from simplicity and 72!/2>71!. A line can itself be chosen in degree 72, followed by degree at most two for its endpoint. General two-input functions may have degree at least 72; the result does not bound their arity. For Jordan's theorem see G. A. Jones, *Primitive permutation groups containing a cycle*, Theorem 1.1, https://doi.org/10.1017/S000497271300049X .

**Verification.** Run “python3 check-bisecants.py” with SymPy from this directory. It computes the two remainder sections and the direct modular eliminations anew. It does not infer the 72 roots by removing ramification values from the discriminant of the earlier (12,12) curve.

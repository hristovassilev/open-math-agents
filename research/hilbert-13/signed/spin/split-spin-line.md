# Putting the auxiliary octic on a projective line with a field coordinate

Let A=F[x]/(x⁷+ax³+bx²+cx+1) over the signed coefficient field F. Its trace-zero subspace V carries the six-dimensional quadratic form q(y)=Tr(y²). In the ordered-root basis its form is the sum of seven squares on the hyperplane of coordinate sum zero. The two halves of the spin representation are distinguished over F. The vector x is isotropic, so it gives a twisted projective line on which the eight auxiliary points lie.

The line can be split by a single explicit square root. Put

    h = x⁴ + 4a/7 − (5b/4a)x³ + ((25b²−24ac)/(16a²))x²,
    d = (768a⁵+7840a²b+4032a²c²−12600ab²c+4375b⁴)/(1792a⁴).

The expressions are in the generic coefficient field, where a is nonzero. Direct trace calculation gives

    Tr(h)=Tr(xh)=Tr(x²h)=0,    Tr(h²)=4ad,    Tr(x⁴)=−4a.

For example Newton's identities give the traces of the first eight powers as 0,0,0,−4a,−5b,−6c,−7,4a². Substituting these values verifies the displayed formulas. The element d is nonzero since its specialization at (1,0,0) is 3/7. Now x and h+√d·x² are independent, mutually orthogonal isotropic vectors: their degrees in x are one and four, and the seven powers 1,x,…,x⁶ are a basis. Splitting off two hyperbolic planes leaves a binary quadratic form whose signed discriminant is a square. Indeed the signed field trivializes the discriminant of the degree-seven trace form, and the trace-zero complement differs by the line ⟨7⟩ over a field containing ℂ. Thus the residual binary form is also split. Equivalently, one can extend the displayed isotropic two-plane inside x⊥ to either ruling of maximal isotropic planes. This exhibits a point over F(√d) on the twisted spin line, giving it a rational coordinate there. The degree-eight recipe can therefore be viewed as an ordinary univariate octic after two successive one-input square roots, first the septic discriminant and then d.

This step only puts a coordinate on the line. Even over the ordered-root field the eight intersections have splitting group S₈. A further quadratic extension can leave S₈ or reduce it to A₈, both transitive and nonsolvable. It does not give an intersection point by radicals. Whether the specific octic can be solved by nested two-input algebraic functions remains open.

The accompanying trace computation uses only exact polynomial arithmetic.

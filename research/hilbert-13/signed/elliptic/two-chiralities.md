# A 48-point auxiliary normalizing system in the original seven coordinates

Let (x=(x_1,\ldots,x_7)) be the generic ordered projective septuple with its first three power sums zero, normalized to have product \(-1\) when required. Write \(p_j(y)=\sum_i y_i^j\). Consider the following equations on the projective vector (y):

\[
p_1(y)=\sum_i x_i y_i=p_2(y)=\sum_i x_i y_i^2=p_3(y)=p_4(y)=0.
\]

They define a reduced complete intersection of 48 points, cut out in \(\mathbf P^4\) by equations of degrees (2,2,3,4). Over the signed coefficient field the points form two independent degree-24 orbits. Their joint geometric permutation group is (S_{24}\times S_{24}) even after adjoining all seven original roots and the additional coordinate square root. Over the unsigned coefficient field the two orbits are interchanged, giving the full wreath product ((S_{24}\times S_{24})\rtimes S_2). If one can reach any one of the 48 points by permitted calls in the **twisted** system over the coefficient field, its representative (after choosing a projective chart) gives a normalization and an original root is then attainable. Writing the sums in ordered coordinates supplies a splitting-field description; intrinsically they are traces in the septic algebra and give equations in the power-basis coefficients of an unknown (y\in F[x]\).

To see the geometric equivalence, both (x,y,y^2) are considered inside the trace-zero six-space. The displayed equations make their span totally isotropic. The vectors (y,y^2) are independent for every such projective (y): otherwise its entries are zero or one common nonzero value, contradicting its vanishing trace in characteristic zero. The locus of (x) for which (x=u y+v y^2) can occur has dimension at most two. The locus of projective (y) with (p_1,\ldots,p_4=0) has dimension two, since its elementary symmetric quotient has only its last three coefficients free before projectivization. For each such (y), the condition (p_3(x)=0) gives (v^2(3u p_5(y)+v p_6(y))=0), hence at most two values of ([u,v]), unless (p_5(y)=p_6(y)=0). In the exceptional case the projective (y)'s are finite, being proportional to ordered sets of all seventh roots of unity. Their corresponding (x)'s have dimension at most one.

Consequently, for generic (x) the span (W=\langle x,y,y^2\rangle) is a maximal isotropic plane, of unique spin chirality. On the cubic in the associated projective plane \(\mathbf P(W)\), the point (y) is singular: the polar differential is represented by (y^2\in W=W^\perp) in the trace-zero space. Conversely, a singular point on any of the two chiral plane cubics through (x) has trace zero and is isotropic. The vanishing of that differential gives (y^2\in W\) (its trace is already zero), forcing every displayed equation. On each spin line there are 24 singular cubic fibers, all nodal by `elliptic.py`, hence each has one unique singularity defined over the residue field. The two sets of nodal singularities are disjoint by uniqueness of (W). The complete intersection has no other points by the same equivalence, and has degree 48 by Bézout, so all are reduced.

## The common four flex choices

The two chiral sets of 24 nodal choices are disjoint. The flex choices in the two cubic pencils, in contrast, have a canonical identification. The lines in the Klein quadric through (x) are parametrized by the quadric of null directions in \(\mathbf P(x^\perp/\langle x\rangle)\), isomorphic to \(\mathbf P^1\times\mathbf P^1\). Its projections send a line to the maximal plane of either ruling containing it. The line is tangent to (p_3=0) at (x) exactly if its direction is perpendicular to (x^2). This cuts a smooth ((1,1)) conic, since (q(x^2)=p_4(x)\ne0) generically. Its projections identify the two ruling lines by a projective isomorphism. For paired planes the tangent to either cubic at (x) is therefore the very same projective line in the Klein quadric. The condition of third-order contact with (p_3=0) depends only on that tangent line and identifies their four flex points. Hence the two flex splitting fields coincide.

## Independent field checks

In the modular construction a transposition of two ordered coordinates interchanges the chiralities. The factor-degree certificates from `permutations.py` establish the full symmetric factors separately. Run `python3 chiralities.py` for nine independent-sample rows covering the two configurations at the same ordered-root septuples. The differences of their Frobenius parity vectors have rank eight on the nine entries: the flex quartic, and degrees (8,12,24) for each chirality, together with whether the explicit radicand is nonsquare, with the flex entry repeated to check its equality. After identifying the flex fields, this is the maximum rank. The special-fiber geometric group projects onto every symmetric factor and has independent signs across *all* factors. Inductively by Goursat, any proper subdirect product gluing a new (S_n) to the preceding product would impose a relation of signs: every nontrivial quotient of (S_n), (n\ge 3), admits the sign quotient (C_2), and characters of the preceding product are sums of its sign characters. This also holds with repeated isomorphic factors. As in `README.md`, smooth specialization, extending constants and the cyclic-seventh-root scale preserve the result. The exact group over the normalized ordered-root field is

\[
S_4\times (S_8\times S_{12}\times S_{24})^2\times C_2.
\]

This independently verifies that the two degree-24 covers retain their entire groups after adjoining all available flex choices and all eight- and twelve-point fibers of either chirality, together with the explicit coordinate square root. It does not prove any lower bound on sequences of unrestricted two-input calls.

## The genus-nine curve behind the 48 points

The 48-point scheme can also be seen on one tetragonal curve in each of two ways. The null directions in (x^\perp/\langle x\rangle) form the smooth quadric (Q\simeq\mathbf P^1\times\mathbf P^1) over the ordered-root field. Choose a null representative (v) of the direction. Every point (y) on the corresponding line in the Klein quadric can be written (y=v+u x), away from its point at infinity (x). Its third power sum is the quadratic

\[
 p_3(y)=p_3(v)+3A u+3C u^2,\qquad A=\operatorname{Tr}(xv^2),\quad C=\operatorname{Tr}(x^2v).
\]

Thus the branch curve on (Q) is (B:3A^2-4C p_3(v)=0), which is unaffected by translating (v) by (x) and has bidegree ((4,4)). In pencil coordinates this is precisely the binary-quartic discriminant (Q(V,W)^2-4L(V,W)R(V,W)) above, up to a nonzero global constant. Write (Q(V,W)) here for a quadratic coefficient and (Q) in the first sentence for the parameter quadric. Each restriction along a ruling generically has four roots. Its 24 simple discriminant fibers force (B) to be smooth: locally a singularity at a fiber with one double point would force the first-order transverse derivative of the quartic to vanish there, giving at least a double discriminant. A triple point, two double points or a whole fiber would also give a repeated discriminant zero. These local checks can be made after any constant change of the fiber coordinate. A smooth effective divisor of bidegree ((4,4)) on the quadric is connected by ampleness, and has genus (9) by adjunction. Its two degree-four projections each have 24 simple ramification points. At a doubly intersected direction the single colliding point of the double-cover cubic is its node. Accordingly these two ramification divisors give exactly the two sets of 24 normalizing choices. Four flex directions lie on the ((1,1)) conic (C=0), where the equation restricts to (3A^2), giving double contact.

**The branch positions genuinely carry three parameters.** For a single spin pencil recalibrate the coordinate and any overall scalar in the binary forms. If a tangent deformation fixes the projective discriminant divisor, then there is a scalar (k) with

\[
12 I^2\dot I -2J\dot J = k(4I^3-J^2).
\]

Coprimality implies that (J) divides (3\dot I-k I), a form of degree eight, while \(\deg J=12\). Therefore \(\dot I\) is proportional to (I). Infinitesimal coordinate changes in \(\mathrm {PGL}_2\) can be subtracted first, by equivariance. The previous exact tangent test on the spin octic exhibits three independent directions modulo coordinates. Consequently the pole divisor of this elliptic (j)-map (the 24 branch values of the tetragonal map) also varies in three dimensions modulo fractional-linear changes. This rules out a two-parameter projective normal form on this particular line. A more general change of auxiliary variables remains possible.

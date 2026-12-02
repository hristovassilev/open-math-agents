# The root-weighted degree-900 cover has full symmetric monodromy

2 December 2026

Let X be either of the smooth signed EPW edge curves and let φ:X→P⁵ be its birational, basepoint-free degree-900 map given by the seven conjugate sections. The input root vectors vary on the smooth threefold S in the trace-zero dual P⁵ given by p₂=p₃=0. For the actual section Σrᵢsᵢ, the geometric permutation group over S is S₉₀₀. The result holds over both the field of the ordered, product-normalized roots and the original signed coefficient field. The proof uses the earlier double transitivity and exhibits an ordinary simple branch in the restricted family.

## A tangent hyperplane belonging to the actual input family

For an immersed point z write L_z for the projective tangent line to φ(X). The map z↦L_z extends over the smooth complete curve using the Grassmannian. Put D_z=S∩L_z^⊥, the root-weight vectors giving a hyperplane through that tangent line. Two assertions suffice.

1. For general z, D_z is a smooth complete intersection of degrees two and three in its P³. Such a projective curve is connected by the complete-intersection resolution, hence integral by smoothness, and its linear span is its P³.
2. There is a pair of points z,w for which S∩L_z^⊥∩L_w^⊥ is empty.

The computations below establish both on the marked models. Smoothness and properness give the first assertion from one smooth fibre. The pairs for which the indicated intersection is nonempty form a closed set in X×X by projecting the projective incidence. The second assertion makes it proper. For general z there are consequently only finitely many possible w for a second contact.

Here are details ensuring that these finitely many w can be excluded. For general z the only w with L_w=L_z is z itself. Indeed, along a local lift P of the image, the derivative of the tangent-line map is the map from the vector plane span(P,P′) to the ambient vector space modulo that plane. It sends P to zero and P′ to the class of P″. At a general point P″ is outside the plane. Otherwise the tangent-line map would have zero derivative and hence be constant in characteristic zero, confining the curve to a line. The tangent direction to its Grassmannian image thus recovers the unique kernel point φ(z) on L_z. Birationality of φ then recovers z; finite exceptional fibres can be omitted. Also no fixed projective point belongs to every general L_z. Its vector would be killed by that same derivative and would equal φ(z) projectively for general z.

For each w≠z among the finite choices with L_w≠L_z, a hyperplane containing L_w imposes another proper linear condition on D_z because D_z spans L_z^⊥. We can therefore avoid every such w. For the finitely many points where φ fails to be immersive, choose z generally enough that their images are outside L_z and avoid the corresponding hyperplanes in D_z. Finally avoid hyperplanes through span(P,P′,P″) at z. There remains u∈D_z whose hyperplane section of X has precisely one double point at z and 898 simple points. The equation u·P(z)=0 has nonzero differential in the parameters of S there: on S the two independent tangent-line equations cut out the smooth codimension-two complete intersection D_z, so their parameter differentials are independent. Locally one can choose a transverse analytic disc with nonzero derivative of u·P(z); the section on this disc has simple quadratic ramification. Its local monodromy is a transposition.

The earlier ordered-pair incidence proves double transitivity. Conjugating this transposition therefore produces every transposition, giving S₉₀₀ without any classification of permutation groups. Passing from projective ordered roots to the fixed product is a cyclic extension of degree dividing seven. Its intersection with the splitting field is trivial because the only nontrivial abelian quotient of S₉₀₀ is C₂. Descent to the signed coefficient field can only enlarge the permutation group inside S₉₀₀, so it is again the full group.

## Exact tangent checks

Use the letter-quotient polynomials F and the normalized numerators U for g=U/(N(t)(t−c)) from the earlier degree-900 calculation. Where the denominator is nonzero and the roots xᵢ of F are distinct, the seven entries U(xᵢ,t) are projective coordinates for φ. The tangent line is spanned by that row and the row with entries

    U_t(xᵢ,t) − U_x(xᵢ,t) F_t(xᵢ,t)/F_x(xᵢ,t).

The test works over F₁₀₀₉[θ]/(θ²−11), using t=4 for model 485 and t=216 for model 488. The fibre in each case consists of three rational roots and two conjugate pairs. Write a weight vector in coordinates (b₁,b₂,b₃,a+bθ,a−bθ,c+eθ,c−eθ). The three rows giving trace zero, value zero and tangent zero are rational over F₁₀₀₉ in these coordinates. Their nullspace has dimension four. The verifier restricts p₂ and p₃ to its P³ and checks the absence of simultaneous zeros with their Jacobian minors in all four charts using exact Gröbner bases.

For the second point, permute the four nonrational labels by their two disjoint transpositions. This is an even permutation and gives a point in the same A₇ orbit. The five rows consisting of trace zero and value and tangent at both points have a two-dimensional nullspace. The restricted binary quadratic and cubic have no common zero: an affine resultant and the point at infinity are checked separately. For the bundled coordinate choices the resultant residues are 736 and 528.

The specialized t values avoid the four nodes, all branches and poles. Their simple roots lift over an unramified local extension of the marked number-field model in the earlier calculation, with U and its derivatives specializing as in that calculation. Either consistent orientation of the root labels works because a common coordinate permutation preserves S. The even relabelling lifts in the same component. Smoothness of the first projective fibre and emptiness of the second lift by openness and properness. Extending the number field to ℂ gives the required witnesses there.

Run `python3 check-simple-tangency.py` with SymPy. The two preceding research notes in the accompanying archive give the construction of U, birationality, the earlier exact checks and double transitivity. The new conclusion determines the complete monodromy of this particular construction. Whether a two-input algebraic operation can select its point remains open.

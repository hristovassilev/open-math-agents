# Duality of the common-bivector curves in characteristic zero

2 December 2026

Let V be a complex six-dimensional vector space. Fix a Lagrangian A in its third exterior power for the wedge-product symplectic form, and assume A contains no nonzero decomposable trivectors. The common-bivector locus D(A) consists of two-planes U such that some nonzero class of a bivector θ modulo Λ²U satisfies u∧θ∈A for every u in U. Write A⁰ for the annihilator of A inside Λ³V*. The common-bivector constructions for A and A⁰ are naturally isomorphic on their underlying reduced loci.

**The kernel and the Pfaffian.** Choose a basis u,v of U. Isotropy of A gives u∧v∧θ²=0. Any representative with rank two would be decomposable. Unless its support equalled U, some nonzero u'∧θ would then be decomposable, contrary to the hypothesis. The remaining case is the zero class. If θ has rank four with support W, then θ² spans Λ⁴W, so U has nonzero intersection with W. For a nonzero u' in this intersection, u'∧θ is nonzero (the wedge map W→Λ³W is an isomorphism for a rank-four bivector) and every element of Λ³W is decomposable. This is again impossible. Every nonzero kernel class therefore has rank-six representatives.

The cube θ³ in det V is unchanged by adding an element τ of Λ²U, since τ²=0 and τ∧θ²=0. It gives a homogeneous cubic on the kernel whose only zero is the origin. Over an algebraically closed field this implies the kernel has dimension one. Thus on D(A) with reduced structure the kernel varies as a line bundle K and its cube is canonically isomorphic to the constant line det V. This includes points where different components meet.

**Inverse bivector.** Regard θ as an invertible skew map V*→V and let σ=θ⁻¹. Set U'=σ(U) in V*. The relation u∧v∧θ²=0 is equivalent to σ(u,v)=0 by a symplectic basis computation. For τ in Λ²U, the composition τστ vanishes, so

    (θ+τ)⁻¹ = σ−στσ.

The correction belongs to Λ²U', and it vanishes on U as a map V→V*. Thus U' and the projective class of σ modulo Λ²U' are independent of the representative and scaling of θ. Choose a volume form, defining a linear map * from Λ³V to Λ³V*. It sends A onto A⁰ by the Lagrangian property. The form obtained by contracting the same volume with θ is proportional to σ∧σ with nonzero scalar. Contracting further with u shows that *(u∧θ) is proportional to σ(u)∧σ. Hence U' and σ give a point of the dual incidence. This construction is regular in local frames, since the Pfaffian never vanishes, and repeating it returns the original data. The construction commutes with changes of basis, acting contragrediently on the dual.

**Applying duality to the two actual models.** Let a,b be the generator matrices printed in Simone Billi's dissertation, p. 52, and write w²+w+1=0. The following symmetric matrix C from V* to V has determinant −1.

    [2w, 0,  w,  w, 0,  w]
    [ 0, 2w, 0,  w, w,  1]
    [ w, 0, 2w,  0, w,  0]
    [ w, w,  0, 2w, 0,  0]
    [ 0, w,  w,  0, 2w, 1]
    [ w, 1,  0,  0, 1,  0]

Direct multiplication gives aC=Caᵗ and bCbᵗ=C. Thus C conjugates a⁻ᵗ to a⁻¹ and b⁻ᵗ to b. On the quotient A₇ this is the involutory automorphism α sending a to a⁻¹ and fixing b. It exchanges ab and a⁻¹b. Table 2.1 of Billi–Wawak shows that the two ten-dimensional representations R₁ and R₂ are dual, each occurs once in Λ³V, and their unequal character values on those two elements are interchanged.

As a module for the contragredient group action, A₁⁰ is (Λ³V/A₁)*, hence has character R₂*≅R₁. Transport by Λ³C twists that character by α. Consequently Λ³C(A₁⁰)=A₂ by multiplicity one. The same argument in the opposite direction gives Λ³C(A₂⁰)=A₁. This linear computation identifies the actual complementary model only after passage through the dual representation. Billi–Wawak independently identify the ambient sextics as projective duals.

The duality just proved identifies the two normalized main curves. Each has just one nonrational component, and that component has genus 1501 by the earlier edge and inertia certificates. The isomorphism intertwines their A₇ actions by α. In the degree-seven action a is a 3-cycle and b is a 5-cycle. Their supports meet once because ab is a 7-cycle. A transposition interchanging the two letters of the 3-cycle outside the 5-cycle induces α. It carries a letter stabilizer to a letter stabilizer, so the two degree-seven maps of genus-two letter quotients are isomorphic over an automorphism of the quotient line. The order-seven branch is intrinsically marked, as is the unique order-six branch, and the three involution values may permute. The isomorphism of the two marked quotient lines is affine when the order-seven value is placed at infinity.

In particular the two exceptional degree-720 bundles have equal geometric section dimension in characteristic zero. Their classes are preserved because they have the same coefficients at all three involution fibres and use the distinguished order-six and order-seven fibres. This converts the two lifting questions into a single one. It does not establish effectivity. Transport of an individual arithmetic twist must compose its torsor with α. An identification of the two twists of a fixed torsor would require its own descent argument.

**Smoothness of the embedded main curve.** Write H=det(U*) on the ambient Grassmannian, E=Λ²V/Λ²U for the rank-fourteen source, and B=U*⊗(Λ³V/A) for the rank-twenty target. Earlier computations establish expected codimension seven and reducedness for these two models. Because the kernel line K has constant rank on D, the cokernel Q is a vector bundle there of rank seven. The locus is a regular embedding: locally a rank-13 pivot minor reduces its defining ideal to seven functions and its codimension is seven. The normal bundle is Hom(K,Q) by these same local equations (equivalently pullback of the normal bundle of the rank-13 stratum). This assertion is valid at singular points of D. Up to constant determinant lines, det B=H¹⁰ and det E=H. The determinant of Q is (det B)(det E)⁻¹K, so the determinant of the normal bundle is H⁹K⁻⁶. The Grassmannian canonical bundle is H⁻⁶. Adjunction and K³ trivial now give ω_D≅H³.

The degree of D is 1980. Thus its arithmetic genus is 2971. Its normalization has 211 components of total genus 1501. The inertia certificate exhibits 16 transverse intersections of the main component with ruling conics for each of the 105 involutions. Each is an ordinary node and lies on just one conic; thus there are 1680 distinct such nodes. The normalization exact sequence gives

    2971 = 1501 − 210 + Σδ.

The known nodes already supply the entire sum 1680. There are no other singularities. In particular the degree-1560 main curve is smooth in its Grassmannian embedding and the conics are pairwise disjoint. Write Rₑ for the unique orbit of exact order-two points consisting of twelve even-plane points per involution. The other four even-plane points per involution have exact order-six stabilizer. Together their reduced divisor is Δ=Rₑ+R₆. The adjunction identity on the main curve becomes ω_X≅H³(−Δ).

**A second expression for the exceptional line.** The rank-two vector bundle U⊗K maps injectively to the constant ten-space A by common wedging. Its determinant dual L induces the map to Gr(2,A) and equals HK⁻²≅HK up to constant lines. It has an honest A₇-linearization, since the scalar centre acts trivially on U⊗K. At the two mixed-plane involution orbits the determinant character is negative; at Rₑ it is positive. The two characters follow from det(U) and the fact that an order-two lift on K acts trivially, by K³ trivial. Write Rₘ and Rₘ′ for the two mixed-plane orbits. In the normalized A₇-invariant divisor expression for L the remaining coefficients a and b at R₆ and R₇, and the integral whole-fibre coefficient l, are forced by the degree:

    1560=2520l+2520+420a+360b,     0≤a<6, 0≤b<7.

The unique solution is a=2,b=2,l=−1. Since the quotient line has trivial degree-zero Picard group, this determines the line, not just the local characters. If F denotes a whole quotient fibre, then

    L ∼ −F + Rₘ + Rₘ′ + 2R₆ + 2R₇,
    D₇₂₀ ∼ L + Δ − F.

This gives a formulation of the outstanding effectivity test using the Plücker bundle from the ten-space A and the known node divisor. The formula uses the **reduced** node divisor on the main curve.

**The cubic cover of the main curve.** On either normalized main curve the kernel line has exact order three. The perfect central extension 3.A₇ acts on its fibres. A central primitive third root acts on Λ²V, hence on K, as its nontrivial square. If K were trivial on the smooth projective connected curve, the action on its nonvanishing constant section would give a character of 3.A₇, which is impossible for a perfect group with this central action. The cube-root cover defined by fixing the nonzero Pfaffian after a volume choice is consequently connected and étale, and has genus 4501. This conclusion uses the projective six-dimensional representation of 3.A₇ explicitly.

In fact K generates all the A₇-fixed 3-torsion of the Jacobian. Write Γ for the orbifold fundamental group of the quotient line with the five branch orders. Its abelianization has no quotient of order three. Only the generator of order six could survive in such a quotient, and the product relation then forces its image to vanish. The five-term sequence for the extension of A₇ by π₁(X) therefore injects H¹(X,μ₃)ᴬ⁷ into H²(A₇,μ₃). The latter has order three because A₇ is perfect with Schur multiplier of order six. By the Kummer sequence H¹(X,μ₃) is Pic(X)[3], and the nonzero invariant element K attains this bound. Inversion of the symplectic kernel identifies the two kernel lines as mutual duals after pullback, since rescaling θ by a nonzero scalar rescales its inverse by the reciprocal.

**Verification.** Execute `python3 dual-intertwiner.py` with SymPy. The calculation uses exact arithmetic in ℚ[w]/(w²+w+1). Direct calculation of the matrix identities is sufficient to verify the identification.

**Sources.** S. Billi and T. Wawak, *Double EPW-sextics with actions of A₇ and irrational GM threefolds*, Lemma 2.1, Table 2.1, Propositions 2.2 and 2.6, [article](https://smf.emath.fr/system/files/filepdf/Billi_Wawak.pdf). S. Billi, *Automorphisms of irreducible holomorphic symplectic manifolds and related problems*, displayed generators and discussion on p. 52, [dissertation](https://amsdottorato.unibo.it/id/eprint/11133/1/PhD_thesis_Simone_Billi%20Corretta.pdf#page=64). The GAP Character Table Library identifies 3.A₇ as the [perfect group of order 7560](https://www.math.rwth-aachen.de/homes/Thomas.Breuer/ctbllib/ctbltoc/data/3.A7.html). The curve component and genus inputs are the project’s earlier `edge-curve.md` and `exact-inertia.md` certificates.

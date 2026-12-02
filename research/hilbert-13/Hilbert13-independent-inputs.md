# Why independent two-input calls cannot solve Hilbert’s reduced septic

Let K=ℂ(a,b,c), with a,b,c independent, let f=X⁷+aX³+bX²+cX+1, let A=K[X]/(f), and let M be its splitting field. The arguments below are written proofs. The separate Lean submission checks the Tschirnhaus reduction.

**Claim.** Make any finite list of calls to algebraic functions. In call i choose any uᵢ,vᵢ∈K and any element algebraic over ℂ(uᵢ,vᵢ). Take arbitrary rational combinations of all the answers. Even adjoining elements in a subsequent tower of solvable extensions cannot give a root of f. This remains true if one first adjoins an odd-degree extension F/K with solvable normal closure and allows each of the independent calls to choose its inputs from F.

Here a solvable extension means a finite extension with solvable Galois closure. The inputs of different independent calls can be completely different rational functions and their equations can have arbitrary degree and group.

## Three independent collisions in this particular family

Choose s∈ℂ with s⁷=−256/25 and set P=X³+(s/2)X²+(3s²/8)X+5s³/16. Expanding gives

    (X−s)P² = X⁷ − (35s⁴/64)X³ − (7s⁵/32)X² − (35s⁶/256)X + 1.

The cubic discriminant is −245s⁶/128, its constant term is nonzero, and P(s)=35s³/16. Thus f at this coefficient point has three distinct double roots r₁,r₂,r₃ and one simple root s. In the completed local coefficient ring R=ℂ[[δa,δb,δc]], Hensel lifting gives three monic quadratic factors Qᵢ and a linear factor. Let tᵢ be the discriminant of Qᵢ. In coordinates X−rᵢ the central quadratic is X², so the linear part of its discriminant is −4 times the perturbation of its constant coefficient. Differentiating the product at rᵢ shows

    dtᵢ = −4 (rᵢ³ d a + rᵢ² d b + rᵢ d c) / gᵢ(rᵢ),

where gᵢ is the product of the other three central factors. These three rows have nonzero determinant by the Vandermonde formula. Thus the tᵢ form formal parameters. Over U=ℂ((t₁))((t₂))((t₃)), which contains the fraction field of R, the root algebra becomes

    A ⊗ U ≅ U × U(√t₁) × U(√t₂) × U(√t₃).

The three independent squareclasses give three individual transpositions in the generic splitting group. The polynomial is irreducible over K. Indeed, at a=b=0 the specialization X⁷+cX+1 is primitive and linear in c over ℂ[X] with coprime coefficients X and X⁷+1, and factors of the monic generic polynomial would specialize to factors of the same positive X-degrees. The generic group is therefore a transitive group of prime degree containing a transposition. The conjugate transpositions form the edges of a graph whose connected components are blocks. Primitivity makes the graph connected, so these transpositions generate S₇.

## The septic algebra cannot descend to two parameters

Take the quadratic trace form q(x)=Tr(x²) of A. Write wᵢ for its Hasse–Witt invariants, using mod-two Galois cohomology. Over U the trace form is isometric to four copies of ⟨1⟩ plus ⟨t₁,t₂,t₃⟩, since 2 is a square. Hence w₃(q) restricts to the cup product (t₁)(t₂)(t₃). Successive residues at t₃,t₂,t₁ give 1 in ℤ/2, proving that the class was nonzero over K. If A descended to an étale algebra over a subfield of transcendence degree at most two over ℂ, functoriality would make w₃ the pullback of a zero class, because that subfield has 2-cohomological dimension at most two. This also proves that the essential dimension of this particular degree-seven algebra over ℂ is exactly three.

This is the classical trace-form obstruction for symmetric groups. The transverse triple collision above verifies it on the specific reduced family, which has only three free coefficients. A lower bound for the universal S₇ torsor alone would not justify its application to this family. See Berhuy and Favi, *Essential dimension: a functorial point of view (after A. Merkurjev)*, §3, especially Corollary 3.11. https://ftp.gwdg.de/pub/misc/EMIS/journals/DMJDMV/vol-08/11.pdf

## From one call to an arbitrary independent batch

For one pair u,v, put E=ℂ(u,v), and let E₀ be its relative algebraic closure in K. Take a finite Galois extension N of E₀ inside the chosen algebraic closure containing the answer. Since K/E₀ is regular, restriction identifies Gal(KN/K) with Gal(N/E₀). Every intermediate field of KN/K descends by taking the same subgroup over E₀. In particular, if KN contained a root, its degree-seven field A would descend to E₀, in contradiction to w₃(q)≠0.

For multiple pairs let Bᵢ=KNᵢ denote their respective Galois fields as above, with Nᵢ taken over the relative algebraic closure of its own input field. If a compositum B₁B₂ contains M, restriction gives a surjection Gal(B₁B₂/K)→S₇. The kernels of the restrictions to B₁ and B₂ commute, since restriction embeds the source in the product of the two Galois groups and these kernels occupy opposite factors. Their images are commuting normal subgroups of S₇. Two nontrivial normal subgroups of S₇ both contain the nonabelian group A₇, so at least one image is trivial. The quotient then factors through one projection and M already lies in that factor. Induction proves the same for any finite number of calls.

Consequently the combined Galois field B does not contain M. Gal(MB/B) identifies with a nontrivial normal subgroup of S₇ and contains A₇. Passing to a finite solvable Galois extension of B still leaves a group containing A₇, because A₇ is perfect. It acts transitively on all seven roots. Taking a normal closure handles a finite tower of solvable extensions and any choice of branches. This proves the claim over K. It also allows solvable operations to be interspersed among calls whose nonsolvable answers all come from inputs in K, by first taking the joint Galois field of the independent calls.

For the stated preprocessing variant take F/K of odd degree with solvable normal closure. The intersection F∩M is contained in the maximal solvable Galois subextension of M and has odd degree. It is therefore K. Thus Gal(MF/F)=S₇. By restriction and corestriction w₃(q) stays nonzero over F. Replacing K by F in the independent-call and compositum arguments proves the variant.

## Why the argument stops

Adjoining the square root of the discriminant is a permitted one-input call. It leaves A₇ as the splitting group, but it kills w₃. Indeed for any diagonal quadratic form over a field containing ℂ, w₁w₂=w₃. The terms containing a repeated degree-one symbol vanish because (d)(d)=(d)(−1)=0, and each three-distinct-symbol term appears three times. After the discriminant becomes a square, w₁ vanishes. The trace-form obstruction therefore supplies no contradiction for a later nonsolvable call that can use that square root as an input. The existence or impossibility of unrestricted adaptive towers remains open.

## What a successful adaptive tower would have to accomplish

There is a more precise target after adjoining the square root of the discriminant. Work over the resulting field F₀, where the splitting group is the simple group A₇. Enlarge each proposed call by taking all algebraic conjugates of its answer over the two inputs. These conjugates are still matched by the same two inputs. This replaces the call by a finite Galois layer and contains the original tower. At the first layer where the splitting field meets the new layer nontrivially over the preceding field F, the entire splitting field MF must lie in the new layer. The intersection is Galois over F and Gal(MF/F)=A₇ is simple. Before that layer every Galois layer is linearly disjoint from the current splitting field. If a root is eventually recovered, such a layer must occur.

The same regular-base-change argument then shows that the A₇ splitting extension over this particular F descends to a field of transcendence degree at most two in F. Conversely, if such a descent exists after a preparatory permitted tower, choose a transcendence basis of that field. Its descended roots are algebraic over the resulting at-most-two inputs, so the tower can be completed. This places the unresolved issue in the possible drop in essential dimension under preparatory extensions which leave the full A₇ splitting group in place. This distinction between essential dimension and resolvent degree is consistent with Farb and Wolfson, *Resolvent degree, Hilbert’s 13th Problem and geometry*, §2. https://arxiv.org/abs/1803.04063

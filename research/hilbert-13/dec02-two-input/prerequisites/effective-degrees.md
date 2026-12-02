# Effective degrees on the two signed EPW edge curves

2 December 2026. Let X be either smooth normalized edge curve for the A₇ EPWs of Billi and Wawak. Write G=A₇, B=X/A₆, F for the original signed septic field over ℂ and M/F for the ordered torsor. Write Xᵗʷ for the twist. We use the preceding edge-curve, exact-inertia and matching-degree results, including honest linearization of the divisor class arising from a point of the twist. This note concerns smooth X.

**The minimum closed-point degree on Xᵗʷ is exactly 360.** Its degree-360 point is the constant orbit of triangle edges. The only other closed point of degree strictly below 720 is the order-six orbit of degree 420. The index remains 60. The least point degree above a nonconstant quotient parameter is **either 720 or 900**. Degree 900 occurs, and a degree-900 field can be chosen linearly disjoint from M. Whether that choice can be made by algebraic functions of at most two inputs remains open.

After an initial extension of degree three, any further field degree for a point is divisible by 20 and at least 120. For an unramified nonconstant match it is at least 240. These are total degree statements. Existence over degree 900 does not supply an allowed tower.

## Recovering the genus-two quotient

Let P be the totally ramified point of B above infinity. The geometric inertia data already proved are 2,2,2,6,7 with cycle types (2,2,1,1,1), (3,2,2), (7) on the seven letters. Write the order-six fibre as 3Q+2R+2S. The preceding invariant sextic of order 26 cuts out precisely 26 times the reduced edge orbit on X. A₆ acts freely and transitively on that orbit. Ratios of A₆-invariant Plücker sextics to this denominator therefore belong to H⁰(B,26P).

The new computation averages powers of linear forms on Plücker space over the actual subgroup of order 360. It uses the same implicit local edge chart as the preceding certificate. At p=1009 the orders of a row-echelon basis are 0 through 23 inclusive and 26, on both curves. Rank on columns 0 through 23 gives a numerator of exact order 23 in characteristic zero. The rank bound is 25 by genus-two Riemann–Roch and the independent denominator provides the 25th row. Thus the function x obtained at order 23 has a single pole of order three at P. In particular P is ordinary, since 3 is a gap at a Weierstrass point in genus two. The G-invariant sextic of order 19 gives the function t with unique pole 7P by the same division. In the chosen coordinate the quotient of X by G is the t-line. The two functions generate the field of B because 3 and 7 are coprime.

There is a unique polynomial relation monic in x of degree seven with support 3i+7j ≤ 21. Indeed the norm polynomial of x over ℂ(t) has polynomial coefficients, since x is regular at all finite fibres, and their pole orders give the displayed bound. The certificate finds it by a one-dimensional nullspace on local expansions, multiplying by a uniformizer to order 21 to clear its pole. This also specifies a characteristic-zero construction by finite linear algebra: lift the roots of unity/eigenvalues and the same group words, lift the integer linear forms, and take the indicated independent rows and pivot columns for orders 23, 19, 26. The displayed coefficients and numerical branch coordinates below are reductions, not complex values.

| Eigenvalue of the class sum mod 1009 | Double-transposition values | Order-six value | Order-seven value |
|---|---|---|---|
| 485 | 255, 300, 814 | 778 | ∞ |
| 488 | 404, 785, 989 | 244 | ∞ |

For 485 the reduced plane equation is

    x^7 + 8x^5 + 451x^4 + 652x^3 + 198x² + 741x + 424
    + t(405x^4 + 490x³ + 667x² + 57x + 179)
    + t²(857x² + 921x + 467) − t³ = 0.

For 488 it is

    x^7 + 348x^5 + 936x^4 + 113x³ + 171x² + 368x + 856
    + t(900x^4 + 665x³ + 337x² + 986x + 466)
    + t²(173x² + 699x + 787) − t³ = 0.

**Separating ramification from apparent collisions.** The x-discriminant has degree 18. At infinity the seven conjugates of x have different leading coefficients because the pole orders 3 and 7 are coprime. The discriminant is a square by the G-action. At the order-six value its vanishing is at least four, and at each involution value it is at least two. The subresultants printed in the log give a square root with one double and seven simple finite zeros. At three of the simple zeros the fibre has two double roots. At the double zero it has multiplicities 3,2,2. The plane is smooth at all these ramification points by the derivative in t. At the remaining four simple zeros of the square root one pair of x-values coincides. The rank-one subresultant gives the unique coincident x as a residue in the algebra of those four values. Both partials vanish and the Hessian determinant is a unit there. These are four ordinary nodes over the algebraic closure.

These data can be used at a prime of a number field of definition. The matrices, eigencharts and orbit averages lift using the unit pivots and the central scalars act trivially on sextics. The genus, inertia and pole degrees in characteristic zero are the inputs above. A varying true branch value specializes to a discriminant zero with at least its required multiplicity, with the degree of the fibre gcd at least two for a double transposition. The leading coefficient at infinity is a unit. The unique multiplicity-four zero of the discriminant therefore receives the order-six value, exhausting its multiplicity. The three involution values specialize separately to the three points allowed by the first subresultant. The four remaining simple zeros of its square root lift separately and have unramified normalization. The unique plane collision at each is an ordinary node (two unramified sheets and discriminant order two). This establishes the marked reduction needed for the section-rank bound. It avoids assuming that arbitrary special-fibre sections lift.

## A rank test that sees every representation

Use the notation R₁,R₂,R₃,R₆,R₇ for reduced branch fibres on X and D∞ for a whole quotient fibre. Every honestly G-linearized bundle is represented by an invariant divisor

    D = lD∞ + m₁R₁ + m₂R₂ + m₃R₃ + aR₆ + bR₇,

where 0≤mᵢ<2, 0≤a<6, 0≤b<7. This follows from an invariant rational section and reduction of multiples of whole fibres on the rational base. The degree is 2520l + 1260Σmᵢ + 420a + 360b. A point over a finite extension of F gives such a class with sections by the signed-septic Abel and linearization argument. Equivalently an F-defined effective divisor gives a family in a fixed linear system on X. Constant invariant orbits descend to single closed points because M/F has full group G.

Let U be the seven-letter permutation module and put W = Sym²(Λ²U), of dimension 231. Each of the irreducibles occurs in W. In partition notation the restricted S₇ constituents indexed by (7),(61),(52),(43),(511),(4111),(421),(322) have A₇ inner products 2,3,4,1,2,2,2,1 respectively with W. The self-conjugate partition (4111) splits into the two tens, each with multiplicity one because the construction extends to S₇. The remaining constituents are irreducible and pairwise distinct. The code computes the power-sum character formula and averages over even cycle types. In particular the trivial representation occurs twice and the standard occurs three times.

Here are explicit necessary linear constraints on an invariant tensor in H⁰(X,O(D)) ⊗ W*. Their kernel dimension bounds the dimension of this invariant space from above. Since W contains all irreducibles, a zero kernel excludes every section.

**Functions on B.** Use seven functions hᵢ regular away from P whose pole orders are 0,3,4,5,6,8,9. These are distinct modulo seven. They exist by the genus-two gap sequence at the ordinary point P and form a basis over ℂ[t] of the functions regular away from P, by successively canceling the leading pole. For computation let N(t) be the monic quartic of node values. Choose h=u(x,t)/N(t), with x-degree at most six and maximum numerator weight 28+w for the desired pole w. At every node value the numerator must vanish at **every** distinct point of the plane fibre, including the five simple roots. Thus, modulo N(t), as a polynomial in x it is a multiple of F(x,t)/(x−x_node(t)) for the monic plane polynomial F(x,t). Imposing these 24 scalar conditions and setting the highest weight coefficient to one gives the polynomials used in the certificate. For w>0 the four-value condition matrix has full row rank 24 (also checked in code). For w=0 the numerator is N itself. These constructions lift with the same filtration. Distinct weights are ensured by using x-degree below seven.

Evaluate each hᵢ on the seven sheets over a generic t. The resulting vectors vᵢ give a basis of the permutation space over the splitting field: the seven functions form a basis of the separable degree-seven algebra over ℂ(t). The wedge-pair symmetric products indexed by I=((i,j),(k,l)), i<j, k<l and the two pairs unordered, give a basis of W. Evaluating an invariant W*-valued section on these 231 vectors gives rational base functions b_I(t). This map is injective. At a finite branch each hᵢ is regular and the section can have pole at most m<e upstairs. An invariant rational function with this bound is regular downstairs. Thus b_I is polynomial. Its degree is at most

    floor((wᵢ+wⱼ+wₖ+wₗ + 7l + b)/7).

Negative bounds mean the coefficient is zero.

**Branch constraints.** At a branch value c of inertia e, choose a basis of linear combinations of the hᵢ with integer weights v such that the evaluation on every sheet vanishes to order at least v in the uniformizer (t−c)^(1/e). Only 0≤v<e are used. For a root of multiplicity m of the plane fibre it suffices to vanish to order ceil(mv/e) in x on the fibre. This follows since x−x₀ has order e/m on each ramified sheet, and errors proportional to t−c have order e. At a simple root and positive v, vanishing in the fibre suffices. The program makes the adapted basis by divisibility by the corresponding products of square-free factors. It checks that the seven hᵢ evaluate to an invertible matrix in the whole possibly nonreduced fibre algebra. The local change can be made over the integral local number ring with the same pivot minors after labeling étale branch values. For a pair of wedge pairs in this basis with total weight V, the resulting linear combination of the polynomials b_I must vanish at c through all Taylor coefficients j with

    ej < V − m_c.

Each tensor coefficient is obtained from the two-by-two minors of the basis change followed by its symmetric square. These are necessary inequalities; an upper bound is enough for our conclusions. The integer calculation uses exact arithmetic in the residue field, not random sample values of a global determinant. Ranks can only increase on passage to characteristic zero because the tested frames, branches and bounded polynomial coefficient spaces lift. The printed nullities thus give rigorous upper bounds.

## Effective and moving degrees

The table gives all nonzero modular nullities through 900. Each tested degree has eight labelled choices of involution coefficients and unique remaining normalized coefficients for each. Both models give the same results. Every omitted class in this degree range has zero nullity.

| Degree | Class | Nullity bound | Consequence over ℂ |
|---:|---|---:|---|
| 360 | R₇ | 2 | unique divisor R₇ |
| 420 | R₆ | 2 | unique divisor R₆ |
| 720 | 2R₇ | 2 | unique divisor 2R₇ |
| 720 | −2D∞ + R₁+R₂+R₃ + 3R₆ + 2R₇ | 1 | moving sections unproved |
| 780 | R₆+R₇ | 2 | unique divisor R₆+R₇ |
| 840 | 2R₆ | 2 | unique divisor 2R₆ |
| 900 | −D∞ + 3R₆ + 6R₇ | 3 | exactly the standard six-dimensional section space |

For each effective invariant orbit sum in the table its canonical section already contributes two to the bound, exhausting it. The other possible degree-720 class differs from 2R₇ by an order-dividing-two bundle. A nonzero modular nullspace alone does not give characteristic-zero sections. In particular 480, 540, 600 and 660 have no effective classes, and the only classes at 780 and 840 have fixed reducible or multiple divisors.

At 900, invariant sections under a letter stabilizer A₆ are sections on B of the integral divisor Q+R+S−P. Indeed the three points above the order-six value have relative upstairs inertia 2,3,3; division and rounding down the coefficient 3 gives one at each. The coefficient at P is 6−7. The resulting divisor has degree two, hence has a nonzero section by Riemann–Roch. There is no G-invariant section: no sum of branch orbit sizes has degree 900. Frobenius reciprocity for the seven-letter permutation representation gives a standard summand, which consumes the entire bound three. The linear system has no fixed part: subtracting an invariant effective fixed part would leave a smaller positive effective class, and 900 cannot be written as a sum of two degrees of effective divisors over F using the table (the same degree alternatives apply to honestly linearized effective classes). A fixed part of degree 900 would instead leave section dimension one.

The degree-900 linear system descends to the signed twist by honest linearization, and its space of sections descends as a six-dimensional vector space. Concretely a nonzero stabilizer-invariant section has seven translates sᵢ, with their sole linear relation Σsᵢ=0. If rᵢ are the ordered input roots in M, the section Σrᵢsᵢ is invariant for the simultaneous Galois action, and is nonzero because the roots are distinct. Its zero divisor on the twist has degree 900. Every such divisor is a single reduced closed point, since it cannot split as a sum of smaller effective divisors over F. Its quotient parameter is nonconstant. A constant branch parameter has only points from the branch orbit; a constant unramified parameter has a single closed point of degree 2520.

One may also arrange disjointness. The universal hyperplane incidence for the descended basepoint-free system is a projective bundle over the geometrically integral twisted curve. Over the open parameter space of reduced transverse hyperplanes it is generically finite étale of degree 900. It remains integral over M. Consequently its generic point field composed with M has degree 900·2520 over the rational parameter field over F. The finitely generated field F of positive transcendence degree over ℂ is Hilbertian. Specialize a primitive element for this composite on the étale open by Hilbert irreducibility, preserving degree. The resulting degree-900 closed-point field is linearly disjoint from M. This is an existence argument for disjointness. It does not determine disjointness for the particular root-weighted section above.

The two possible minima for a nonconstant unramified match are therefore 720 and 900. The arithmetic still needed for Hilbert 13 is a selection by permitted two-input operations, or an obstruction covering such selections. The zero of the descended degree-900 section is a single prime divisor over F; this does not make adjoining its point a permitted call.

## Independent degree-180 check

There is also a shorter obstruction at 180 using the ordinary point P. The stabilizer H of a triple has order 72. Its sign character on the triple occurs in each ten, because the induced representation is the exterior cube of the seven-letter permutation module. For an H-sign section of O(D), over a branch consider an inertia cycle of length f on the 35 triples. Put h=e/f. At a representative point the zero order upstairs is congruent to m modulo h for positive sign of the return permutation, and to m+h/2 for negative sign. The minimal nonnegative residue r consumes r/h of the normalized degree n/72. For an involution the nontrivial stabilizers on these cycles are six negative and one positive of order two. At order six there are two negative of order two, two positive of order three and one positive of order six. At seven all are trivial. At n=180 the residual degrees for s=0,1,2,3 marked involutions are respectively −7,−5,−2,0. The only possible class is L=−2D∞+R₁+R₂+R₃+4R₇, with 2L equivalent to R₇. All zeros of a sign section are then forced.

Take the product of the sign sections for the 15 triples containing a fixed letter. This gives an A₆-invariant section up to a scalar character, necessarily trivial. At any involution point there is one vanishing triple, the set of three fixed letters. At an order-six point with generator (123)(45)(67), the six vanishing triples each consist of one of the two transposed pairs and one of the three remaining letters. Each such zero is simple. Square the product, divide by the canonical section of 15R₇, and descend to B. For each involution branch let Aᵢ denote the sum of its three unramified points and Dᵢ the sum of its two ramified points. The resulting principal divisor is

    ΣAᵢ + 2(Q+R+S) − 15P.

Indeed on the order-six fibre the letter in the 3-cycle belongs to two vanishing triples and a letter in a 2-cycle belongs to three. The relative upstairs indices on B are two and three respectively. Now Aᵢ+2Dᵢ ∼ 7P, 3Q+2R+2S ∼ 7P, and Riemann–Hurwitz gives K_B ∼ ΣDᵢ + 2Q+R+S − 8P. Substitution gives 4P ∼ 2K_B. Every bicanonical divisor on a genus-two curve is pulled back from a degree-two divisor of its hyperelliptic line. Thus 4P in this system would make P Weierstrass, contradicted by the function of pole order three. The inertia checkpoint proved that 180 requires a ten, giving a separate check on that case.

## Reproduction and sources

Run `python run.py` in the extracted archive with Python 3, NumPy and SymPy. It regenerates both quotient pencils, the character multiplicities and all 240 class tests (15 degrees × 8 labelled classes × 2 curves). The saved logs provide the expected output. The section tests include positive checks at the actual branch orbits and at degree 900. The calculation starts with the Billi–Wawak matrices in the local rank chart of the earlier edge certificate.

- Simone Billi and Tomasz Wawak, *Double EPW-sextics with actions of A₇ and irrational GM threefolds*, especially §2 and Table 2.1. https://smf.emath.fr/system/files/filepdf/Billi_Wawak.pdf
- The preceding Hilbert13-EPW-edge-curve, Hilbert13-EPW-matching-degree and Hilbert13-EPW-inertia notes supply the geometry of the main component, the signed linearization and index argument, and the geometric signature.
- For the Hilbertian property and specialization theorem, see Fried and Jarden, *Field Arithmetic*, chapters on Hilbertian fields, or Jarden, *Irreducible polynomials over rational function fields*. https://www.math.tau.ac.il/~jarden/Articles/paper44.pdf

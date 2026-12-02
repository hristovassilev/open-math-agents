# Fourth-order ramification at infinity for a unary preprocessing curve

Let B→ℙ¹ use the single input a, with all the other hypotheses and notation
of SpinParity.md. If the quartic trace-normalization surface has an odd-degree
point after both discriminants and base change by B, then each ramification
index above ∞ is divisible by four. In conjunction with the fourteen finite
branch conditions, this gives

    4 | d,      2g(B)−2 ≥ 23d/4.

In particular every degree-two auxiliary curve fails, including the genus-six
candidate meeting the finite-place tests. The minimum possible degree is four,
and the minimum possible genus is thirteen.

**The group at infinity.** Let g=(1234)(56). There is no fixed point on
the normalization surface S for the cyclic group it generates. In its
trivial character a vector has at most three distinct coordinates, which
the first three power sums exclude by Vandermonde. In the −1 character it
has shape (u,−u,u,−u,v,−v,0). The second moment forces v²=−2u² and
the fourth becomes 12u⁴. In the two remaining characters only the first
four entries occur, forming a geometric progression of ratio ±i; their
fourth power sum is 4u⁴.

On the ordered projective threefold X the point
x=(1,−1,1,−1,√(−2),−√(−2),0) is g-fixed. Its first three moments vanish
and its fourth moment is twelve, so e₄(x)=−3. It is smooth by the
Vandermonde Jacobian. The divisor x₇=0 is smooth and reduced there:
the first three Jacobian rows restricted to the first six columns still
have rank three by their distinct entries. Its affine/projective radial
direction has zero seventh coordinate, so smoothness persists after the
projective quotient. All other entries are nonzero.

**The octic remains étale and both orientations are fixed.** Using the same
half-spin orbit and the same basis conventions as SpinParityCheck.py,
take √(−2)=141 modulo 337. The ascending octic coefficients become

    92,318,36,167,60,124,83,209,138

and their binary discriminant is 180. On its two-dimensional line g is
represented projectively by the matrix with rows (162,262), (184,285);
its square has rows (312,175), (20,25) modulo 337. In particular the
action in characteristic zero has order four on the line, since its
square is nonscalar and g⁴=1 projectively. All orbits of an order-four
automorphism of ℙ¹ off its two eigenpoints have size four. Eight distinct
points therefore form two orbits of size four. Their permutation has
positive sign and both orientation choices are fixed.

**The scale and the local parameter.** Work in the chart in which the
first coordinate equals one, and let xᵢ now denote the local ordered
coordinates. The common scale enforcing product −1 is 1/t, where
t⁷=−∏xᵢ. The right-hand side vanishes simply on the smooth divisor
x₇=0. Thus the scale cover is smooth and has a unique point over the
marked x. At either oriented lift one has a=e₄(x)/t⁴. As e₄(x) is a
unit, take its formal fourth root and set τ=t/e₄(x)^(1/4). Then τ is a
smooth local parameter and a⁻¹=τ⁴. On restoring the projective chart
after applying g, t transforms into t divided by a coordinate whose
residue is −1. Thus g(τ)/τ has residue −1. This ratio is a fourth root
of unity because a is invariant, hence g(τ)=−τ exactly in the completion.

At a point of B above ∞ of ramification index e one may take a parameter
s such that a⁻¹=sᵉ. The group fixes s. The completed pullback has
sᵉ=τ⁴. Put h=gcd(e,4); its h branches are cut out by
s^(e/h)=ζ τ^(4/h), one for each h-th root of unity. If 4 does not divide
e then 4/h is even, so every branch is preserved by g. Each has a smooth
normalization at its closed point. Indeed its transverse coordinates are
unchanged and its coprime monomial curve has the one-parameter normalization
τ=u^(e/h), s=constant·u^(4/h). The unique marked normalization point of
any such branch is therefore g-fixed. The geometric integrality from
SpinParity.md ensures that these local lifts belong to the prescribed
generic base change. Going down to Symᵈ'(S) for any odd terminal degree
d' would give a fixed effective cycle of odd degree, impossible because
all g-orbits on S have size two or four. This proves the stated restriction
on every sheet above infinity.

Since all these indices are multiples of four, so is d. Their total
ramification contribution is at least 3d/4. The fourteen finite values
give a further 7d. Riemann–Hurwitz yields the inequality above.

**A surviving test case.** Let C=35⁷/20⁴, let
P(a)=(a⁷+C)(a⁷+C/2500), and choose a root α of P in ℂ. The connected
degree-four cyclic curve

    Z⁴ = (a−α) (P(a)/(a−α))²

has index four above α and above infinity, and index two above each of the
other thirteen marked finite values. Its ramification contribution is
3+3+13·2=32. Thus g=13, attaining the smallest possible degree and genus
permitted by these tests. At a finite marked point its local marked cover
is quadratic, or factors locally through that quadratic cover; SpinParity.md
explains the ordinary-node resolution. At the marked point over infinity
the four branches of s⁴=τ⁴ are paired by g. This candidate passes the
listed local tests. The separate [degree bound](small-degree.md) rules out a normalization directly over this degree-four field even after the quadratic octic sign (total degree at most eight over the signed septic). Those two tests together still leave open an additional odd-degree extension after this preparation.

The certificates regenerate with `python3 SpinInfinityCheck.py`. This is
a written result using exact modular calculations.

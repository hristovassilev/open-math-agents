# The signed middle-coefficient pencil has no proper pullback

Let $k=ℂ(a,c)$, let $D$ be its algebraic closure, and let $B/D$ be the sign curve for
the degree-seven map $b=-x^5-ax-c/x-1/x^2$. The marked point over infinity
is denoted by $O$. The genus is three. Its other seven Weierstrass points
form a transitive orbit over $k$, since the seven critical values have
Galois group $S_7$. In fact transitivity alone suffices below.

The argument and ramification enumeration in other-pencils.md reduce every
proper rational pullback for the signed splitting cover on $B$ to a map
$h:B\to\mathbb P^1$ of degree 18 or 21. In both cases three target branch
values are fixed after projective normalization, with local partitions
$(3,\ldots,3)$, $(3,\ldots,3)$, and respectively $(5,5,5,3)$ or
$(5,5,5,5,1)$. Precisely two further simple branch values must move
independently. Riemann–Hurwitz leaves at most two units, the family of
unmarked sign curves has moduli dimension two, and for a fixed branch locus
there are only finitely many marked covers of a given degree. This also
rules out both ramification units lying above a single moving branch value.
Repeating multiplicities larger than the prescribed minima leaves too few
moving values by the same count.

Here is a deformation obstruction that excludes both remaining signatures.
Consider the smooth family of $B$ over an open part of the $(a,c)$-plane.
At the generic point its Kodaira–Spencer image
$T\subset H^1(B,T_B)$ is a two-dimensional subspace defined over $k$.
Indeed the branch family has the full rank two already at $a=c=0$.
The finite critical points satisfy $5x^7=2$, their values are nonzero
multiples of $x^5$, and their two velocities are $-x,-1/x$. These are
independent modulo the affine motions spanned by $1,x^5$ on these seven
points. Labeling a finite set of branch points makes this the ordinary
differential of the moduli map on the smooth marked moduli stack. Its
generic rank is two in characteristic zero. Extending $k$ to a finite
field where $h$, its ramification points, and its branch values are
defined does not change this plane after scalar extension.

Over that field let $P,Q$ be the ramification points above the two
moving simple branch values. The two velocities of those values give
all possible base tangent directions. One way to see this is that the
Hurwitz map to ordered branch values for prescribed ramification is
locally finite étale away from collisions in characteristic zero (use
local lifting of the topological cover of the punctured sphere).
Alternatively the source moduli rank two forces the two branch parameters
to have rank two, since all the cover data over the branch field are
algebraic and separable. Varying the branch value at $P$ alone gives
a vector in the Schiffer line at $P$. For the local formula use
$w=z^2+t$. On the punctured disk the gluing cocycle for varying $t$ is
a nonzero multiple of $z^{-1}\partial_z$. Under Serre duality its
pairing with $f(z)(dz)^2$ is a nonzero multiple of $f(0)$, by taking
the residue. The other points over that same target value are unramified
and contribute no cocycle. The same applies to $Q$. Thus the two
Schiffer lines $s_P,s_Q$ span $T_D$.

Write $y^2=p(b)$ with $p$ the separable degree-seven branch polynomial.
The hyperelliptic involution acts on the entire family, so its tangent
plane is invariant pointwise. The anti-invariant quadratic differential
$(db)^2/y$ therefore annihilates $T$. It has a simple zero exactly
at the eight Weierstrass points. At a finite branch point use
$b-b_0=z^2$. At infinity use $b=z^{-2}$ and the pole order seven of
$y$. The Schiffer pairing consequently forces both $P,Q$ to be
Weierstrass points.

For distinct Weierstrass points the Schiffer lines are distinct, and
any three of them are linearly independent. In the invariant quadratic
differentials $b^j(db/y)^2$ for $0\leq j\leq4$, their evaluations
up to a common scalar at each point are
$(1,b,b^2,b^3,b^4)$, or $(0,0,0,0,1)$ at infinity. The claim follows
from the Vandermonde determinant, also with infinity included.
Thus $T_D$ contains exactly two of these eight lines and *determines*
the unordered pair ${P,Q}$ without reference to the chosen cover.
Since $T$ is defined over $k$, this pair must be Galois-stable.
The eight points have orbit sizes one and seven, contradicting the
existence of a stable subset of size two.

It follows that the signed splitting cover on this pencil cannot be
a connected pullback along any proper map from $B$ to a smooth curve.
The positive-genus cases and the consequence for calls with one
coefficient-constant input follow as in signed-pencil.md. In particular,
all three original coefficient pencils now have this property. The
conclusion permits arbitrary algebraic functions of the *two fixed
coefficients* before taking the discriminant and an independent batch
where each call has one such constant input. It does not constrain all
nested algebraic calls with two varying inputs.

An independent check uses only the explicit branch velocities once the
Schiffer lines have been identified. At $a=c=0$ the finite branch values
$β$ are nonzero multiples of $x^5$, with $x^7=2/5$. Infinitesimal
movements of the two coefficient directions are thus multiples of $β^3$
and $β^4$. A Schiffer line at a Weierstrass point corresponds to moving
only its branch value in the double cover, by the same local-coordinate
calculation. If that one value is finite, a projective correction fixing
infinity is affine. A polynomial in the span of $1,β,β^3,β^4$ could then
vanish at the other six finite branch values only by vanishing identically.
If the moving point is infinity, allow the further monomial $β^2$ for the
general infinitesimal projective correction. Vanishing at all seven finite
values still forces every coefficient to vanish. Thus the tangent plane
of this fiber contains no Weierstrass Schiffer line at all. This persists
on a nonempty open set. Where the rank is two and the curves are smooth,
incidence of one of the finitely many Weierstrass lines with the tangent
planes is closed, since the relative Weierstrass scheme is finite.
This gives a second contradiction.

A reference for the local Schiffer variation and its relation to the
bicanonical curve is E. Arbarello, *Moduli Spaces of Curves: Five Lectures*
(IMPA, 2007), in its section on Schiffer variations.
https://library.impa.br/cbm/26CBM/26CBM_10.pdf

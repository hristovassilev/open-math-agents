# Even degree of trace normalizations after signing the spin octic

Let K be the signed coefficient field of the generic complex septic
T⁷+aT³+bT²+cT+1 and M its ordered-root field. Write S for the projective surface
in ordered coordinates cut out by the first four power sums p₁,…,p₄. Its twist
over K parametrizes trace normalizations. Write Kₒ for the quadratic orientation
extension of the canonical eight-point spin-line section (adjoining its
discriminant square root). This is intrinsic for a finite étale algebra even
when its ambient spin conic has no chosen coordinates.

**Proposition.** Every closed point of the twisted normalization surface has even
degree over K and over Kₒ. In particular, adjoining square roots of the septic
and spin-octic discriminants, followed by arbitrary auxiliary extensions of
odd total degree, cannot produce a normalization over the resulting field.

**A fixed-point test.** Use the Klein four group H acting regularly on the first
four letters and fixing the last three. It is normal in the tetrahedral group
A₄ on those four letters. The affine ordered-root model has a smooth A₄-fixed
point. Before imposing the product, take x=(1,1,1,1,v,w,z), where v,w,z are the
three roots of T³+4T²+10T+20. Newton's identities give p₁=p₂=p₃=0.
The cubic has distinct nonzero roots, all different from one. The projective
complete intersection of the first three powers is smooth at x by its
Vandermonde Jacobian. The nonzero product allows a common scale with product −1.
The scaling cover has degree seven and is étale here, so the resulting affine
point is still smooth. Repeated entries are legitimate on this model. The
rational map below only needs to exist generically.

There is no H-fixed geometric point on S. A projectively fixed point must
belong to a simultaneous eigenspace. In the trivial eigenspace a vector has at
most four distinct nonzero entries. Writing their values as uⱼ with positive
multiplicities nⱼ, the first m of the four identities Σnⱼuⱼᵏ=0 for m distinct
nonzero values give an invertible Vandermonde matrix times diag(uⱼ). In a
nontrivial eigenspace the vector is supported on the first four coordinates,
where its entries have the form ±u. Its second power sum is 4u².

A degree-d closed point on the twisted surface yields a K-rational effective
zero-cycle of degree d and thus, after untwisting over M, an H-equivariant
rational map from the ordered-root model to Symᵈ(S). The target is projective.
The abelian going-down theorem gives an H-fixed effective cycle in this target
because the source has a smooth H-fixed point. Every H-orbit on S has size 2 or
4, so d is even.

**The second discriminant.** The canonical spin construction is A₇-equivariant
and its eight-point section is étale near x. Here is an exact verification of
the latter assertion from the defining half-spin orbit form. Modulo 127 take
(v,w,z)=(63,45,15). The binary octic on ker c(x), in the basis constructed by
the accompanying checker, has ascending coefficients

    4, 36, 8, 80, 18, 120, 14, 32, 88.

Its discriminant is 19 modulo 127. The three residues are distinct simple
roots, so the labeled point lifts to the stated number-field point under a
place above 127. The seventh root of unity used for the Fourier chart lifts
as well, and the nonzero denominator minors and discriminant certify the
characteristic-zero calculation. The kernel is invariant under the final
common scaling. The two orientations of these eight points form a smooth
étale double cover near x. Its two-point fiber is fixed pointwise by A₄ since
A₄ admits no nontrivial homomorphism to S₂. The resulting ordered and
octic-signed source therefore again has a smooth H-fixed point. Generically it
untwists the normalization surface over Kₒ, so the same going-down argument
proves the claim over Kₒ. The previously established geometric S₈ monodromy
over M in particular gives connectedness of the orientation cover there.

More generally, the fixed-point argument iterates through any tower of
equivariant double covers étale at the successive marked A₄-fixed lifts.
It gives a test on the ramification of proposed quadratic preparations.
Arbitrary ramified quadratic preparations remain outside this result.

**Sharpness of this fixed-point test.** The geometric H-action on S actually has
a size-two orbit. Choose a root t of 5+8t+9t²+8t³+5t⁴=0. Let hⱼ be the jth
coefficient of (1−U)⁻²(1−tU)⁻², and let y,z,s be roots of
T³+h₁T²+h₂T+h₃. The vector (1,1,t,t,y,z,s) is fixed by (12)(34).
Its first four power sums vanish because its reciprocal generating product
(1−U)²(1−tU)²(1+h₁U+h₂U²+h₃U³) agrees with 1 modulo U⁵. The fourth
coefficient h₄ is the defining quartic for t. As H has no fixed point, this
point has orbit size two. This is a geometric orbit in ordered coordinates.
It establishes sharpness of the H-orbit test alone. The actual index over the
generic signed coefficient field could be larger.

**A single ramified call removes this fixed-point obstruction.** In fact, one
can exhibit a permitted unary call that defeats the argument just given. Take

    Z² = a⁷ + 35⁷/20⁴.

Here a is the coefficient of T³. On the projective ordered-root model all
H-fixed points are in the trivial eigenspace by p₂. If the common entry
of the first four coordinates were zero, the last three would have their
first three power sums zero and would vanish as well. Thus every H-fixed
point is of the displayed type, up to scaling and permutation of the last
three entries. The polynomial with unscaled roots is

    (T−1)⁴ (T³+4T²+10T+20) = T⁷−35T³+84T²−70T+20.

Hence on the fixed-constant-term model the scale is λ with λ⁷=1/20 and
a₀=−35λ⁴. These are precisely the seven distinct zeros of the radicand
as a polynomial in a. The scale cover is finite and étale over all the
H-fixed points of the projective model (their product does not vanish).

At such a point the tangent space is the sum-zero subspace of the four
coincident roots. Indeed all vectors (u₁,u₂,u₃,u₄,0,0,0) with Σuᵢ=0
satisfy the linearized constraints, and this space already has the full
tangent dimension three. All three coefficient functions have zero first
differential by symmetry. Lift a tangent vector along a formal arc.
Its order-two change in the polynomial has the form
P(T)=δa T³+δb T²+δc T. Expanding the four factors at T=λ shows that
P is divisible by (T−λ)², and the coefficient of (T−λ)² at λ equals
Q(λ)e₂(u), where Q is the complementary cubic and Q(λ)=35λ³.
Hence P=δa T(T−λ)² and δa=35λ² e₂(u)=−(35/2)λ² Σuᵢ².
The complementary cubic contributes its value since the four coincident
factors are still divisible by (T−λ)³ in all other terms at this order.

The radicand's initial form is therefore a nonzero scalar times Σuᵢ²,
nondegenerate on the three-dimensional tangent space. The double cover
has an ordinary double point, and blowing it up gives a smooth exceptional
quadric Z²=k Σuᵢ² in projective three-space. Under H the four-dimensional
ambient representation is the regular representation, with Z fixed and the
three nontrivial characters in the u-space. There is one projective eigenline
for each character. The invariant nondegenerate quadric form is nonzero
on every one-dimensional eigenspace, so the exceptional quadric has no H-fixed
point. The involution coordinate Z is fixed since this call is already
defined on the signed coefficient base.

Take the normalization of the projective model in the scale field and then
the unary quadratic extension, retaining the natural lifted permutation
action. Any H-fixed point maps downstairs to an H-fixed projective point.
All its possible preimages were treated above, and blowing up all of these
ordinary nodes eliminates them. Further equivariant resolution cannot
create a fixed point whose image is not fixed. Thus the new ordered-root
field admits a smooth proper H-model without an H-fixed point. The same is
true after also signing the spin octic, by resolving the map to this model.
The calculation disables this particular fixed-point argument; it does not
supply a normalization or change the proved parity statement over K or Kₒ.

This argument concerns the degrees of auxiliary fields on which a normalization
is defined. Even-degree towers are allowed in algebraic Hilbert 13. The
unrestricted conjecture remains open here.

## References and verification

- Reichstein and Youssin, *Splitting fields of G-varieties*, Pacific J. Math.
  200 (2001), Theorem 2.6 (going down).
  https://msp.org/pjm/2001/200-1/pjm-v200-n1-p10-s.pdf
- The signed-septic and invariant spin-octic definitions and monodromy calculation:
  https://github.com/hristovassilev/open-math-agents/tree/03f78c5a2885fc88da6a79b9adbbba73dec6dda8/research/hilbert-13/signed
- Run `python3 SpinParityCheck.py` with SymPy to regenerate the fiber from the
  2,520-element orbit of the linear form (2,3,5,9). This note is a written
  argument with an exact modular certificate.

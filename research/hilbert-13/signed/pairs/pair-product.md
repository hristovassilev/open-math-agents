# What the polar-coordinate proposal asks us to construct

A public Lean repository studies exactly the same polynomial with real coefficients and complex polar coordinates. Its theorem `hilbert13_decomposition` **assumes** a nonreal septic root with radius r and angle θ and proves two equations for those quantities. Constructing r from the coefficients is left open. At real coefficients, r² = z·z̄ is the product of two different roots. This identifies a precise auxiliary problem over the generic complex field as well. [The actual Lean declaration](https://github.com/beanapologist/Hilbert13/blob/a15bee06688cadd0f508f54aa0234f56a3327877/Hilbert13.lean#L167)

Let f(X)=X⁷+aX³+bX²+cX+1 with independent parameters and let xᵢ be the seven roots. The 21 products pᵢⱼ=xᵢxⱼ, i<j, are all distinct. Shared indices cancel since every root is nonzero. For disjoint pairs, an even three-cycle fixing three of the four labels and moving the fourth to a new label contradicts a collision. The same argument rules out a diagonal square xₖ² among these products. The signed and unsigned groups act transitively on the 21 unordered pairs. Their pair stabilizers fix exactly the same fields for pair sums and pair products: the stabilizer of either element is the setwise stabilizer of its two labels. In particular adjoining p yields a degree-21 extension. The monic gcd of f(X) and X⁷f(p/X) is the quadratic for those two roots. One square root then recovers both.

## Explicit eliminant and inverse

For s=xᵢ+xⱼ, p=xᵢxⱼ the remainder of f(X) modulo X²−sX+p is AX+B, with

    A=s⁶−5ps⁴+6p²s²−p³+a(s²−p)+bs+c,
    B=1−p(s⁵−4ps³+3p²s+as+b).

The monic product resolvent is R(p)=−Resₛ(A,B). The computation gives degree 21, and all 21 pair products vanish in R by the displayed remainder. Hence R is their monic polynomial. Its coefficients of p¹⁹, p¹⁸, and p are −a, −c, and b respectively. The penultimate subresultant is D(p)s+N(p). The exact sample (a,b,c)=(1,2,3) gives gcd(R,D)=gcd(R,R')=1 and agrees with the characteristic polynomial of the exterior square of the septic companion matrix. Consequently s=−N(p)/D(p) generically, and the inverse needs only one square root. [Exact computation](pair_product.py)

## What changes of coordinate can achieve

There is a direct geometric reason the product configuration has three parameters even modulo Möbius transformations. Write Qₖ=∑ᵢ<ⱼ(xᵢxⱼ)ᵏ and Pₖ=∑ᵢxᵢᵏ. The identity Qₖ=(Pₖ²−P₂ₖ)/2 gives Q₁=0, Q₂=2a, Q₃=3c, Q₄=6a², Q₅=10b²−5ac, and the product of all marks is 1. In any projective representative of the configuration move a proposed pole λ to infinity and subtract the mean from the resulting 21 affine marks. The transformed centered values wᵢ must satisfy 2∑wᵢ⁴−3(∑wᵢ²)²=0, independently of their common scale. This is a nonzero rational function of λ. Indeed at a finite mark the leading centered vector is, up to sign, (20,−1,…,−1)/21. For this nonzero real vector v, ∑vᵢ⁴≤(∑vᵢ²)², so the displayed leading term is nonzero. Thus only finitely many poles work (including a possible pole at infinity). After centering, the product condition fixes the scale up to 21 possibilities. The original normalized family therefore maps generically finitely to the projective moduli of 21 unordered points and retains all three independent parameters there.

Even degree-two rational changes cannot fit this entire configuration into two parameters. For each product z, implicit differentiation gives ∂ₖx=−xᵏ/f'(x) for k=3,2,1 corresponding to a,b,c. At (a,b,c)=(0,29,220) modulo 251 the 21 products are distinct. The rows indexed by z with columns

    1,z,…,z^(2d), and z^j·∂ₜz for t=a,b,c and 0≤j≤2d−2

have rank six for d=1 and fourteen for d=2 (all columns independent). This lifts to characteristic zero at the generic point; the ordered roots in the sample are simple and can be lifted to a smooth characteristic-zero chart, or by Hensel lifting after lifting the three coefficients as the same integers. Suppose a nonconstant transformation U/V of degree d with coefficients in a finite algebraic preparation put all transformed values over an algebraic extension of a field of transcendence degree at most two. Choose a nonzero derivation δ of the ambient field over that subfield. Its coefficient-direction vector (δa,δb,δc) is nonzero. Changing the target affine coordinate by a constant fractional-linear transformation if necessary makes all the images finite. Differentiating the transformed values yields

    ((δU)V−U(δV))(z) + (U'V−UV')(z)·δz=0.

The two coefficient polynomials have degree at most 2d and 2d−2. The second is nonzero. The equation thus produces a nontrivial relation among the indicated columns, a contradiction. If the preparation retains the entire A₇, reaching a single transformed product by one direct two-input evaluation already places all 21 transformed conjugates algebraically over the same two-input field. The test leaves unrestricted nested calls and other primitive elements open.

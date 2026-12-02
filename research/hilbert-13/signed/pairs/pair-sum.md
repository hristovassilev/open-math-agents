# A pair sum and one square root for Hilbert’s reduced septic

Let f(X)=X⁷+aX³+bX²+cX+1 over K=ℂ(a,b,c), with a,b,c independent. For two distinct roots write s for their sum and t for their product. These values give a quadratic factor X²−sX+t. Conversely any such factor gives both its roots after adjoining √(s²−4t).

## A univariate equation and a rational inverse

Polynomial division gives remainder −U X−V, where

    U = t³−6s²t²+(5s⁴+a)t−s⁶−as²−bs−c
    V = 3st³−4s³t²+(s⁵+as+b)t−1.

Form the resultant R(s)=Res_t(U,V). It has degree 21 in s, with leading coefficient −1. The linear subresultant in t is A(s)t+B(s), where

    A = −42s¹⁰+42as⁶+14bs⁵−42cs⁴+14s³+4a²s²−4abs+b²
    B = 14s¹²+8as⁸+17bs⁷+14cs⁶−70s⁵−6a²s⁴−3abs³
        +(3b²−6ac)s²+(2a+3bc)s−b.

Specializing a=b=c=0 gives R=−s²¹+57s¹⁴+289s⁷−1 and A=14s³(1−3s⁷). The Euclidean algorithm gives gcd(R,R′)=gcd(R,A)=1 at this specialization. Because R has constant leading coefficient, the corresponding two resultants are nonzero over K as well. The code in pair_resolvent.py computes and checks all these statements using integer polynomial arithmetic.

Thus the generic R has 21 distinct roots. For each, U and V have a common finite root t since U is monic. The linear subresultant gives t=−B(s)/A(s). Polynomial division then proves X²−sX+t divides f. The septic is separable (already f=X⁷+1 is separable), so this quadratic has two distinct roots. This identifies the 21 roots of R with the 21 unordered pairs of septic roots and gives the reconstruction

    x, y = (s ± √(s²+4B(s)/A(s)))/2.

A construction of any root of this single degree-21 equation by allowed two-input calls would therefore yield two original roots after just one square root. The remaining problem is to construct s. The coupling among the independent coefficients a,b,c still prevents treating the displayed resultant itself as a two-input call.

## The field-theoretic result verified in Lean

Reaching any proper factorization of the septic over an intermediate field E suffices to recover an original root in one further two-input call. At least one factor has degree at most three. Every cubic aX³+bX²+cX+d can be changed to a depressed cubic by z=3ax+b, leaving two coefficients. Lower-degree factors can be multiplied by a suitable power of X before the same calculation, while retaining their original root.

If s is a known sum of roots x,y, the degree-at-most-six polynomial f(X)+f(s−X) over E vanishes at x. It is nonzero because its coefficient of X⁶ is 7s, and if s=0 its constant coefficient is 2. An irreducible f over E could not share this root with a nonzero lower-degree polynomial. This proves the one-call implication even without constructing the explicit subresultant or assuming the two roots are distinct. The rational reconstruction with a single square root above is established by the written argument and accompanying exact computation.

## Any dependence of one distinct root on another suffices

More generally, suppose two distinct roots satisfy y ∈ E(x), where E is any reached field. If f is irreducible over E, the two degree-seven fields E(x) and E(y) coincide. The E-isomorphism sending x to y is therefore a nontrivial automorphism of E(x). By Artin’s fixed-field theorem the size of the automorphism group divides seven. It must be seven, so E(x)/E is cyclic Galois of degree seven. Since E contains ℂ and hence all seventh roots of unity, Kummer theory gives E(x)=E(α) with α⁷ ∈ E. One one-input call then recovers x. If f is reducible, the small-factor argument above produces a septic root with at most one two-input call.

This gives a second necessary condition for Hilbert’s conjectured obstruction. Over every permitted tower, the septic would have to stay irreducible and each root field would have to contain exactly one of the seven roots. A successful preparation that violates either condition suffices.

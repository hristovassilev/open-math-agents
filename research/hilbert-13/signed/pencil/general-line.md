# Signed septic on the geometric generic affine line

Let $k=ℂ(s,t,u,v)$ with four independent parameters and $D$ its algebraic closure.
On the affine line $(a,b,c)=(z,sz+u,tz+v)$ consider
$f=X^7+aX^3+bX^2+cX+1$. Let $B$ be the smooth curve over $D$ obtained from
the $z$-line by adjoining the discriminant square root. Let $X\to B$ be the
splitting cover. It admits no connected pullback from a smooth curve along
a map $B\to C$ of degree greater than one. This concerns the geometric
generic line in the coefficient space. For suitable fixed numerical
slopes there is a separate two-dimensional argument.

The root map is $z=-N/Q$ with $N=x^7+ux^2+vx+1$ and $Q=x^3+sx^2+tx$.
The numerator $H=N'Q-NQ'$ has degree nine. At $s=t=1,u=v=0$, the
resultant of $H$ and $N+zQ$ in $x$ has degree nine and is squarefree.
Therefore the generic map has nine simple and distinct finite branch
values. The pole orders are $(4,1,1,1)$. The finite branch inertia consists
of transpositions. These generate the transitive monodromy (the inertia
at infinity is their product inverse). The group is $S_7$.

The nine finite branch values have group $S_9$ over $k$. Indeed the
distinct critical points and their critical values correspond bijectively
and equivariantly. Specialize $s=t=1,u=0$ while varying $v$. The critical
equation is
$$ (2x^3+x^2)v=4x^9+5x^8+6x^7-3x^2-2x-1. $$
The two sides define a rational function of degree nine, and the
discriminant in $x$ is a squarefree degree-ten polynomial in $v$. Hence
all finite branch local monodromies are transpositions. They generate
the entire transitive group, proving $S_9$ for this subfamily and for the
total family. Over $D$, Zarhin's characteristic-zero theorem on
odd-degree hyperelliptic Jacobians with full symmetric Galois group gives
$\operatorname{End}(\operatorname{Jac}(B))=ℤ$. In particular the
genus-four $B$ has no positive-genus quotients of genus less than four.
Higher genus is impossible and equal genus forces an isomorphism.

The unmarked branch configuration, and hence $B$, has four-dimensional
moduli. Use coordinates for the nine finite values and mark infinity.
At a critical point velocities are partial derivatives with $x$ held
constant. The affine projective velocities and the four parameter
velocities, evaluated at those points and multiplied by $Q^2$, are,
up to signs, $Q^2,NQ,x^2Q,xQ,Nx^2,Nx$. Reduce these six polynomials
modulo $H$. At $s=t=1,u=v=0$, their coefficient minor in degrees zero
through five equals $-7/16$. Thus their rank is six.

The sign curve has ten branch points on the $z$-line, including infinity.
The $A_7$-Galois cover $X\to B$ has a single inertia group, of order two,
whose generator is a double transposition. Its genus is $8191$.
The signed degree-seven root curve $V=X/A_6$ is hyperelliptic of genus
23. Indeed, on the $x$-line its sign cover branches in the five
unramified preimages of each of the nine finite branch values, and in
three simple poles over infinity. There are 48 points in total.

Now suppose $X\to B$ is pulled back from $Y\to C$ along a map of degree
$m>1$. The target $C$ is rational by the Jacobian argument. Set $Z=Y/A_6$.
The arguments from signed-pencil.md show that a generator of $D(C)$
cannot belong to $D(z)$ (otherwise an $A_7$-extension and a quadratic
extension would give an $S_7$ quotient on their compositum). As a result
Castelnuovo–Severi applied first to $B$, and then to $V$, gives
$m\geq5$ and $23\leq m g(Z)+m-1$. For the latter use
$D(x)\cap D(B)=D(z)$. Since $A_7$ cannot act faithfully on a curve of
genus zero or one, $Y$ has genus at least two. Hurwitz's bound yields
$g(Y)-1\geq 2520/84=30$, hence $m\leq8190/30=273$.

A single target branch of order $e_0\in\{2,4,6\}$ leaves the surviving
double transposition after normalized pullback. All its preimages except
one have local degrees divisible by $e_0$; the exceptional preimage
has degree $e_0/2$ modulo $e_0$. In particular $m$ is congruent to
$e_0/2$ modulo $e_0$. Each ordinary branch has order $e_i$ dividing $m$.
Write $i_i$ for the index in the seven-letter action of the inertia
generator. The possibilities $(e,i)$ are
$(2,2),(3,2),(3,4),(4,4),(5,4),(6,4),(7,6)$. For $k'$ ordinary
branches the necessary Riemann–Hurwitz and moduli bounds are
$$
0<m\big[-2+(1-1/e_0)+\sum_{i=1}^{k'}(1-1/e_i)\big]\leq13/2,
\qquad 2g(Z)=i_0+\sum_{i=1}^{k'}i_i-12.
$$
Above the fixed target branches the minimum ramification spent by
$B\to C$ is
$$m-\lfloor m/e_0\rfloor-1+\sum (m-m/e_i).$$
Subtract this minimum from $2m+6$ to obtain the upper bound $d$ for
freely moving branch values outside the prescribed set. Necessarily
$d\geq0$ and $d+k'-2\geq4$ since with fixed branch data there
are finitely many covers. The first inequality for the orbifold area
above and $m\geq5$ imply $k'\leq5$, so the script's longer loop suffices.

The three surviving rows have $(m,e_0)=(63,2),(105,2),(30,4)$. The
first two have ordinary ramification types $(3,3,1)$ and $(7)$. The last
has two ordinary types $(3,3,1)$. In the first case fix the double
3-cycle, take the second generator to be a double transposition,
and demand that their product be a 7-cycle. All 36 possible pairs
generate order 168. In the last case fix the same double 3-cycle, take a
second double 3-cycle, and demand their product have type $(4,2,1)$.
All 72 possible pairs again generate order 168. Neither triangle can
supply an $A_7$-Galois cover. This finishes the proof.

The executable checks of the discriminants, minor, finite ramification
bounds, and subgroup orders are in general-line.py. The geometric
consequence for one constant input follows from signed-pencil.md with
the present constant field and moduli dimension four. Arbitrary nested
calls using the outputs of earlier covers are outside this argument.

Reference for the Jacobian theorem: Yu. Zarhin, *Hyperelliptic Jacobians
without complex multiplication*, Math. Res. Lett. 7 (2000), 123–132.
https://arxiv.org/abs/math/9909052

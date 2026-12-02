# All directions with a fixed and the two other coefficients varying

Fix any complex number $s\ne0$. On
$(a,b,c)=(u,z,sz+v)$ the root map is $z=-N/Q$, where
$N=x^7+ux^3+vx+1$ and $Q=x^2+sx$. The base consists of the two
independent parameters $(u,v)$. Over the algebraic closure of $ℂ(u,v)$,
the sign curve $B$ allows no connected pullback of its $A_7$ splitting
cover along any proper map of curves.

The finite poles are at zero and $-s$. The remaining pole at infinity
has order five. The derivative numerator
$H=N'Q-NQ'=H_0+uU+vV$ has
$H_0=5x^8+6sx^7-2x-s$, $U=x^3(x+2s)$, $V=-x^2$.
These define a basepoint-free plane morphism $[H_0:U:V]$ of degree eight
on the source line (zero and infinity are the only candidates for a
basepoint and $H_0$ does not vanish in either projective fiber).
It is birational: $U/V=-x(x+2s)$ has degree two with involution
$x\mapsto-2s-x$, but $H_0/V$ has a pole at $0$ and no pole at $-2s$.
The plane curve is irreducible and nonlinear. The monodromy of its
generic hyperplane section of degree eight in characteristic zero is
$S_8$. One standard short argument uses the irreducibility of ordered
pairs of distinct smooth points joined by a line (the line is unique),
which gives two-transitivity, and an ordinary tangent to a general
smooth point, which contributes a transposition. Such a tangent exists
by characteristic-zero biduality and generic separability of the Gauss
map. Consequently the eight critical points are distinct and have group
$S_8$ over $ℂ(u,v)$.

Their critical values are also distinct. Across the whole three-dimensional
coefficient space, the locus of septics with a multiple root is an
irreducible surface. Indeed, for each possible nonzero repeated root the
equations $f=f'=0$ are two independent affine coefficient conditions.
Incidence is an affine line bundle over the nonzero root line and the
projection is finite. The sublocus of triples or two double roots is
proper: at $a=b=0$ the rational map $c=-x^6-1/x$ has seven simple
distinct finite branch values. Thus the bad locus has dimension at most
one, and its projection to the $(u,v)$-plane cannot be dominant. Common
roots of $N$ and $Q$ are absent at a generic intercept. The generic
line therefore has eight distinct finite branch values. These are
permuted just as the critical points.

The same eight values are the Weierstrass branch points of the sign
curve $B$ of genus three, since the pole permutation $(5,1,1)$ is even.
Zarhin's theorem for an $S_8$ branch polynomial gives
$\operatorname{End}(\operatorname{Jac}(B))=ℤ$. The two points of $B$
above infinity both have residual inertia of order five. The signed
root curve $V=X/A_6$ has genus 19: its hyperelliptic projection to
the $x$-line has forty branch points, five above each of the eight
finite base branches. The group of the unsquared septic is $S_7$
by the simple finite transpositions generating its transitive group.

The moduli rank of $B$ equals two for every fixed $s\ne0$.
Include the three projective infinitesimal changes of branch coordinate
and the two intercept velocities. After multiplying by $Q^2$ this
gives the five evaluations of $Q^2,NQ,N^2,x^3Q,xQ$. Reducing modulo $H$
at $u=v=0$, the minors on monomials of degrees $(0,1,2,3,4)$ and
$(0,2,3,4,5)$ are respectively
$$-28s^4(1944s^7+3125)/78125,\qquad -7(8526s^7+15625)/78125.$$
They have no common zero. Even if some critical values collide at the
specific origin, this polynomial rank certificate applies to the
generic smooth fiber at that fixed $s$.

For a proper curve pullback the target $C$ must be rational by
simplicity of the Jacobian. As in signed-pencil.md, the associated
coordinate cannot lie in $D(z)$ for $D=\overline{ℂ(u,v)}$.
Castelnuovo–Severi gives $m\geq4$ and $19\leq m g(Z)+m-1$ with $Z$
the target root curve. The source $A_7$-Galois cover has orbifold area
$4+2(1-1/5)=28/5$, hence $m\leq235$ by the Hurwitz bound.

The two surviving source branches of order five must arise from
target branches of order exactly five. Allow their images to be the
same or distinct. Write $j$ for the number of such target branches and
let $(e_i,I_i)$ be the orders and degree-seven indices of the $k$
others. Each $e_i$ divides $m$. For $j=2$ also $5\nmid m$. The numerical
constraints are
$$0<m[-2+4j/5+\sum(1-1/e_i)]\leq28/5,\qquad
2g(Z)=4j+\sum I_i-12.$$
The minimum ramification cost over the exceptional target values is at
least $m-\lfloor(m-2)/5\rfloor-2$ when $j=1$, since all but two points
have local degree divisible by five. For $j=2$ the bound is
$2(m-\lfloor m/5\rfloor-1)$. Subtract this and $\sum(m-m/e_i)$
from $2m+4$ to get the upper bound $d$ on freely moving values.
Necessarily $d\geq0$ and $d+k+j-3\geq2$. The orbifold inequality
forces $k\leq5$ when $j=1$ and $k\leq3$ when $j=2$.

The checked script degree-five-poles.py leaves only $j=1$ and four
possible degrees. Degree 7 requires ordinary orders $(7,7)$, while
degrees 21, 24 and 27 require two double 3-cycles. In every case the
triangle target is fixed and exactly two free simple branch values
must vary independently to realize moduli rank two. The argument in
b-pencil-closure.md now forces two distinguished Weierstrass points
determined by the Kodaira–Spencer plane. The same evaluation proof
works for the even degree model: after extending scalars one may send
any Weierstrass branch to infinity to compute the canonical Schiffer
lines, which do not depend on the coordinate. Galois acts transitively
on all eight points, so it cannot preserve a pair. This excludes every
remaining case. The coordinate endpoints of this family were handled
in the three coordinate pencil arguments.

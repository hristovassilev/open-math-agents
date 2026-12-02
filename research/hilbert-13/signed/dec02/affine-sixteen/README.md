# A sixteen-point test for the generic septic

For the generic septic $f=X^7+aX^3+bX^2+cX+1$, let $F$ be the field of coefficients over $\mathbb C$ with the discriminant square root adjoined, and let $M$ be its splitting field. We use the geometric group $\operatorname{Gal}(M/F)=A_7$ from the preceding septic work. The initial discriminant square root costs one allowed call.

There is a degree-16 equation over $F$ with the following properties. Adjoining any single root leaves the group of the original septic equal to $A_7$. An unordered pair of distinct roots determines a Fano plane on the seven labels. Over $M$, a field where the original septic is already split, constructing one of the sixteen roots takes exactly two algebraic calls of at most two inputs, even with rational operations for free. The method for obtaining an initial point by allowed calls over $F$ remains unknown.

## Construction

Take the fifteen Fano planes $P$ on the seven labeled roots in one orbit under the even permutations. For each such plane use its classical line sum $t_P=\sum_{\{i,j,k\}\in P}x_ix_jx_k$. For each plane in the other signed orbit, form a binary row supported on the positive planes with which it shares no lines. The fifteen rows and zero form a four-dimensional space $W$. The fifteen columns, as characters on $W$, give all the nonzero elements of $V=W^*$. The script affine.py checks these statements from the seven lines defined by binary addition. The signed group acts faithfully and transitively on the nonzero elements of each space.

Put $q(T)=(T-12)(T-100)(T-32)$ and choose $e_P^2=q(t_P)$. For $w\in W$, set $R_w=\prod_{w_P=1}e_P$. The sixteen quantities and their polynomial are
$$
z_\chi=\sum_{w\in W\setminus\{0\}}(-1)^{\chi(w)}R_w,\qquad
G(Z)=\prod_{\chi\in V}(Z-z_\chi).
$$

**Independence of the fifteen signs.** At $(a,b,c)=(1,7,10)$ modulo 251 the seven roots are distinct. With the labeling in the certificate, the three values 12, 100 and 32 occur exactly once each, at planes 0, 3 and 4. The determinant of the derivatives of these three line sums in $a,b,c$ is 69 modulo 251. The ordered-root scheme is étale there. Imposing the three indicated levels thus gives a smooth zero-dimensional fiber, which lifts by the multivariate Hensel lemma. The prescribed equations and inequations have a characteristic-zero solution over $\overline{\mathbb Q}$ and hence over $\mathbb C$. At that complex point the three level functions are local parameters. The remaining twelve radicands are units. The divisor cut out locally by $t_0-12$ has order one on $q(t_0)$ and order zero on all fourteen other radicands. The two other transverse components are distinct divisors. By transitivity there is such an exclusive valuation for every radicand, so their square classes are independent over $M$.

All independent sign changes therefore occur over $M$. The signed group permutes the labeled square roots through a group section, since their defining squares are equivariant and independent. Restricting to $L=M(R_w:w\in W)$ gives $V\rtimes A_7$ over $F$. The fifteen monomials have different sign characters and are linearly independent over $M$. It follows that the sixteen values are distinct, $G\in F[Z]$ is irreducible, and their full splitting field is $L$, by faithfulness of the affine action. A point stabilizer maps isomorphically onto $A_7$. Also $M(z_\chi)=L$ for every $\chi$.

An unordered pair in this affine four-space has a well-defined nonzero difference. This is a column in the incidence matrix and so identifies a Fano plane. Its plane value is fixed by the pair stabilizer. There are eight pairs above each plane. The group then lies inside $\mathrm{GL}_3(2)\simeq\mathrm{PSL}_2(7)$, whose resolvent degree one over $\mathbb C$ is classical. There is also a proof of equivalence avoiding that result. If one $z_\chi$ is obtainable, conjugate the entire allowed tower by each desired automorphism over $F$ and combine the towers. This constructs every branch and its full splitting field, which contains $M$. If the septic roots are obtainable, the square roots in the construction give the opposite direction.

## Exact criterion over a preparatory field

For any finite $E/F$ preserving the full $A_7$ action on the original roots, the following conditions are equivalent.

1. At least one of the sixteen points is defined over $E$.
2. For some nonzero $w\in W$, the product $\prod_{w_P=1}q(t_P)$ is a square in $ME$.
3. All fifteen of those products are squares in $ME$.

Indeed $H=\operatorname{Gal}(LE/E)$ projects onto $A_7$. Its translation kernel in $V$ is invariant: it is zero or all of $V$. A square relation annihilates a nonzero character and thus kills the translation kernel. A fixed affine point also forces that kernel to vanish. In the other direction every complement fixes a point. To check this last statement use the linear three-cycle and seven-cycle from complements.py, which generate $A_7$. The three-cycle fixes only zero on $V$, so its affine lift has a unique fixed point. Translate that point to the origin. For the lift of the seven-cycle the remaining translation has sixteen possibilities. Three relations between the generators force this translation to be zero. The finite verification appears in AffineCertificate.lean. In this case exactly one point belongs to $E$, as the linear action fixes only zero.

## A sharp obstruction to a single two-input call

There are words $w_1,w_2,w_3$ whose restrictions to columns 0, 3 and 4 give the identity matrix. Set $d_j=R_{w_j}^2$. Near the transverse complex point their square classes are the three local parameters times units. In the completed local ring all units are squares. Taking successive residues along the three parameters sends the mod-2 symbol $\{d_1,d_2,d_3\}$ to $1\in\mathbb F_2$. Therefore its cup product in $H^3(M,\mu_2^{\otimes 3})$ is nonzero. It remains nonzero over any finite odd-degree extension $M'/M$ by restriction and corestriction. The four independent square classes defining $LM'/M'$ remain independent there as well.

Suppose a single algebraic call with inputs $u,v\in M'$ gave an output from which rational computation over $M'$ yielded some $z_\chi$. Its output field would contain $LM'$. Let $B$ be the relative algebraic closure of $\mathbb C(u,v)$ in $M'$. The extension $M'/B$ is regular, and $B$ has transcendence degree at most two over $\mathbb C$. Take a finite Galois extension of $B$ containing the output. Its Galois group is unchanged after adjoining $M'$. By Galois correspondence, $LM'/M'$ is the base change of a $V$-extension of $B$. Kummer theory then makes every defining square class a restriction from $B$. Their triple cup product must vanish, because $B$ has 2-cohomological dimension at most two. This contradicts the preceding residue calculation.

Two calls suffice over $M'$. Choose a basis of $W$, giving four radicands. For a pair of radicands $x,y$, make one call for $h=\sqrt{x}+\sqrt{y}$. The difference of these square roots is $(x-y)/h$, so both are obtained. Independence guarantees $h\ne0$. Two such pairs generate the whole multiquadratic field. From four independent monomials all others are obtained by rational operations. This proves the exact count with arbitrary rational reconstruction allowed. It concerns the artificial degree-16 cover after the original roots are known. The degree-three obstruction belongs to this cover; the original signed torsor itself is trivial over $M$.

## Verification and sources

Run affine.py and complements.py with Python 3. The first reconstructs the Fano incidence, differentiates the septic implicitly, and checks where the branch functions vanish. The second enumerates the group and supplies three short relations. Lean independently verifies the displayed finite certificates at version 4.33.1. These include the roots and implicit derivatives at the split fiber, the isolated branch values, the transverse determinant, the residue exponents, and the word relations excluding nonzero normalized translations. The Galois, Kummer, lifting, and cohomological arguments above are written mathematics.

For the earlier Fano values see [the signed Fano computation](https://github.com/hristovassilev/open-math-agents/blob/c8c89839a42fcd2c38ad5c3ae1c9423781498dff/research/hilbert-13/Hilbert13Fano.py). For Klein's result on the residual group see [Farb, Kisin and Wolfson](https://people.math.harvard.edu/~kisin/dvifiles/secondessdim.pdf).

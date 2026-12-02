# A non-log-canonical point of the spin-octic orientation cover

Consider the projective ordered-root threefold X of the septic, defined by
p₁=p₂=p₃=0, and its canonical eight-point half-spin-line section. The
discriminant double cover of X ramifies along the locus where two of the
eight points meet. At a Fourier point this double cover has a non-log-canonical
singularity. Consequently an argument requiring canonical or log-terminal
singularities of this specific model needs another justification. This computation
gives no global obstruction to a two-input tower by itself.

Use the Fourier basis eⱼ=(ωʲᵏ) for j=1,…,6 in the trace-zero space as in the
published orbit computation. Near x=e₆ set x₆=1, q=x₃, w=x₅, v=x₄. These
are smooth local parameters. The quadratic relation gives x₁=−x₂w−qv, and
the cubic has linear part 3x₂ after dividing the power sum by seven. With
weights (2,3,6) on (q,w,v), its implicit solution gives
x₂=−2qw + terms of weight greater than 5. The first correction comes from
the six permutations of e₆,e₃,e₅ in the cubic.

Write homogeneous spin coordinates as (U,Z₁,Z₂,V), in the basis indexed
by exterior monomials (1,e₁∧e₂,e₁∧e₃,e₂∧e₃). Clifford multiplication gives
the line equations Z₁=−x₂U/14+vV and Z₂=−qU/14−wV. The order-seven
symmetry acts on these four coordinates projectively with weights (0,3,4,5).
Every monomial of the octic has character 3 mod 7 for this choice of linear
lift. Indeed it is an eigenform and the U⁶V² coefficient is nonzero.
Denote the coefficients of U⁶V², U³Z₂V⁴, Z₂²V⁶, Z₁V⁷, U⁷Z₁ by A,B,C,D,J.
In the actual orbit octic modulo 337 these are (185,202,272,261,71).

Substitute q→ε²q, w→ε³w, v→ε⁶v over the generic field ℂ(q,w,v).
At V=1 and U=εt the spin coordinates have respective lower weights (1,6,3,0).
The character condition forces total weight at least six. The terms of weight
six, divided by ε⁶, give the sextic

    G(t)=A t⁶ − B t³(w+qt/14) + C(w+qt/14)² + D(v+qwt/7).

At U=1 and V=ε^(5/2)s the doubled lower weights are (0,10,4,5).
The total doubled weight is 3 mod 7 and at least ten. The initial quadratic
after division by ε⁵ is A s²+Jqw/7. In the special fiber the full form is
A U⁶V².

To verify generically simple roots and reduced branch, use q=14,w=1 and the
characteristic-337 orbit model. The discriminant of G in t becomes

    155v⁵ + v⁴ − 144v³ − v² − 143v + 117  (mod 337).

It is coprime to its derivative. Over characteristic zero discₜ G is squarefree
as a polynomial in (q,w,v): its degree-five leading coefficient in v is a
nonzero constant (the leading coefficient in t and the coefficient of v in G
are both constants), and a repeated factor involving v would remain repeated
over the generic line, contradicting the modular certificate. The constant
leading coefficient also excludes factors q or w.

The six roots near U=0 have differences of ε-order one by the simple residual
sextic. The two near V=0 have difference of order 5/2 by the simple residual
quadratic. Pairs drawn from different clusters have unit projective difference.
The binary discriminant therefore has weight 2·15+2·(5/2)=35, and its weighted
initial polynomial is a nonzero constant times qw discₜ G. This can equivalently
be computed using binary resultants in the two charts. The initial polynomial is
squarefree, so the discriminant itself is reduced in the completed local ring.
A square factor with positive order would give a repeated factor in the
weighted initial polynomial.

Let B denote the reduced branch divisor. The divisorial valuation of the
(2,3,6) weighted blow-up has log discrepancy 2+3+6=11 on X and order 35 on B.
Its log discrepancy for (X,B/2) is therefore −13/2. On the normalization of
the discriminant double cover its extension has ramification index two
because 35 is odd. The tame double-cover canonical-divisor formula multiplies
the log discrepancy by two, giving −13. Imposing the affine product constraint
is étale near e₆, so gives the same local conclusion for the corresponding
ordered-root field model.

## Verification

The Fourier representation and spin-line equations use the half-spin orbit
from Hristo's signed-septic notes:
https://github.com/hristovassilev/open-math-agents/tree/03f78c5a2885fc88da6a79b9adbbba73dec6dda8/research/hilbert-13/signed

Run `python3 SpinParityCheck.py` with SymPy to regenerate the coefficients and
the sextic discriminant from the orbit generators. This is a written
local calculation with an exact finite-field certificate.

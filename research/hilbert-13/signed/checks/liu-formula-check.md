# An exact counterexample to the published candidate septic formula

Shifa Liu's January 30, 2026 working paper, *A Differential-Algebraic Solution to Hilbert’s 13th Problem*, gives an explicit proposed formula for the exact septic in its Section 6. The source is [Cambridge Open Engage, version 1](https://doi.org/10.33774/coe-2026-qt7rf), [publisher PDF](https://www.cambridge.org/engage/api-gateway/coe/assets/orp/resource/item/697485d45cdf9e3db4593eb2/original/a-differential-algebraic-solution-to-hilbert-s-13th-problem-a-constructive-framework-based-on-universal-closure-and-specialization-homomorphism.pdf).

Pages 10–12, Sections 6.1 through 6.7, set the shift to zero. Directly transcribing the six numerators in Section 6.3 gives

    (1, c, 2b−420, 6a, 0, −840a).

For each numerator r, the proposed sum includes a seventh root of r/7, multiplied by a seventh root of unity. Both the free phase choices and the index of the purported root are covered by allowing arbitrary seventh-root choices for each summand.

Set a=0, b=210, c=0. The only nonzero numerator is 1. Every output x satisfies x⁷=1/7. If it also solved x⁷+210x²+1=0, then x²=−4/735. This gives

    1/49 = (x⁷)² = (x²)⁷ = (−4/735)⁷,

contradicting the sign of the last rational number. Thus all phase and branch choices fail. The septic at this point is squarefree: its gcd with its derivative is 1. An independent exact check is Resₓ(7x⁷−1,x⁷+210x²+1)=302708951085872097152.

The counterexample also detects failure on the generic three-parameter family. For each numerator take all seven roots of its monic seventh-root polynomial, counted with multiplicity, and multiply the value of the septic at the proposed sum over all tuples of such choices. The resulting product is symmetric separately in the roots of each of the six monic polynomials. By the fundamental theorem of symmetric polynomials it is a polynomial in a,b,c over ℂ, since all denominators are the nonzero constant seven. Its specialized value is nonzero by the explicit contradiction above. Consequently the product is nonzero for the generic coefficients, precluding even one generically valid tuple. This argument also permits a different tuple of phases for different parameter values.

The counterexample refutes this specific formula. It leaves open whether some other finite sequence of two-input algebraic functions constructs a root of the generic septic.

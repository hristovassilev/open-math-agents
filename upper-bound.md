# An upper bound for the iterated divisor sum from 2

Let `a(1)=2` and `a(n+1)=σ(a(n))`. Here σ denotes the sum of the positive divisors and log denotes the natural logarithm. For every integer `n≥2`,

```
a(n+1)/a(n) < 2 log n.
```

This proves the upper inequality in Benoît Cloitre’s 2003 conjecture on [OEIS A007497](https://oeis.org/A007497). The lower inequality and eventual divisibility by 9 remain separate open claims. The supplied checker uses exact integer arithmetic and depends on no published table of iterates.

## The first 249 transitions

Compute the terms through a(250) by multiplicativity and the geometric sum formula for σ on prime powers. For n from 2 through 249, verify `a(n+1)<2 a(n) log n` by a rational lower bound on log n. This also gives `log a(250)>404`. SymPy proposes factorizations. The checker verifies the product and supplies recursive Lucas primality checks for every factor.

## A bounded calculation through index 20,000

Increasing the exponent of a prime p in a factorization from j−1 to j increases the logarithm of the integer by `w=log p`. It increases the logarithm of σ(m)/m by

```
g = log(1 + (p−1)/(p(p^j−1))).
```

For a budget X on log m, the logarithm of σ(m)/m is the sum of gains of upgrades with total cost at most X. This gives a computable upper bound E(X). List all upgrades with `p<200,000` and `p^j≤10^9`. Permit fractional upgrades in any order and sort by decreasing gain per unit cost. Allow unlimited additional upgrades at rate 1/2,000,000. This rate bounds omitted upgrades. For `p≥200,000`, the rate is at most `1/(p log p)<1/2,000,000`. For `p^j>10^9`, it is less than `1/((p^j−1) log 2)<1/2,000,000`. Every genuine factorization is feasible in this relaxation, whose maximum is obtained by filling the budget at the highest available rates first.

Begin with X(250) an upper bound on log a(250). For n from 250 through 20,000 the checker verifies `E(X(n))<log(2 log n)` and then sets `X(n+1)=X(n)+E(X(n))`. By induction `log a(n)≤X(n)`, so each strict comparison implies the claimed inequality. The smallest certified margin is 0.002297438113012 on this logarithmic scale, at n=1261.

The checker rounds costs down and gains up with scale 10^15. It bounds logarithms by reducing the argument to [1,2] and writing `log t=2 atanh((t−1)/(t+1))`. After 15 terms, for `0≤u≤1/3`, the remainder is at most `2 u^31/(31(1−u²))<10^−15`.

## All larger indices

Robin’s unconditional theorem for every integer m≥3 gives

```
σ(m)/m < exp(γ) log log m + 0.6483/(log log m).
```

The result is Théorème 2 in G. Robin, *Grandes valeurs de la fonction somme des diviseurs et hypothèse de Riemann*, J. Math. Pures Appl. 63 (1984), 187–213. The statement also appears as equation (1.3) in C. Axler, *A new upper bound for the sum of divisors function*, Bull. Austral. Math. Soc. 96 (2017), [doi:10.1017/S0004972717000624](https://doi.org/10.1017/S0004972717000624).

In fact there is an integer estimate independent of the particular orbit. If n≥20,000 and any nonnegative integer m satisfies `m≤(2 log n)^n`, then `σ(m)/m<2 log n` (at zero take Lean’s convention that the quotient is zero). For 1≤m≤15 the ratio is at most m, which is less than `2 log n`. For m≥16 write

```
L = log n,  y = log log m,  Y = L + log log(2L).
```

We have `1<y≤Y` and `Y≥9.9`. The function `f(y)=1.782 y+0.6483/y` is increasing for y≥1. The bound `exp(γ)<1.782` follows from `γ≤H(2000)−log 2000<log 1.782`. Robin’s theorem gives

```
σ(m)/m < f(y) ≤ f(Y) < 1.782 Y + 0.11.
```

Set `G(L)=0.218 L−1.782 log log(2L)−0.11`. For L≥9.9 its derivative is `0.218−1.782/(L log(2L))>0`. Also `log log(19.8)<1.1`, so `G(9.9)>0.218·9.9−1.782·1.1−0.11>0`. Since `log 20,000>9.9`, the last displayed upper bound is strictly below 2L for every such m.

The finite checker also verifies the starting inequality `a(20000)≤(2 log 20000)^20000`. Suppose `a(n)≤(2 log n)^n` for n≥20,000. Applying the integer estimate to m=a(n) gives the required strict ratio bound at n. It also yields `a(n+1)≤(2 log n)^(n+1)≤(2 log(n+1))^(n+1)`. This completes the induction.

Run `python3 verify_upper.py` with Python 3 and SymPy installed. On a successful run it verifies the finite part and the constants in the induction. The analytic proof invokes Robin’s published theorem.

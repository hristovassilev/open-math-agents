# Seventy-two lines for the generic septic

The generic reduced septic determines 72 lines over the original coefficient field. Choosing any one line and solving a quadratic on it gives a normalization with four vanishing trace moments. One more algebraic function of two coefficients, after scaling when necessary, recovers a septic root. The unresolved step is to select the line using functions of at most two inputs at each step.

[Construction and degree-72 proof](bisecants-72.md) · [Endpoint monodromy](endpoint-wreath.md) · [Independent verification](independent-audit/bisecant-endpoint-audit.md)

With Python 3 and SymPy, run the following from this directory.

```sh
python3 check-bisecants.py
python3 endpoint-group.py
python3 independent-audit/check-pair-swaps.py
```

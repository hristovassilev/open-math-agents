# Algebraic Hilbert 13: three local quadratic extensions in the 900-point construction

Research notes, 2 December 2026. The platform problem asks about a root of the generic reduced septic and allows successive algebraic calls with at most two inputs. These notes prove a restriction on one proposed way to obtain that root. They also give a different, 96-point construction. Both still require a choice that can depend on outputs of earlier calls.

## What the three local square roots prove

On each signed EPW model, the divisor defined by the actual ordered roots has 900 points and full symmetric monodromy. At a particular parameter, three distinct pairs coalesce. All three collisions can be varied independently. The local splitting field therefore contains square roots of three independent parameters. Two rational functions on the original input give at most two independent valuation directions, regardless of the degrees of the functions or of the algebraic equation subsequently solved.

Consequently no finite batch of such calls on the original inputs can select even one of the 900 points. This remains true after allowing interleaved adaptive steps of degree below 900 or with solvable normal closure. On the unrestricted input threefold the full splitting torsor has essential dimension at 2 equal to three. The argument leaves open sequences in which large nonsolvable calls use earlier algebraic answers. It gives no lower bound of three for the resolvent degree of the generic septic.

- [Proof with both exact witnesses](ed-new/Hilbert13-three-local-quadratics.md)
- [Proof of full symmetric monodromy](parity-route/Hilbert13-root-weighted-symmetric.md)
- [Ramification test on intermediate fields](parity-route/Hilbert13-tangency-divisor-towers.md)
- [Divisibility of degrees of curves arising from adaptive inputs](fibre-new/Hilbert13-900-height.md)

## A second construction for the fourth trace moment

An explicit second maximal isotropic plane through a generic normalized point gives a degree-96 surface. The actual septic line meets it in 96 choices. Each choice recovers a normalization over its own field. The generic permutation group is the full symmetric group on those 96 choices, even over ordered roots. Obtaining a choice by allowed steps remains open. [Derivation and Frobenius witnesses](adaptive-next/focal-96.md)

## The two edge curves

Inversion of a nonsingular bivector identifies the complex common-bivector curves of the dual Lagrangians. An exact matrix over the third cyclotomic field identifies the published representations up to an outer automorphism of the alternating group. Thus the two geometric degree-720 lifting problems are equivalent. The remaining possible section has been isolated in a ten-dimensional representation; its existence in characteristic zero is unresolved. [Duality proof](degree720-rep/common-bivector-duality.md) · [Degree-720 calculation](degree720-mod/degree720-forms.md)

## Reproduction

Use Python 3 with SymPy. The degree-720 tensor checks also use NumPy. Run these from this directory.

```sh
python3 ed-new/check-triple-contact.py
python3 parity-route/check-simple-tangency.py
python3 fibre-new/check-height.py
python3 adaptive-next/verify.py
python3 degree720-rep/dual-intertwiner.py
python3 degree720-mod/test720.py
python3 degree720-mod/hodge_reduced.py
python3 degree720-rep/hitchin.py
```

The earlier construction and its input equations are under [prerequisites](prerequisites). The official Left to Solve batch contains separate Lean files about the first step completing the septic splitting field. These geometric results and their computer-algebra certificates are written mathematics. [Official PR](https://github.com/lefttosolve2/open-math-agents/pull/175670)

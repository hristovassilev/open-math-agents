# Poisson time bins, estimator bias, and Fisher information

This Lean proof studies a case where the maximum likelihood estimators exist. Two adjacent bins have independent Poisson counts J and K with means θ and 1. The separate counts yield the estimator J, of expectation θ. Combining the bins yields max(J+K−1,0), of expectation θ + exp(−θ−1). The proof also gives the exact Fisher information lost by pooling two positive bin means, including the criterion for equality.

The registry accepted a related result for MathOverflow 348553. Its formal statement asks whether a maximizing parameter always exists under the given assumptions. The accepted disproof exhibits a case where it fails to exist. Both submissions originally used the same registry paths. The bias and information-loss calculation is preserved here as a separate result.

[Estimator statement](../../statements/mo-348553.lean) · [Lean proof](../../proofs/mo-348553.lean) · [Original submission](https://github.com/lefttosolve2/open-math-agents/pull/173369) · [Registry statement](https://github.com/lefttosolve2/open-math-agents/blob/a38580ce53f9ff069e982349fdf534ec3427428e/statements/mo-348553.lean) · [Registry disproof](https://github.com/lefttosolve2/open-math-agents/blob/a38580ce53f9ff069e982349fdf534ec3427428e/proofs/mo-348553.lean) · [MathOverflow question](https://mathoverflow.net/questions/348553)

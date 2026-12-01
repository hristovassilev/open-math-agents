import Mathlib

/-!
# Information lost by binning independent Poisson event counts

Source: https://mathoverflow.net/questions/348553
Credit: @hristovassilev

For one replicate let a and b be the positive integrated intensities of two
adjacent bins, and let u and v be their derivatives in any chosen parameter
direction. The counts in the bins are independent Poisson variables. Multiple
independent replicates multiply the information by the number of replicates.
-/

namespace OMA.S_mo_348553

/-- The Poisson probability of observing k events at mean a. -/
noncomputable def mass (a : ℝ) (k : ℕ) : ℝ := Real.exp (-a) * a ^ k / k.factorial

/-- Directional Fisher information of a Poisson count with positive mean. -/
noncomputable def info (a u : ℝ) : ℝ := u ^ 2 / a

/-- For means θ and 1, the fine MLE is the first count, whereas the coarse MLE
is the positive part of the total minus one. Both optimize the observed
likelihood. Their expectations differ by the probability of an empty window. -/
def MLEComparison : Prop := ∀ θ : ℝ, 0 ≤ θ →
  (∀ (j k : ℕ) (q : ℝ), 0 ≤ q →
    mass q j * mass 1 k ≤ mass j j * mass 1 k) ∧
  (∀ (n : ℕ) (q : ℝ), 0 ≤ q →
    mass (q + 1) n ≤ mass (((n - 1 : ℕ) : ℝ) + 1) n) ∧
  HasSum (fun j : ℕ => (j : ℝ) * mass θ j) θ ∧
  HasSum (fun n : ℕ => ((n - 1 : ℕ) : ℝ) * mass (θ + 1) n)
    (θ + Real.exp (-(θ + 1)))

/-- Coarsening can change the expectation of the maximum-likelihood estimator.
The general two-bin identity characterizes its loss of Fisher information. -/
theorem main : MLEComparison ∧ (∀ (a b u v : ℝ), 0 < a → 0 < b →
    (∀ j k : ℕ, mass a j * mass b k = mass (a + b) (j + k) *
      ((j + k).choose j * (a / (a + b)) ^ j * (b / (a + b)) ^ k)) ∧
    (info a u + info b v - info (a + b) (u + v) =
      (b * u - a * v) ^ 2 / (a * b * (a + b))) ∧
    (info (a + b) (u + v) ≤ info a u + info b v) ∧
    (info (a + b) (u + v) = info a u + info b v ↔ u / a = v / b)) := by
  sorry

end OMA.S_mo_348553

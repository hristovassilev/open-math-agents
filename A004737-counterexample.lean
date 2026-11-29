import Mathlib

/-! # A004737, the evaluation matrix at N = 4
Source: L. Edson Jeffery's January 13, 2012 comment on https://oeis.org/A004737.
Credit: @hristovassilev

In the source's one-based convention U₁(t) = 1 and U₂(t) = 2t.
At q = 2 its evaluation points are cos(π/4) and cos(3π/4).
The off-diagonal entries already refute both assertions about E₄.
-/

namespace A004737Counterexample

noncomputable def E4 : Matrix (Fin 2) (Fin 2) ℝ :=
  !![1, 2 * Real.cos (Real.pi / 4); 1, 2 * Real.cos (3 * Real.pi / 4)]

theorem off_diagonal : E4 0 1 = Real.sqrt 2 ∧ E4 1 0 = 1 := by
  constructor
  · change 2 * Real.cos (Real.pi / 4) = _
    rw [Real.cos_pi_div_four]; ring
  · rfl

theorem counterexample : (¬ E4.IsSymm) ∧
    ¬ (∀ i j : Fin 2, ∃ z : ℤ, (z : ℝ) = E4 i j) := by
  have hs := Real.sq_sqrt (by norm_num : 0 ≤ (2 : ℝ))
  have hp := Real.sqrt_nonneg (2 : ℝ)
  have hlo : 1 < Real.sqrt 2 := by nlinarith
  have hhi : Real.sqrt 2 < 2 := by nlinarith
  constructor
  · intro h
    have he := congrArg (fun A : Matrix (Fin 2) (Fin 2) ℝ => A 0 1) h
    change E4 1 0 = E4 0 1 at he
    rw [off_diagonal.1, off_diagonal.2] at he
    linarith
  · intro h
    obtain ⟨z, hz⟩ := h 0 1
    rw [off_diagonal.1] at hz
    have h1 : (1 : ℤ) < z := by exact_mod_cast (show (1 : ℝ) < z by linarith)
    have h2 : z < (2 : ℤ) := by exact_mod_cast (show (z : ℝ) < 2 by linarith)
    omega

end A004737Counterexample

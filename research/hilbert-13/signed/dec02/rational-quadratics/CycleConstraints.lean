import Mathlib

namespace SepticRationalQuadratics

/-- An invariant subset of a single permutation is a union of cycles. -/
def sums : List ℕ → List ℕ
  | [] => [0]
  | x :: xs => let t := sums xs; t ++ t.map (x + ·)

theorem no_proper_common_orbit_size (s : ℕ)
    (h₁ : s ∈ sums [28,29,87]) (h₂ : s ∈ sums [1,5,47,91]) :
    s = 0 ∨ s = 144 := by
  have h : (sums [28,29,87]).all (fun n =>
      !(sums [1,5,47,91]).contains n || n == 0 || n == 144) = true := by decide
  obtain h' := List.all_eq_true.mp h s h₁
  simp [h₂] at h'
  exact h'

/-- The remaining block sizes after isolating the 47-cycle. -/
theorem large_proper_block (s : ℕ) (h₁ : 47 ≤ s) (h₂ : s < 144)
    (hd : s ∣ 144) : s = 48 ∨ s = 72 := by
  interval_cases s <;> first | decide | norm_num at hd

/-- The 91-cycle cannot move among any surviving configuration of blocks. -/
theorem orbit_in_one_block (d : ℕ) (hpos : 0 < d) (h : d ≤ 3) (hd : d ∣ 91) :
    d = 1 := by
  interval_cases d <;> first | decide | norm_num at hd

end SepticRationalQuadratics
#print axioms SepticRationalQuadratics.no_proper_common_orbit_size
#print axioms SepticRationalQuadratics.large_proper_block
#print axioms SepticRationalQuadratics.orbit_in_one_block

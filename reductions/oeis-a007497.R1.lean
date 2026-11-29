import OMAStatements.S_oeis_a007497

/-! A007497, first reduction. Credit: @hristovassilev

The finite computation and the independent divisor-sum bound together
settle the upper growth estimate. The lower growth estimate and eventual
divisibility by 9 are the other two hypotheses.
-/

open OMA.S_oeis_a007497

namespace OMA.R_oeis_a007497_R1

private theorem bound_nonneg (n : ℕ) (hn : 1 ≤ n) : 0 ≤ (2 * Real.log n) := by
  have h : (1 : ℝ) ≤ n := by exact_mod_cast hn
  exact mul_nonneg (by norm_num) (Real.log_nonneg h)

private theorem bound_mono {m n : ℕ} (hm : 0 < m) (hmn : m ≤ n) :
    (2 * Real.log m) ≤ (2 * Real.log n) := by
  exact mul_le_mul_of_nonneg_left
    (Real.log_le_log (by exact_mod_cast hm) (by exact_mod_cast hmn)) (by norm_num)

private theorem a_pos : ∀ n : ℕ, 0 < a n
  | 0 => by decide
  | 1 => by decide
  | n + 2 => ArithmeticFunction.sigma_pos_iff.mpr (a_pos (n+1))

private theorem recurrence {n : ℕ} (hn : 1 ≤ n) :
    a (n+1) = ArithmeticFunction.sigma 1 (a n) := by
  cases n with
  | zero => omega
  | succ n => rfl


/- The finite inequality and starting envelope are certified by a prime-factor
    calculation. Robin's unconditional bound yields the upper estimate for all
    integers in the indicated range, independently of the sigma orbit. -/
def H1 : Prop := ∀ n : ℕ, 2 ≤ n →
  (1 / 2 : ℝ) * Real.log n < (a (n+1) : ℝ) / (a n : ℝ)

def H2 : Prop := ∀ n : ℕ, 34 < n → 9 ∣ a n

def H3 : Prop :=
  (∀ n : ℕ, 2 ≤ n → n < 20000 → (a (n+1) : ℝ) / (a n : ℝ) < 2 * Real.log n) ∧
  (a 20000 : ℝ) ≤ (2 * Real.log 20000) ^ (20000 : ℕ)

private theorem tangent {x : ℝ} (hx : 0 < x) (k : ℕ) :
    Real.log x ≤ (k : ℝ) * Real.log 2 + x / ((2 : ℝ)^k) - 1 := by
  have h := Real.log_le_sub_one_of_pos (div_pos hx (by positivity : 0 < (2 : ℝ)^k))
  rw [Real.log_div hx.ne' (by positivity), Real.log_pow] at h
  linarith

private theorem small_sigma (m : ℕ) (hm : m < 16) :
    ArithmeticFunction.sigma 1 m ≤ 16*m := by
  interval_cases m <;> decide +kernel

/-- Robin (1984, Théorème 2), restricted to m≥16 with exp(γ) rounded up to 1.782. -/
def H4 : Prop := ∀ m : ℕ, 16 ≤ m →
  ((ArithmeticFunction.sigma 1 m : ℕ) : ℝ) / m <
    1.782 * Real.log (Real.log m) + 0.6483 / Real.log (Real.log m)

private theorem box (hr : H4) (n m : ℕ) (hn : 20000 ≤ n)
    (hm : (m : ℝ) ≤ (2 * Real.log n)^n) :
    ((ArithmeticFunction.sigma 1 m : ℕ) : ℝ) / m < 2 * Real.log n := by
  have hnlo : (2 : ℝ)^14 ≤ n := by
    norm_num
    exact_mod_cast (by omega : 16384 ≤ n)
  have hlogn := Real.log_le_log (by positivity : 0 < (2 : ℝ)^14) hnlo
  rw [Real.log_pow] at hlogn
  norm_num at hlogn
  have hL : 9.7 < Real.log n := by linarith [Real.log_two_gt_d9]
  by_cases hm0 : m = 0
  · subst m
    simpa only [Nat.cast_zero, div_zero] using (by linarith : 0 < 2 * Real.log n)
  have mpos : 0 < (m : ℝ) := by exact_mod_cast (by omega : 0 < m)
  by_cases hs : m < 16
  · have small : ((ArithmeticFunction.sigma 1 m : ℕ) : ℝ) ≤ 16 * (m : ℝ) := by
      exact_mod_cast small_sigma m hs
    have := (div_le_iff₀ mpos).mpr small
    linarith
  have h16 : (2 : ℝ)^4 ≤ m := by
    norm_num
    exact_mod_cast (by omega : 16 ≤ m)
  have hlogm := Real.log_le_log (by positivity : 0 < (2 : ℝ)^4) h16
  rw [Real.log_pow] at hlogm
  norm_num at hlogm
  have lmpos : 0 < Real.log m := by linarith [Real.log_two_gt_d9]
  have ly : 1 ≤ Real.log (Real.log m) := by
    apply (Real.le_log_iff_exp_le lmpos).mpr
    linarith [Real.exp_one_lt_d9, Real.log_two_gt_d9]
  have robin := hr m (by omega)
  by_cases hsmall : Real.log (Real.log m) < 8
  · have hinv : 0.6483 / Real.log (Real.log m) ≤ 0.6483 :=
      (div_le_iff₀ (by linarith)).mpr (by linarith)
    linarith
  have hinv : 0.6483 / Real.log (Real.log m) ≤ 0.082 :=
    (div_le_iff₀ (by linarith)).mpr (by linarith)
  have first := Real.log_le_log mpos hm
  rw [Real.log_pow] at first
  have tpos : 0 < Real.log (2 * Real.log n) :=
    Real.log_pos (by linarith)
  have npos : 0 < (n : ℝ) := by exact_mod_cast (by omega : 0 < n)
  have second := Real.log_le_log lmpos first
  rw [Real.log_mul npos.ne' tpos.ne'] at second
  have t1 := tangent (by linarith : 0 < 2*Real.log n) 4
  have t2 := tangent tpos 2
  norm_num at t1 t2
  linarith [Real.log_two_lt_d9]

theorem main : H1 → H2 → H3 → H4 → type_of% @OMA.S_oeis_a007497.main := by
  intro hLower hNine hPrefix hBox
  unfold H1 at hLower
  unfold H2 at hNine
  unfold H3 at hPrefix
  have hUniversal := box hBox
  have tail : ∀ n : ℕ, 20000 ≤ n → (a n : ℝ) ≤ ((2 * Real.log n))^n := by
    intro n hn
    induction n, hn using Nat.le_induction with
    | base => exact hPrefix.2
    | succ n hn ih =>
      have hn1 : 1 ≤ n := by omega
      have hb := bound_nonneg n hn1
      have step : (a (n+1) : ℝ) / a n < (2 * Real.log n) := by
        rw [recurrence hn1]
        exact hUniversal n (a n) hn ih
      have pos : 0 < (a n : ℝ) := by exact_mod_cast a_pos n
      have hmul := (div_lt_iff₀ pos).mp step
      calc
        (a (n+1) : ℝ) ≤ (2 * Real.log n) * a n := hmul.le
        _ ≤ (2 * Real.log n) * ((2 * Real.log n))^n := mul_le_mul_of_nonneg_left ih hb
        _ = ((2 * Real.log n))^(n+1) := by rw [pow_succ]; ring
        _ ≤ ((2 * Real.log (n+1 : ℕ)))^(n+1) :=
          pow_le_pow_left₀ hb (bound_mono (by omega) (by omega)) _
  refine ⟨?_, hNine⟩
  intro n hn
  refine ⟨hLower n hn, ?_⟩
  by_cases h : n < 20000
  · exact hPrefix.1 n hn h
  · rw [recurrence (by omega : 1 ≤ n)]
    exact hUniversal n (a n) (by omega) (tail n (by omega))

end OMA.R_oeis_a007497_R1

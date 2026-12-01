import OMAStatements.S_mo_348553

open OMA.S_mo_348553

private theorem total (x : ℝ) : HasSum (mass x) 1 := by
  have h := ((Real.summable_pow_div_factorial x).hasSum).mul_left (Real.exp (-x))
  have he : (∑' n : ℕ, x ^ n / n.factorial) = Real.exp x := by
    rw [Real.exp_eq_exp_ℝ, NormedSpace.exp_eq_tsum_div]
  rw [he, ← Real.exp_add] at h
  have hn : HasSum (fun n : ℕ => Real.exp (-x) * (x ^ n / n.factorial)) 1 := by simpa using h
  apply hn.congr_fun
  intro n
  unfold mass
  ring

private theorem mean (x : ℝ) : HasSum (fun n : ℕ => (n : ℝ) * mass x n) x := by
  apply (hasSum_nat_add_iff' 1).mp
  simp only [Finset.sum_range_one, Nat.cast_zero, zero_mul, sub_zero]
  have h := (total x).mul_left x
  rw [mul_one] at h
  apply h.congr_fun
  intro n
  simp only [mass, Nat.factorial_succ, Nat.cast_mul, Nat.cast_succ, pow_succ]
  field_simp

private theorem mode (n : ℕ) (x : ℝ) (hx : 0 ≤ x) : mass x n ≤ mass n n := by
  cases n with
  | zero => simpa [mass] using (Real.exp_le_exp.mpr (show -x ≤ 0 by linarith))
  | succ k =>
    set n : ℕ := k + 1
    have hn : 0 < (n : ℝ) := by dsimp [n]; positivity
    have h : x / n ≤ Real.exp (x / n - 1) := by linarith [Real.add_one_le_exp (x / n - 1)]
    have hp := pow_le_pow_left₀ (div_nonneg hx hn.le) h n
    rw [div_pow, ← Real.exp_natCast_mul, show (n : ℝ) * (x / n - 1) = x - n by field_simp,
      Real.exp_sub] at hp
    have hcross := (div_le_div_iff₀ (pow_pos hn n) (Real.exp_pos _)).mp hp
    change mass x n ≤ mass n n
    unfold mass
    apply div_le_div_of_nonneg_right _ (by positivity)
    rw [Real.exp_neg, Real.exp_neg, ← div_eq_inv_mul, ← div_eq_inv_mul]
    apply (div_le_div_iff₀ (Real.exp_pos _) (Real.exp_pos _)).mpr
    linarith

private theorem coarseMode (n : ℕ) (q : ℝ) (hq : 0 ≤ q) :
    mass (q + 1) n ≤ mass (((n - 1 : ℕ) : ℝ) + 1) n := by
  cases n with
  | zero =>
    simp only [Nat.zero_sub, Nat.cast_zero, zero_add, mass, pow_zero, mul_one,
      Nat.factorial_zero, Nat.cast_one, div_one]
    apply Real.exp_le_exp.mpr
    linarith
  | succ n => simpa using mode (n + 1) (q + 1) (by linarith)

private theorem clippedMean (x : ℝ) : HasSum (fun n : ℕ => ((n - 1 : ℕ) : ℝ) * mass x n)
    (x - 1 + Real.exp (-x)) := by
  have h := ((mean x).sub (total x)).add (hasSum_ite_eq (0 : ℕ) (Real.exp (-x)))
  apply h.congr_fun
  intro n
  cases n with
  | zero => simp [mass]
  | succ n => simp; ring

theorem OMA.solution : type_of% @OMA.S_mo_348553.main := by
  constructor
  · intro θ _
    refine ⟨?_, coarseMode, mean θ, ?_⟩
    · intro j k q hq
      exact mul_le_mul_of_nonneg_right (mode j q hq) (by unfold mass; positivity)
    · simpa using clippedMean (θ + 1)
  intro a b u v ha hb
  have hab : 0 < a + b := add_pos ha hb
  have gain : info a u + info b v - info (a + b) (u + v) =
      (b * u - a * v) ^ 2 / (a * b * (a + b)) := by
    unfold info
    field_simp
    ring
  refine ⟨?_, gain, ?_, ?_⟩
  · intro j k
    have hc : ((j + k).choose j : ℝ) * j.factorial * k.factorial = (j + k).factorial := by
      have hcN := Nat.choose_mul_factorial_mul_factorial (show j ≤ j + k by omega)
      rw [Nat.add_sub_cancel_left] at hcN
      exact_mod_cast hcN
    unfold mass
    rw [neg_add, Real.exp_add, div_pow, div_pow, pow_add]
    field_simp
    nlinarith only [hc, congrArg (fun x : ℝ => Real.exp (-a) * Real.exp (-b) * a ^ j * b ^ k * x) hc]
  · have h : 0 ≤ (b * u - a * v) ^ 2 / (a * b * (a + b)) := by positivity
    linarith
  · constructor
    · intro h
      have hz : (b * u - a * v) ^ 2 = 0 := by
        have hz' : (b * u - a * v) ^ 2 / (a * b * (a + b)) = 0 := by linarith
        exact (div_eq_zero_iff.mp hz').resolve_right (by positivity)
      apply (div_eq_div_iff ha.ne' hb.ne').mpr
      nlinarith [sq_eq_zero_iff.mp hz]
    · intro h
      have hh := (div_eq_div_iff ha.ne' hb.ne').mp h
      have : b * u - a * v = 0 := by linarith
      rw [this] at gain
      simp at gain
      linarith

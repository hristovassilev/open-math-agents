import Mathlib

/-- On the specialization `(a,b,c)=(0,210,0)`, every output in Sections 6.3–6.6
of Liu's January 2026 working paper has seventh power `1/7`. None solves the septic. -/
theorem liu_septic_specialization (x : ℂ) (h : x ^ 7 = 1 / 7) :
    x ^ 7 + 210 * x ^ 2 + 1 ≠ 0 := by
  intro heq
  have h₂ : x ^ 2 = -4 / 735 := by linear_combination (heq - (h : x ^ 7 = 1 / 7)) / 210
  have hbad : (1 / 7 : ℂ) ^ 2 = (-4 / 735 : ℂ) ^ 7 := calc
    (1 / 7 : ℂ) ^ 2 = (x ^ 7) ^ 2 := by rw [h]
    _ = (x ^ 2) ^ 7 := by ring
    _ = (-4 / 735 : ℂ) ^ 7 := by rw [h₂]
  norm_num at hbad

#print axioms liu_septic_specialization

/-- Every permitted choice of six radicals and six independent phases in Liu's displayed
sum fails at this specialization. The root index can be absorbed into the phases. -/
theorem liu_all_septic_candidates (term phase : Fin 6 → ℂ)
    (hfirst : term 0 ^ 7 = 1 / 7)
    (hrest : ∀ i : Fin 6, i ≠ 0 → term i ^ 7 = 0)
    (hphase : ∀ i : Fin 6, phase i ^ 7 = 1) :
    let x := ∑ i : Fin 6, term i * phase i
    x ^ 7 + 210 * x ^ 2 + 1 ≠ 0 := by
  apply liu_septic_specialization
  have hsum : (∑ i : Fin 6, term i * phase i) = term 0 * phase 0 := by
    apply Finset.sum_eq_single 0
    · intro i _ hi
      have hzero : term i = 0 := by simpa using hrest i hi
      simp [hzero]
    · simp
  rw [hsum, mul_pow, hfirst, hphase, mul_one]

#print axioms liu_all_septic_candidates

import OMAStatements.S_oeis_a372288

/-!
# A372288. The Jacobsthal-digit criterion
Source: https://oeis.org/A372288
Credit: @hristovassilev

The inflated map and the reduced Collatz map have the same image under the
next reduced step. Every inflated image of an odd number is one modulo four.
In that residue class a single Jacobsthal summand is equivalent to reaching
one in the next reduced step.
-/

namespace OMA.S_oeis_a372288

def oddPart (x : ℕ) : ℕ :=
  if h : 0 < x ∧ x % 2 = 0 then oddPart (x/2) else x
termination_by x
decreasing_by omega

def reduced (x : ℕ) : ℕ := oddPart (3*x+1)

private def Hits (f : ℕ → ℕ) (x y : ℕ) : Prop := ∃ t : ℕ, (f^[t]) x = y

private theorem hits_refl (f : ℕ → ℕ) (x : ℕ) : Hits f x x := ⟨0, rfl⟩

private theorem hits_step (f : ℕ → ℕ) (x : ℕ) : Hits f x (f x) := ⟨1, rfl⟩

private theorem hits_trans {f : ℕ → ℕ} {x y z : ℕ} (h : Hits f x y) (j : Hits f y z) : Hits f x z := by
  obtain ⟨s, hs⟩ := h
  obtain ⟨t, ht⟩ := j
  exact ⟨t+s, by rw [Function.iterate_add_apply, hs, ht]⟩

private theorem strip (x : ℕ) (hx : 0 < x) : Hits collatzStep x (oddPart x) ∧ oddPart x % 2 = 1 := by
  induction x using Nat.strong_induction_on with
  | _ x ih =>
    rw [oddPart]
    split
    · rename_i h
      obtain ⟨hstep, ho⟩ := ih (x/2) (by omega) (by omega)
      have e : collatzStep x = x/2 := by simp [collatzStep, h.2]
      exact ⟨hits_trans (e ▸ hits_step collatzStep x) hstep, ho⟩
    · exact ⟨hits_refl _ _, by omega⟩

private theorem oddPart_odd {x : ℕ} (hx : x % 2 = 1) : oddPart x = x := by
  rw [oddPart, dif_neg (by omega)]

private theorem ordinary_to_reduced (t x : ℕ) (hx : 0 < x) (ht : (collatzStep^[t]) x = 1) :
    Hits reduced (oddPart x) 1 := by
  induction t generalizing x with
  | zero =>
    change x = 1 at ht
    subst x
    exact (by simpa [oddPart_odd] using hits_refl reduced 1)
  | succ t ih =>
    rw [Function.iterate_succ_apply] at ht
    have pos : 0 < collatzStep x := by unfold collatzStep; split <;> omega
    have h := ih (collatzStep x) pos ht
    by_cases he : x % 2 = 0
    · rwa [oddPart, dif_pos ⟨hx, he⟩, ← show collatzStep x = x/2 by simp [collatzStep, he]]
    · have ho : x % 2 = 1 := by omega
      rw [oddPart_odd ho]
      have e : oddPart (collatzStep x) = reduced x := by simp [collatzStep, he, reduced]
      rw [e] at h
      exact hits_trans (hits_step _ _) h

private theorem reduced_to_ordinary (t x : ℕ) (hx : x % 2 = 1) (ht : (reduced^[t]) x = 1) :
    Hits collatzStep x 1 := by
  induction t generalizing x with
  | zero =>
    change x = 1 at ht
    subst x
    exact hits_refl _ _
  | succ t ih =>
    rw [Function.iterate_succ_apply] at ht
    obtain ⟨bs, bo⟩ := strip (3*x+1) (by omega)
    have first : Hits collatzStep x (3*x+1) := by simpa [collatzStep, hx] using hits_step collatzStep x
    exact hits_trans (hits_trans first bs) (ih (reduced x) bo ht)

private theorem parts (e : ℕ) :
    3 * jacobsthal (2*e) + 1 = 4^e ∧ 3 * jacobsthal (2*e+1) = 2*4^e+1 := by
  induction e with
  | zero => decide
  | succ e ih =>
    obtain ⟨h, k⟩ := ih
    change 3 * jacobsthal (2*e+2) + 1 = 4^(e+1) ∧ 3 * jacobsthal (2*e+3) = 2*4^(e+1)+1
    rw [show jacobsthal (2*e+3) = jacobsthal (2*e+2) + 2*jacobsthal (2*e+1) from rfl,
      show jacobsthal (2*e+2) = jacobsthal (2*e+1) + 2*jacobsthal (2*e) from rfl, pow_succ]
    constructor <;> omega

private theorem greedy_zero {x : ℕ} (h : GreedyCount x 0) : x = 0 := by cases h; rfl

private theorem greedy_one {x : ℕ} : GreedyCount x 1 ↔ 0 < x ∧ ∃ j, jacobsthal j = x := by
  constructor
  · intro h
    cases h with
    | add pos largest rest =>
      rw [greedy_zero rest, Nat.add_zero]
      exact ⟨pos, _, rfl⟩
  · rintro ⟨pos, j, rfl⟩
    simpa using GreedyCount.add (rem := 0) pos (by simp) GreedyCount.zero

private theorem double_strip (m : ℕ) : oddPart (2*m) = oddPart m := by
  rcases eq_or_ne m 0 with rfl | hm
  · rfl
  · rw [oddPart, dif_pos (by omega)]
    congr 1
    omega

private theorem power_strip (e : ℕ) : oddPart (2^e) = 1 := by
  induction e with
  | zero => decide +kernel
  | succ e ih => simpa [pow_succ', double_strip] using ih

private theorem strip_power (m : ℕ) (hm : 0 < m) (h : oddPart m = 1) : ∃ e, m = 2^e := by
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    rw [oddPart] at h
    split at h
    · rename_i hc
      obtain ⟨e, he⟩ := ih (m/2) (by omega) (by omega) h
      exact ⟨e+1, by rw [pow_succ, ← he]; omega⟩
    · exact ⟨0, by simpa using h⟩

private theorem expanded_mod {x : ℕ} (hx : x % 2 = 1) : inflated x % 4 = 1 := by
  rw [inflated, expandBits, dif_pos (by omega)]
  omega

private theorem expand_strip (m : ℕ) : reduced (expandBits m) = reduced (oddPart m) := by
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    rw [expandBits, oddPart]
    split
    · rename_i h
      change oddPart (3*(4*expandBits (m / 2)+1)+1) = reduced (oddPart (m/2))
      rw [show 3*(4*expandBits (m/2)+1)+1 = 2*(2*(3*expandBits (m/2)+1)) by omega,
        double_strip, double_strip]
      exact ih (m/2) (by omega)
    · rfl

private theorem intertwines (n x : ℕ) :
    reduced ((inflated^[n]) x) = (reduced^[n+1]) x := by
  induction n generalizing x with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply' (f := reduced), inflated,
      expand_strip, ← reduced]
    rw [ih]

private theorem power_even_two (e : ℕ) : 2^(2*e) = 4^e := by rw [pow_mul]; rfl

private theorem four_mod_three (e : ℕ) : 4^e % 3 = 1 := by
  induction e with
  | zero => decide
  | succ e ih => rw [pow_succ, Nat.mul_mod, ih]

private theorem weight_criterion {x : ℕ} (hx : x % 4 = 1) : GreedyCount x 1 ↔ reduced x = 1 := by
  rw [greedy_one]
  constructor
  · rintro ⟨pos, j, hj⟩
    let e := j / 2
    have splitJ : j = 2*e ∨ j = 2*e+1 := by dsimp [e]; omega
    rcases splitJ with je | je
    · have h := (parts e).1
      rw [← je, hj] at h
      rw [reduced, h, ← power_even_two, power_strip]
    · have h := (parts e).2
      rw [← je, hj] at h
      by_cases hz : e = 0
      · rw [hz, pow_zero] at h
        have hx1 : x = 1 := by omega
        rw [hx1]; decide +kernel
      · obtain ⟨d, hd⟩ := Nat.exists_eq_succ_of_ne_zero hz
        rw [hd, pow_succ] at h; omega
  · intro hr
    obtain ⟨i, hi⟩ := strip_power (3*x+1) (by omega) hr
    let e := i / 2
    have splitI : i = 2*e ∨ i = 2*e+1 := by dsimp [e]; omega
    rcases splitI with ie | ie
    · rw [ie, power_even_two] at hi
      exact ⟨by omega, 2*e, by have := (parts e).1; omega⟩
    · rw [ie, pow_succ, power_even_two] at hi
      have := four_mod_three e
      omega

private theorem orbit_odd (n x : ℕ) (hx : x % 2 = 1) : (inflated^[n]) x % 2 = 1 := by
  induction n with
  | zero => exact hx
  | succ n ih => rw [Function.iterate_succ_apply']; have h := expanded_mod ih; omega

private theorem orbit_mod (n x : ℕ) (hn : 0 < n) (hx : x % 2 = 1) :
    (inflated^[n]) x % 4 = 1 := by
  obtain ⟨t, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : n ≠ 0)
  rw [Function.iterate_succ_apply']
  exact expanded_mod (orbit_odd t x hx)

private theorem equivalent : CollatzConjecture ↔ ColumnCondition := by
  constructor
  · intro h k hk
    have ho : (2*k-1)%2 = 1 := by omega
    obtain ⟨t, ht⟩ := h (2*k-1) (by omega)
    obtain ⟨r, hr⟩ := ordinary_to_reduced t (2*k-1) (by omega) ht
    rw [oddPart_odd ho] at hr
    have stay : ∀ s, r ≤ s → (reduced^[s]) (2*k-1) = 1 := by
      intro s hs
      induction s, hs using Nat.le_induction with
      | base => exact hr
      | succ n hn ih => rw [Function.iterate_succ_apply', ih]; decide +kernel
    refine ⟨r+2, by omega, ?_⟩
    intro n hn
    apply (weight_criterion (orbit_mod (n-1) (2*k-1) (by omega) ho)).2
    rw [intertwines]
    exact stay _ (by omega)
  · intro h x hx
    obtain ⟨stripHit, ho⟩ := strip x hx
    let k := (oddPart x + 1) / 2
    have hk : 0 < k := by dsimp [k]; omega
    have hstart : 2*k-1 = oddPart x := by dsimp [k]; omega
    obtain ⟨N, hN, hs⟩ := h k hk
    have h1 := hs N le_rfl
    rw [hstart] at h1
    have hr := (weight_criterion (orbit_mod (N-1) (oddPart x) (by omega) ho)).1 h1
    rw [intertwines] at hr
    exact hits_trans stripHit (reduced_to_ordinary _ _ ho hr)

end OMA.S_oeis_a372288

theorem OMA.solution : type_of% @OMA.S_oeis_a372288.main :=
  OMA.S_oeis_a372288.equivalent

import OMAStatements.S_oeis_a372287

/-!
# A372287. Equivalence with the Collatz conjecture
Source: https://oeis.org/A372287
Credit: @hristovassilev

Removing factors of two from an ordinary Collatz orbit recovers the reduced
orbit. An array entry of one means the following reduced value lies between
one and six. Each of those six inputs reaches one in seven reduced steps.
-/

namespace OMA.S_oeis_a372287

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

private theorem equivalent : CollatzConjecture ↔ ColumnCondition := by
  constructor
  · intro h k hk
    have ho : (2*k-1)%2 = 1 := by omega
    obtain ⟨t, ht⟩ := h (2*k-1) (by omega)
    obtain ⟨r, hr⟩ := ordinary_to_reduced t (2*k-1) (by omega) ht
    rw [oddPart_odd ho] at hr
    refine ⟨r+1, by omega, ?_⟩
    simp only [entry, Nat.add_sub_cancel, hr]
    decide +kernel
  · intro h x hx
    obtain ⟨stripHit, ho⟩ := strip x hx
    let k := (oddPart x + 1) / 2
    have hk : 0 < k := by dsimp [k]; omega
    have hstart : 2*k-1 = oddPart x := by dsimp [k]; omega
    obtain ⟨n, hn, he⟩ := h k hk
    unfold entry at he
    rw [hstart] at he
    let v := reduced ((reduced^[n-1]) (oddPart x))
    have hv : 1 ≤ v ∧ v ≤ 6 := by dsimp [v]; omega
    have hc : (reduced^[7]) v = 1 := by
      obtain ⟨vlo, vhi⟩ := hv
      interval_cases v <;> decide +kernel
    have ht : Hits reduced (oddPart x) v := by
      exact hits_trans ⟨n-1, rfl⟩ (hits_step reduced _)
    obtain ⟨r, hr⟩ := hits_trans ht ⟨7, hc⟩
    exact hits_trans stripHit (reduced_to_ordinary r (oddPart x) ho hr)

end OMA.S_oeis_a372287

theorem OMA.solution : type_of% @OMA.S_oeis_a372287.main :=
  OMA.S_oeis_a372287.equivalent

import OMAStatements.S_oeis_a005840

namespace A005840D
open OMA.S_oeis_a005840

/-- Index of the unordered pair {i, j} (diagonal entries are unused). -/
def idx : Fin 4 → Fin 4 → Fin 6 :=
  ![![0, 0, 1, 2], ![0, 0, 3, 4], ![1, 3, 0, 5], ![2, 4, 5, 0]]

def pi1 : Fin 6 → Fin 4 := ![0, 0, 0, 1, 1, 2]
def pi2 : Fin 6 → Fin 4 := ![1, 2, 3, 2, 3, 3]

theorem idx_symm : ∀ i j : Fin 4, idx i j = idx j i := by decide

theorem idx_surj : ∀ k : Fin 6, idx (pi1 k) (pi2 k) = k ∧ pi1 k ≠ pi2 k := by decide

def G (b : Fin 6 → Bool) : SimpleGraph (Fin 4) where
  Adj i j := i ≠ j ∧ b (idx i j) = true
  symm := ⟨fun i j (h : i ≠ j ∧ b (idx i j) = true) => ⟨h.1.symm, by rw [idx_symm]; exact h.2⟩⟩
  loopless := ⟨fun i (h : i ≠ i ∧ b (idx i i) = true) => h.1 rfl⟩

theorem G_adj (b : Fin 6 → Bool) (i j : Fin 4) : (G b).Adj i j ↔ (i ≠ j ∧ b (idx i j) = true) := Iff.rfl

theorem G_injective : Function.Injective G := by
  intro b b' h
  funext k
  obtain ⟨hk, hne⟩ := idx_surj k
  have e : (G b).Adj (pi1 k) (pi2 k) ↔ (G b').Adj (pi1 k) (pi2 k) := by rw [h]
  rw [G_adj, G_adj, hk] at e
  cases hb : b k <;> cases hb' : b' k <;> simp_all

def D (b : Fin 6 → Bool) : Prop := ∃ v : Fin 4, ∀ w : Fin 4, w ≠ v → b (idx v w) = true

instance : DecidablePred D := fun b =>
  inferInstanceAs (Decidable (∃ v : Fin 4, ∀ w : Fin 4, w ≠ v → b (idx v w) = true))

def condF (b : Fin 6 → Bool) (f : Fin 4 → Fin 4) : Prop :=
  ∀ i : Fin 4, (∀ j : Fin 4, j < i → (f i ≠ f j ∧ b (idx (f i) (f j)) = true)) ∨
    (∀ j : Fin 4, j < i → ¬ (f i ≠ f j ∧ b (idx (f i) (f j)) = true))

instance (b : Fin 6 → Bool) (f : Fin 4 → Fin 4) : Decidable (condF b f) := by
  unfold condF; infer_instance

set_option maxRecDepth 100000 in
theorem D_thr : ∀ b : Fin 6 → Bool, D b → ∃ f : Equiv.Perm (Fin 4), condF b f := by decide +kernel

set_option maxRecDepth 100000 in
theorem card_D : Fintype.card {b : Fin 6 → Bool // D b} = 23 := by decide

theorem property (b : Fin 6 → Bool) (hD : D b) : IsThreshold (G b) ∧ (G b).Connected := by
  obtain ⟨f, hc⟩ := D_thr b hD
  refine ⟨⟨f, fun i => ?_⟩, ?_⟩
  · simpa only [G_adj] using hc i
  · obtain ⟨v, hv⟩ := hD
    have r : ∀ x : Fin 4, (G b).Reachable v x := by
      intro x
      by_cases hx : x = v
      · rw [hx]
      · exact SimpleGraph.Adj.reachable ((G_adj b v x).mpr ⟨Ne.symm hx, hv x hx⟩)
    exact ⟨fun x y => (r x).symm.trans (r y)⟩

end A005840D

open A005840D OMA.S_oeis_a005840

set_option maxRecDepth 100000 in
theorem OMA.disproof : ¬ (type_of% @OMA.S_oeis_a005840.main) := by
  intro h
  let emb (b : {b : Fin 6 → Bool // D b}) : {G : SimpleGraph (Fin 4) // IsThreshold G ∧ G.Connected} :=
    ⟨G b, property b b.property⟩
  have inj : Function.Injective emb := fun x y e => Subtype.ext (G_injective (congrArg Subtype.val e))
  have lb := Nat.card_le_card_of_injective emb inj
  rw [Nat.card_eq_fintype_card, card_D, h 4 (by decide)] at lb
  have impossible : ¬ 23 ≤ A285868 (4-1) := by decide
  exact impossible lb

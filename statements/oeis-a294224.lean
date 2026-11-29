import Mathlib

/-!
# Row lengths of the graph skewness triangle

Source: OEIS A294224, Eric W. Weisstein, October 25, 2017.
https://oeis.org/A294224
Formalization: @hristovassilev.
-/

namespace OMA.S_oeis_a294224

/-- A finite simple graph has a straight-line drawing in the plane whose vertices
are distinct, whose open edges contain no vertex, and whose distinct open edges
are disjoint. Fáry's theorem identifies this condition with planarity. -/
def planar {n : ℕ} (G : SimpleGraph (Fin n)) : Prop :=
  ∃ f : Fin n → (Fin 2 → ℝ), Function.Injective f ∧
    (∀ u v : Fin n, G.Adj u v → ∀ w : Fin n, f w ∉ openSegment ℝ (f u) (f v)) ∧
    (∀ u v s t : Fin n, G.Adj u v → G.Adj s t →
      ¬ ((u = s ∧ v = t) ∨ (u = t ∧ v = s)) →
      Disjoint (openSegment ℝ (f u) (f v)) (openSegment ℝ (f s) (f t)))

/-- The minimum number of edges removed to obtain a planar spanning subgraph. -/
noncomputable def skewness {n : ℕ} (G : SimpleGraph (Fin n)) : ℕ :=
  sInf {k : ℕ | ∃ H : SimpleGraph (Fin n),
    H ≤ G ∧ planar H ∧ (G.edgeSet \ H.edgeSet).ncard = k}

/-- Skewness values index each row starting at zero. Relabelling preserves
skewness, so labelled graphs give the same last index as isomorphism classes. -/
noncomputable def rowLength (n : ℕ) : ℕ :=
  sSup (Set.range (skewness (n := n))) + 1

theorem main : ∀ n : ℕ, 3 < n →
    rowLength n = 1 + (n - 4) * (n - 3) / 2 := by
  sorry

end OMA.S_oeis_a294224

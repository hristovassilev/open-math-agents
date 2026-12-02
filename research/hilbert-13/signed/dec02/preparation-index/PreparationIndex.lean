import Mathlib.FieldTheory.Galois.Basic
import Mathlib.GroupTheory.Index
import Mathlib.FieldTheory.Relrank

open IntermediateField
namespace HilbertPreparation

/-- The stabilizer index for a normal subgroup's orbit divides the transitive action's degree. -/
theorem normalOrbitIndexEq {G : Type*} [Group G] [Finite G] (U V : Subgroup G) [V.Normal] :
    U.relIndex (U ⊔ V) = U.relIndex V := by
  have l := Subgroup.relIndex_mul_relIndex (U ⊓ V) U (U ⊔ V) inf_le_left le_sup_left
  have r := Subgroup.relIndex_mul_relIndex (U ⊓ V) V (U ⊔ V) inf_le_right le_sup_right
  rw [Subgroup.inf_relIndex_left] at l
  rw [Subgroup.inf_relIndex_right, Subgroup.relIndex_sup_right] at r
  have eq := l.trans r.symm
  rw [mul_comm (U.relIndex V)] at eq
  have hn : 0 < V.relIndex U := (show 0 < Nat.card (U ⧸ V.subgroupOf U) from Nat.card_pos)
  exact Nat.eq_of_mul_eq_mul_left hn eq

/-- In a common normal closure, a disjoint fixed Galois auxiliary cover can unlock
the target only at a preparatory degree divisible by the whole target degree. -/
theorem preparationDegree {F L : Type*} [Field F] [Field L] [Algebra F L]
    [FiniteDimensional F L] [IsGalois F L]
    (M N E : IntermediateField F L) [IsGalois F M] [IsGalois F N]
    (independent : M ⊓ N = ⊥) (complete : M ≤ E ⊔ N) :
    Module.finrank F M ∣ Module.finrank F E := by
  let W := M.fixingSubgroup
  let V := N.fixingSubgroup
  let U := E.fixingSubgroup
  have hsup : V ⊔ W = ⊤ := by
    have h := (IsGalois.intermediateFieldEquivSubgroup (F := F) (E := L)).map_inf M N
    change (M ⊓ N).fixingSubgroup = W ⊔ V at h
    rw [independent, IntermediateField.fixingSubgroup_bot] at h
    rw [sup_comm]
    exact h.symm
  have hmeet : U ⊓ V ≤ W := by
    simpa only [IntermediateField.fixingSubgroup_sup] using IntermediateField.fixingSubgroup_antitone complete
  rw [IntermediateField.finrank_eq_fixingSubgroup_index, IntermediateField.finrank_eq_fixingSubgroup_index]
  change W.index ∣ U.index
  have h : W.relIndex V = W.index := by
    rw [← Subgroup.relIndex_sup_right V W, hsup, Subgroup.relIndex_top_right]
  have hdiv := Subgroup.relIndex_dvd_of_le_left V hmeet
  rw [Subgroup.inf_relIndex_right, h] at hdiv
  rw [← normalOrbitIndexEq U V] at hdiv
  exact hdiv.trans (Subgroup.relIndex_dvd_index_of_le le_sup_left)

/-- The point stabilizer of the auxiliary Galois orbit fixes the entire target
normal closure once the preparation sees none of that closure. -/
theorem normalClosure_unlocked {F L : Type*} [Field F] [Field L] [Algebra F L]
    [FiniteDimensional F L] [IsGalois F L]
    (A N E : IntermediateField F L) [IsGalois F N]
    (independent : E ⊓ normalClosure F A L = ⊥) (point : A ≤ E ⊔ N) :
    normalClosure F A L ≤ E ⊔ N := by
  let M := normalClosure F A L
  let W := M.fixingSubgroup
  let P := A.fixingSubgroup
  let V := N.fixingSubgroup
  let U := E.fixingSubgroup
  have : IsGalois F M := isGalois_iff.mpr ⟨Algebra.isSeparable_tower_bot_of_isSeparable F M L, inferInstance⟩
  have hsup : W ⊔ U = ⊤ := by
    have h := (IsGalois.intermediateFieldEquivSubgroup (F := F) (E := L)).map_inf E M
    change (E ⊓ M).fixingSubgroup = U ⊔ W at h
    rw [independent, IntermediateField.fixingSubgroup_bot] at h
    rw [sup_comm]
    exact h.symm
  have hfix : U ⊓ V ≤ P := by
    simpa only [IntermediateField.fixingSubgroup_sup] using IntermediateField.fixingSubgroup_antitone point
  have wp : W ≤ P := IntermediateField.fixingSubgroup_antitone (IntermediateField.le_normalClosure A)
  have core : U ⊓ V ≤ P.normalCore := by
    intro x hx g
    have hg : g ∈ W ⊔ U := hsup.symm ▸ Subgroup.mem_top g
    obtain ⟨w, hw, u, hu, rfl⟩ := Subgroup.mem_sup_of_normal_left.mp hg
    have hxu : u * x * u⁻¹ ∈ U := U.mul_mem (U.mul_mem hu hx.1) (U.inv_mem hu)
    have hxv : u * x * u⁻¹ ∈ V := (inferInstance : V.Normal).conj_mem x hx.2 u
    simpa only [mul_inv_rev, mul_assoc] using
      P.mul_mem (P.mul_mem (wp hw) (hfix ⟨hxu,hxv⟩)) (P.inv_mem (wp hw))
  have ha : A ≤ IntermediateField.fixedField P.normalCore := by
    calc
      A = IntermediateField.fixedField P := (IsGalois.fixedField_fixingSubgroup A).symm
      _ ≤ _ := IntermediateField.fixedField_antitone P.normalCore_le
  apply (IntermediateField.normalClosure_le_iff_of_normal.mpr ha).trans
  calc
    IntermediateField.fixedField P.normalCore ≤ IntermediateField.fixedField (U ⊓ V) :=
      IntermediateField.fixedField_antitone core
    _ = E ⊔ N := by rw [show U ⊓ V = (E ⊔ N).fixingSubgroup by rw [IntermediateField.fixingSubgroup_sup]]; exact IsGalois.fixedField_fixingSubgroup _

/-- If one point is recovered, the entire degree of its Galois closure divides
the preparatory degree. Neither the preparation nor the point field has to be Galois. -/
theorem point_preparation_degree {F L : Type*} [Field F] [Field L] [Algebra F L]
    [FiniteDimensional F L] [IsGalois F L]
    (A N E : IntermediateField F L) [IsGalois F N]
    (prior : E ⊓ normalClosure F A L = ⊥) (aux : normalClosure F A L ⊓ N = ⊥)
    (point : A ≤ E ⊔ N) : Module.finrank F (normalClosure F A L) ∣ Module.finrank F E := by
  let M := normalClosure F A L
  have : IsGalois F M := isGalois_iff.mpr ⟨Algebra.isSeparable_tower_bot_of_isSeparable F M L, inferInstance⟩
  exact preparationDegree M N E aux (normalClosure_unlocked A N E prior point)

/-- Degree product for a Galois auxiliary cover; the other field can be nonnormal. -/
theorem compositumDegreeProduct {F L : Type*} [Field F] [Field L] [Algebra F L]
    [FiniteDimensional F L] [IsGalois F L]
    (E N : IntermediateField F L) [IsGalois F N] :
    Module.finrank F ↥(E ⊔ N) * Module.finrank F ↥(E ⊓ N) =
      Module.finrank F E * Module.finrank F N := by
  let U := E.fixingSubgroup
  let V := N.fixingSubgroup
  have hinf := (IsGalois.intermediateFieldEquivSubgroup (F := F) (E := L)).map_inf E N
  change (E ⊓ N).fixingSubgroup = U ⊔ V at hinf
  simp only [IntermediateField.finrank_eq_fixingSubgroup_index, IntermediateField.fixingSubgroup_sup,
    hinf]
  change (U ⊓ V).index * (U ⊔ V).index = U.index * V.index
  rw [← Subgroup.relIndex_mul_index (inf_le_right : U ⊓ V ≤ V), Subgroup.inf_relIndex_right,
    ← normalOrbitIndexEq U V, ← Subgroup.relIndex_mul_index (le_sup_left : U ≤ U ⊔ V)]
  ac_rfl

/-- Exact price of the preparation. The final factor measures the excess in the
joint field of the preparation and the fixed auxiliary above the two splitting fields. -/
theorem point_preparation_exact {F L : Type*} [Field F] [Field L] [Algebra F L]
    [FiniteDimensional F L] [IsGalois F L]
    (A N E : IntermediateField F L) [IsGalois F N]
    (prior : E ⊓ normalClosure F A L = ⊥) (aux : normalClosure F A L ⊓ N = ⊥)
    (point : A ≤ E ⊔ N) :
    let M := normalClosure F A L
    Module.finrank F E = Module.finrank F M * Module.finrank F ↥(E ⊓ N) *
      (M ⊔ N).relfinrank (E ⊔ N) := by
  let M := normalClosure F A L
  let r := (M ⊔ N).relfinrank (E ⊔ N)
  change Module.finrank F E = Module.finrank F M * Module.finrank F ↥(E ⊓ N) * r
  have hm := compositumDegreeProduct M N
  rw [aux, IntermediateField.finrank_bot, mul_one] at hm
  have hle : M ⊔ N ≤ E ⊔ N := sup_le (normalClosure_unlocked A N E prior point) le_sup_right
  have ht := IntermediateField.finrank_bot_mul_relfinrank hle
  change Module.finrank F ↥(M ⊔ N) * r = _ at ht
  apply Nat.eq_of_mul_eq_mul_right (Module.finrank_pos (R := F) (M := N))
  rw [← compositumDegreeProduct E N, ← ht, hm]
  ac_rfl

/-- A fixed normal cover need not be disjoint from the target. Its overlap measures precisely
which target degrees the preparation supplies when their compositum contains the target. -/
theorem last_helper_degree {F L : Type*} [Field F] [Field L] [Algebra F L]
    [FiniteDimensional F L] [IsGalois F L]
    (M N E : IntermediateField F L) [IsGalois F N] (h : M ≤ E ⊔ N) :
    N.relfinrank M * Module.finrank F ↥(E ⊓ N) ∣ Module.finrank F E := by
  have prodM := compositumDegreeProduct M N
  have degM := IntermediateField.finrank_bot_mul_relfinrank
    (inf_le_right : N ⊓ M ≤ M)
  rw [IntermediateField.inf_relfinrank_right, inf_comm N M] at degM
  rw [← degM, mul_assoc, mul_comm (Module.finrank F ↥(M ⊓ N))] at prodM
  have hdM := Nat.eq_of_mul_eq_mul_right
    (Module.finrank_pos (R := F) (M := ↥(M ⊓ N))) prodM
  have incl : M ⊔ N ≤ E ⊔ N := sup_le h le_sup_right
  have ht := IntermediateField.finrank_bot_mul_relfinrank incl
  refine ⟨(M ⊔ N).relfinrank (E ⊔ N), ?_⟩
  apply Nat.eq_of_mul_eq_mul_right (Module.finrank_pos (R := F) (M := N))
  rw [← compositumDegreeProduct E N, ← ht, hdM]
  ac_rfl

#print axioms last_helper_degree
#print axioms point_preparation_degree
#print axioms point_preparation_exact
end HilbertPreparation

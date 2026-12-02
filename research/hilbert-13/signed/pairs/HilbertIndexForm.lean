import Mathlib

/-! Every nonconstant element of a separable extension of prime degree is
primitive. The evaluations of a polynomial of smaller positive degree at
different conjugate roots must consequently be distinct. -/

open Polynomial IntermediateField

namespace HilbertIndexForm

theorem separates {F L : Type*} [Field F] [Field L] [Algebra F L] {p T : F[X]}
    (irr : Irreducible p) (mon : p.Monic) (prime : p.natDegree.Prime)
    (pos : 0 < T.natDegree) (lt : T.natDegree < p.natDegree)
    {x y : L} (hx : aeval x p = 0) (hy : aeval y p = 0)
    (collision : aeval x T = aeval y T) : x = y := by
  classical
  have mp := minpoly.eq_of_irreducible_of_monic irr hx mon
  have ix : IsIntegral F x := ⟨p,mon,hx⟩
  let D := adjoin F ({x} : Set L)
  let : FiniteDimensional F D := adjoin.finiteDimensional ix
  have deg : (Module.finrank F D).Prime := by
    change (Module.finrank F (adjoin F {x})).Prime
    rwa [adjoin.finrank ix,← mp]
  let g : D := AdjoinSimple.gen F x
  let inc : D →ₐ[F] L := D.val
  have ig : inc g=x := rfl
  let root : {z // z ∈ (minpoly F x).aroots L} :=
    ⟨y,mem_aroots.mpr ⟨minpoly.ne_zero ix,mp ▸ hy⟩⟩
  let h : D →ₐ[F] L := (algHomAdjoinIntegralEquiv F ix).symm root
  have hg : h g=y := algHomAdjoinIntegralEquiv_symm_apply_gen F ix root
  let B := AlgHom.equalizer inc h
  have mem : aeval g T ∈ B := by
    change inc (aeval g T) = h (aeval g T)
    rwa [← aeval_algHom_apply,← aeval_algHom_apply,ig,hg]
  rcases (Subalgebra.isSimpleOrder_of_finrank_prime F D deg).eq_bot_or_eq_top B with bot|top
  · rw [bot,Algebra.mem_bot] at mem
    obtain ⟨c,hc⟩ := mem
    have spec : aeval x T=algebraMap F L c := by
      rw [← ig,aeval_algHom_apply,← hc,AlgHom.commutes]
    have root2 : aeval x (T-C c)=0 := by simp [spec]
    have nz : T-C c ≠ 0 := by
      intro eq
      rw [sub_eq_zero.mp eq,natDegree_C] at pos
      omega
    have lower := natDegree_le_of_dvd (minpoly.dvd F x root2) nz
    rw [← mp,natDegree_sub_C] at lower
    omega
  · have eq : inc=h := AlgHom.equalizer_eq_top.mp top
    exact ig.symm.trans ((congrArg (fun f : D →ₐ[F] L => f g) eq).trans hg)

/-- A separable monic polynomial of prime degree at least three becomes
reducible precisely when some positive-degree transform of smaller degree
takes the same value on two different roots. -/
theorem reducible_iff_collision {F L : Type*} [Field F] [Field L] [Algebra F L]
    [IsAlgClosed L] {p : F[X]} (mon : p.Monic) (sep : p.Separable)
    (prime : p.natDegree.Prime) (large : 3 ≤ p.natDegree) :
    ¬ Irreducible p ↔ ∃ T : F[X], 0 < T.natDegree ∧ T.natDegree < p.natDegree ∧
      ∃ x y : L, x ≠ y ∧ aeval x p=0 ∧ aeval y p=0 ∧ aeval x T=aeval y T := by
  classical
  constructor
  · intro hr
    have nu : ¬IsUnit p := not_isUnit_of_natDegree_pos p (by omega)
    obtain ⟨A,B,fact,nA,nB⟩ : ∃ A B, p = A*B ∧ ¬IsUnit A ∧ ¬IsUnit B := by
      by_contra! none
      exact hr (irreducible_iff.mpr ⟨nu,fun {a b} eq => or_iff_not_imp_left.mpr (none a b eq)⟩)
    have aN : A ≠ 0 := fun h => mon.ne_zero (by simp [fact,h])
    have bN : B ≠ 0 := fun h => mon.ne_zero (by simp [fact,h])
    have da : A∣p := ⟨B,fact⟩
    have db : B∣p := ⟨A,by rwa [mul_comm]⟩
    have pa := natDegree_pos_of_not_isUnit_of_dvd_monic mon nA da
    have pb := natDegree_pos_of_not_isUnit_of_dvd_monic mon nB db
    have sum : A.natDegree+B.natDegree=p.natDegree := by rw [fact,natDegree_mul aN bN]
    obtain ⟨T,dvd,long,short⟩ : ∃ T : F[X], T∣p ∧ 2 ≤ T.natDegree ∧ T.natDegree < p.natDegree := by
      by_cases h : 2 ≤ A.natDegree
      · exact ⟨A,da,h,by omega⟩
      · exact ⟨B,db,by omega,by omega⟩
    have size : Fintype.card (T.rootSet L)=T.natDegree :=
      card_rootSet_eq_natDegree (sep.of_dvd dvd) (IsAlgClosed.splits _)
    have : Nontrivial (T.rootSet L) := Fintype.one_lt_card_iff_nontrivial.mp (by omega)
    obtain ⟨x,y,ne⟩ := this.exists_pair_ne
    have hx := aeval_eq_zero_of_mem_rootSet x.property
    have hy := aeval_eq_zero_of_mem_rootSet y.property
    obtain ⟨q,eq⟩ := dvd
    exact ⟨T,by omega,short,x,y,fun h => ne (Subtype.ext h),
      by simp [eq,hx],by simp [eq,hy],hx.trans hy.symm⟩
  · rintro ⟨T,pos,lt,x,y,ne,hx,hy,same⟩ irr
    exact ne (separates irr mon prime pos lt hx hy same)

end HilbertIndexForm
#print axioms HilbertIndexForm.separates

#print axioms HilbertIndexForm.reducible_iff_collision

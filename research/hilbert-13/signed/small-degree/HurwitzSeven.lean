import Mathlib.Data.Fintype.Basic

/-! Finite certificate for the seven-letter obstruction to Hurwitz generation.
    A line code is the sum of the three distinct powers of two belonging to its points. -/
namespace Hilbert13.HurwitzSeven

abbrev Pt := Fin 7

def shift (x : Pt) : Pt := x + 1

def swap (a b x : Pt) : Pt :=
  if x = a then b else if x = b then a else x

def doubleSwap (a b c d x : Pt) : Pt := swap a b (swap c d x)

/-- One representative for each product of two disjoint transpositions. -/
def canonical (a b c d : Pt) : Bool :=
  a < b && c < d && a < c && b != c && b != d

def cubeAfterShift (t : Pt → Pt) : Bool :=
  let s := fun x => t (shift x)
  (List.finRange 7).all fun x => s (s (s x)) == x

def tripleCode (a b c : Pt) : Nat := 2 ^ a.val + 2 ^ b.val + 2 ^ c.val

/-- The two systems of seven triples are the translates of {0,1,3} and {0,-1,-3}. -/
def lineImage (neg : Bool) (t : Pt → Pt) (i : Pt) : Nat :=
  if neg then tripleCode (t i) (t (i + 6)) (t (i + 4))
  else tripleCode (t i) (t (i + 1)) (t (i + 3))

def preserves (t : Pt → Pt) (neg : Bool) : Bool :=
  let codes := (List.finRange 7).map (lineImage neg id)
  (List.finRange 7).all fun i => codes.contains (lineImage neg t i)

def admissible (a b c d : Pt) : Bool :=
  canonical a b c d && cubeAfterShift (doubleSwap a b c d)

set_option maxRecDepth 10000
set_option maxHeartbeats 8000000

theorem hurwitz_planes : ∀ (a b c d : Pt), admissible a b c d = true →
    (preserves (doubleSwap a b c d) false || preserves (doubleSwap a b c d) true) = true := by
  decide

theorem shift_preserves_both : preserves shift false = true ∧ preserves shift true = true := by
  decide

/-- This even three-cycle refutes containment of A₇ in either stabilizer. -/
def threeCycle (x : Pt) : Pt := swap 0 1 (swap 1 2 x)

theorem even_witness : preserves threeCycle false = false ∧
    preserves threeCycle true = false := by decide

/-- Counts canonical involutions attaining the (2,3,7) relations with this shift. -/
theorem admissible_count : ((List.finRange 7).flatMap fun a =>
    (List.finRange 7).flatMap fun b => (List.finRange 7).flatMap fun c =>
    (List.finRange 7).filter fun d => admissible a b c d).length = 14 := by decide

#print axioms hurwitz_planes
#print axioms shift_preserves_both
#print axioms even_witness
#print axioms admissible_count

end Hilbert13.HurwitzSeven

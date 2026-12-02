import Mathlib

/-! Finite certificates for the signed-septic affine construction.
The geometric use of the transverse point and the Galois descent are in README.md.
-/
namespace SepticAffine
def words : List Nat := [0, 14256, 23784, 27480, 23430, 15685, 26307, 27702, 14891, 22045, 25005, 20851, 12510, 3483, 2805, 1902]
def columns : List Nat := [0, 28512, 47568, 54960, 46860, 31370, 52614, 55404, 29782, 44090, 50010, 41702, 25020, 6966, 5610, 3804]
theorem incidenceCode :
    words.Nodup ∧ columns.Nodup ∧ words.length = 16 ∧ columns.length = 16 ∧
    (words.all fun x => words.all fun y => words.contains (x ^^^ y)) = true ∧
    (columns.all fun x => columns.all fun y => columns.contains (x ^^^ y)) = true := by decide

abbrev P := Fin 16
def s : P → P := ![0, 6, 13, 11, 15, 9, 2, 4, 7, 1, 10, 12, 8, 14, 5, 3]
def t : P → P := ![0, 3, 1, 2, 11, 8, 10, 9, 13, 14, 12, 15, 6, 5, 7, 4]
def lifted (v i : P) : P := ⟨(v.val ^^^ (s i).val) % 16, Nat.mod_lt _ (by decide)⟩

def act (v : P) (w : List Bool) : P := w.foldl (fun i b => if b then lifted v i else t i) 0

def relations (v : P) : Bool :=
  (act v [true, true, true, true, true, true, true] == act v []) &&
  (act v [true, true, true, true, true, false, false] == act v [false, true, true, false, true, true]) &&
  (act v [true, false, false, true, false, true, true, false] == act v [false, true, false, true, true, true, true])

theorem allComplementsTest : ∀ v : P, relations v = true ↔ v = 0 := by decide

def asMap (w : List Bool) (i : P) : P := w.foldl (fun j b => if b then s j else t j) i
theorem relationsHoldLinearly : ∀ i : P,
  asMap [true, true, true, true, true, true, true] i = asMap [] i ∧
  asMap [true, true, true, true, true, false, false] i = asMap [false, true, true, false, true, true] i ∧
  asMap [true, false, false, true, false, true, true, false] i = asMap [false, true, false, true, true, true, true] i := by decide

abbrev k := ZMod 251
def fiber : Fin 7 → k := ![25, 52, 129, 168, 198, 200, 232]
def rootDiff : Fin 7 → Fin 3 → k := ![![8, 171, 47], ![58, 88, 21], ![236, 175, 50], ![130, 195, 167], ![18, 137, 220], ![152, 61, 112], ![151, 177, 136]]
def f (r : k) := r^7 + r^3 + 7*r^2 + 10*r + 1
def fp (r : k) := 7*r^6 + 3*r^2 + 14*r + 10
theorem fiberCertificate : (∀ i, f (fiber i) = 0 ∧ fp (fiber i) ≠ 0) ∧
    (∀ (i j : Fin 7), fiber i = fiber j → i = j) ∧
    (∀ i (k : Fin 3), fp (fiber i) * rootDiff i k + fiber i ^ (3-k.val) = 0) := by decide

abbrev Line := Fin 7 × Fin 7 × Fin 7
def systems : Fin 15 → List Line := ![[(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)], [(0, 1, 2), (0, 3, 5), (0, 4, 6), (1, 3, 6), (1, 4, 5), (2, 3, 4), (2, 5, 6)], [(0, 1, 2), (0, 3, 6), (0, 4, 5), (1, 3, 4), (1, 5, 6), (2, 3, 5), (2, 4, 6)], [(0, 1, 3), (0, 2, 4), (0, 5, 6), (1, 2, 6), (1, 4, 5), (2, 3, 5), (3, 4, 6)], [(0, 1, 3), (0, 2, 5), (0, 4, 6), (1, 2, 4), (1, 5, 6), (2, 3, 6), (3, 4, 5)], [(0, 1, 3), (0, 2, 6), (0, 4, 5), (1, 2, 5), (1, 4, 6), (2, 3, 4), (3, 5, 6)], [(0, 1, 4), (0, 2, 3), (0, 5, 6), (1, 2, 5), (1, 3, 6), (2, 4, 6), (3, 4, 5)], [(0, 1, 4), (0, 2, 5), (0, 3, 6), (1, 2, 6), (1, 3, 5), (2, 3, 4), (4, 5, 6)], [(0, 1, 4), (0, 2, 6), (0, 3, 5), (1, 2, 3), (1, 5, 6), (2, 4, 5), (3, 4, 6)], [(0, 1, 5), (0, 2, 3), (0, 4, 6), (1, 2, 6), (1, 3, 4), (2, 4, 5), (3, 5, 6)], [(0, 1, 5), (0, 2, 4), (0, 3, 6), (1, 2, 3), (1, 4, 6), (2, 5, 6), (3, 4, 5)], [(0, 1, 5), (0, 2, 6), (0, 3, 4), (1, 2, 4), (1, 3, 6), (2, 3, 5), (4, 5, 6)], [(0, 1, 6), (0, 2, 3), (0, 4, 5), (1, 2, 4), (1, 3, 5), (2, 5, 6), (3, 4, 6)], [(0, 1, 6), (0, 2, 4), (0, 3, 5), (1, 2, 5), (1, 3, 4), (2, 3, 6), (4, 5, 6)], [(0, 1, 6), (0, 2, 5), (0, 3, 4), (1, 2, 3), (1, 4, 5), (2, 4, 6), (3, 5, 6)]]
def value (L : Line) : k := fiber L.1 * fiber L.2.1 * fiber L.2.2
def lineDiff (L : Line) (k : Fin 3) := rootDiff L.1 k * fiber L.2.1 * fiber L.2.2 +
  fiber L.1 * rootDiff L.2.1 k * fiber L.2.2 + fiber L.1 * fiber L.2.1 * rootDiff L.2.2 k
def theta (i : Fin 15) : k := ((systems i).map value).sum
def dtheta (i : Fin 15) (k : Fin 3) := ((systems i).map (fun l => lineDiff l k)).sum
def selected : Fin 3 → Fin 15 := ![0,3,4]
def shifts : Fin 3 → k := ![12,100,32]
def jac : Matrix (Fin 3) (Fin 3) k := fun i k => dtheta (selected i) k

set_option maxRecDepth 30000 in
set_option maxHeartbeats 2000000 in
theorem whereBranch : ∀ (i : Fin 15) (j : Fin 3), theta i = shifts j ↔ i = selected j := by decide

theorem transverse : jac.det = 69 := by
  rw [Matrix.det_fin_three]
  decide
def witnessMasks : Fin 3 → Nat := ![15685, 23784, 14256]
theorem residueIdentity : ∀ (i j : Fin 3), words.contains (witnessMasks i) = true ∧
    (witnessMasks i).testBit (selected j).val = decide (i = j) := by decide

end SepticAffine
#print axioms SepticAffine.incidenceCode
#print axioms SepticAffine.allComplementsTest
#print axioms SepticAffine.relationsHoldLinearly
#print axioms SepticAffine.fiberCertificate
#print axioms SepticAffine.whereBranch
#print axioms SepticAffine.transverse
#print axioms SepticAffine.residueIdentity

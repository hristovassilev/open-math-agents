"""Write the finite certificate from the incidence geometry and the exact fiber."""
import inspect
from pathlib import Path
from affine import *
from complements import s,t
linear=[0]
for v in V[1:]:
    if v not in linear:linear += [x^v for x in linear]
def reindex(g):
    return [linear.index(V[g[V.index(v)]]) for v in linear]
def vec(nums):return '!['+', '.join(map(str,nums))+']'
def lean_string(w):return '['+', '.join('true' if c=='s' else 'false' for c in w)+']'
pairs=[('sssssss',''),('ssssstt','tsstss'),('sttstsst','tstssss')]
F=Path('AffineCertificate.lean')
header='''import Mathlib

/-! Finite certificates for the signed-septic affine construction.
The geometric use of the transverse point and the Galois descent are in README.md.
-/
namespace SepticAffine
'''
header+='def words : List Nat := '+str(W)+'\ndef columns : List Nat := '+str(V)+'\n'
header+='''theorem incidenceCode :
    words.Nodup ∧ columns.Nodup ∧ words.length = 16 ∧ columns.length = 16 ∧
    (words.all fun x => words.all fun y => words.contains (x ^^^ y)) = true ∧
    (columns.all fun x => columns.all fun y => columns.contains (x ^^^ y)) = true := by decide

abbrev P := Fin 16
'''
header+='def s : P → P := '+vec(reindex(s))+'\ndef t : P → P := '+vec(reindex(t))+'\n'
header+='''def lifted (v i : P) : P := ⟨(v.val ^^^ (s i).val) % 16, Nat.mod_lt _ (by decide)⟩

def act (v : P) (w : List Bool) : P := w.foldl (fun i b => if b then lifted v i else t i) 0

def relations (v : P) : Bool :=
  '''+' &&\n  '.join('(act v '+lean_string(u)+' == act v '+lean_string(w)+')' for u,w in pairs)+'''

theorem allComplementsTest : ∀ v : P, relations v = true ↔ v = 0 := by decide

def asMap (w : List Bool) (i : P) : P := w.foldl (fun j b => if b then s j else t j) i
theorem relationsHoldLinearly : ∀ i : P,
  '''+' ∧\n  '.join('asMap '+lean_string(u)+' i = asMap '+lean_string(w)+' i' for u,w in pairs)+''' := by decide

abbrev k := ZMod 251
'''
header+='def fiber : Fin 7 → k := '+vec(roots)+'\n'
# Explicit inverse derivative weights, verified without modular division.
dX=[[(-r**k*pow((7*r**6+3*r*r+14*r+10)%p,-1,p))%p for k in (3,2,1)] for r in roots]
header+='def rootDiff : Fin 7 → Fin 3 → k := '+vec([vec(r) for r in dX])+'\n'
header+='''def f (r : k) := r^7 + r^3 + 7*r^2 + 10*r + 1
def fp (r : k) := 7*r^6 + 3*r^2 + 14*r + 10
theorem fiberCertificate : (∀ i, f (fiber i) = 0 ∧ fp (fiber i) ≠ 0) ∧
    (∀ (i j : Fin 7), fiber i = fiber j → i = j) ∧
    (∀ i (k : Fin 3), fp (fiber i) * rootDiff i k + fiber i ^ (3-k.val) = 0) := by decide

abbrev Line := Fin 7 × Fin 7 × Fin 7
'''
header+='def systems : Fin 15 → List Line := '+vec(['['+', '.join('('+', '.join(map(str,L))+')' for L in P)+']' for P in pos])+'\n'
header+='''def value (L : Line) : k := fiber L.1 * fiber L.2.1 * fiber L.2.2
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
'''
header+='def witnessMasks : Fin 3 → Nat := '+vec(basis)+'\n'
header+='''theorem residueIdentity : ∀ (i j : Fin 3), words.contains (witnessMasks i) = true ∧
    (witnessMasks i).testBit (selected j).val = decide (i = j) := by decide

end SepticAffine
#print axioms SepticAffine.incidenceCode
#print axioms SepticAffine.allComplementsTest
#print axioms SepticAffine.relationsHoldLinearly
#print axioms SepticAffine.fiberCertificate
#print axioms SepticAffine.whereBranch
#print axioms SepticAffine.transverse
#print axioms SepticAffine.residueIdentity
'''
F.write_text(header)

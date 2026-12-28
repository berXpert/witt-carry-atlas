import Std

namespace Chapter14.Incidence

abbrev F := Fin 3
abbrev V := F × F × F

def seven : List V := [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1)]

def binary (x : F) : Bool := x == 0 || x == 1

theorem support : seven.Nodup ∧ seven.length = 7 ∧
    ∀ x y z : F, (x,y,z) ∈ seven ↔
      (x,y,z) ≠ (0,0,0) ∧ binary x ∧ binary y ∧ binary z := by decide

def scale (a : F) (v : V) : V := (a*v.1,a*v.2.1,a*v.2.2)
def add (v w : V) : V := (v.1+w.1,v.2.1+w.2.1,v.2.2+w.2.2)

theorem distinct : ∀ p ∈ seven, ∀ q ∈ seven, ∀ a : F, scale a p = q → p = q := by decide

def onLine (n p : V) : Bool :=
  n.1*p.1 + n.2.1*p.2.1 + n.2.2*p.2.2 == 0

def weight (n : V) := seven.countP (onLine n)

/-- The six lines are x=0, y=0, z=0, x=y, x=z, y=z. -/
def normals : List V := [(1,0,0),(0,1,0),(0,0,1),(1,2,0),(1,0,2),(0,1,2)]

theorem six : normals.Nodup ∧ normals.length = 6 ∧
    ∀ n ∈ normals, n ≠ (0,0,0) ∧ weight n = 3 := by decide

theorem cover : ∀ x y z : F, ∃ n ∈ normals, onLine n (x,y,z) := by decide

/-- All 26 nonzero normals, without assuming projective normalization. -/
theorem upper : ∀ x y z : F, (x,y,z) ≠ (0,0,0) → weight (x,y,z) ≤ 3 := by decide

theorem optimal (p : V) : ∃ n, n ≠ (0,0,0) ∧ onLine n p ∧ weight n = 3 ∧
    ∀ m : V, m ≠ (0,0,0) → weight m ≤ weight n := by
  obtain ⟨n,mem,inc⟩ := cover p.1 p.2.1 p.2.2
  obtain ⟨nz,w⟩ := six.2.2 n mem
  exact ⟨n,nz,inc,w,fun m h => w.symm ▸ upper m.1 m.2.1 m.2.2 h⟩

/- A surviving representative u spans the selected forms modulo the center p. -/
set_option maxHeartbeats 2000000 in
theorem quotient_check : ∀ x y z : F, (x,y,z) ≠ (0,0,0) →
    ∃ n ∈ normals, onLine n (x,y,z) ∧
      ∃ u ∈ seven, onLine n u ∧ (∀ a : F, scale a (x,y,z) ≠ u) ∧
        ∀ q ∈ seven, onLine n q →
          ∃ a b : F, q = add (scale a (x,y,z)) (scale b u) := by decide

/-- These are all the weight-three lines up to nonzero scaling. -/
theorem heavy_iff : ∀ x y z : F, weight (x,y,z) = 3 ↔
    (x,y,z) ∈ normals ∨ scale 2 (x,y,z) ∈ normals := by decide

theorem projective_normals : ∀ p ∈ normals, ∀ q ∈ normals, ∀ a : F,
    scale a p = q → p = q := by decide

/-- Three distinct selected forms can be left unqueried after every nonzero
    reply, using a single surviving direction in the quotient. -/
theorem discard (p : V) (hp : p ≠ (0,0,0)) :
    ∃ u ∈ seven, (∀ a : F, scale a p ≠ u) ∧
      ∃ kept : List V, kept.Nodup ∧ kept.length = 3 ∧
        ∀ q ∈ kept, q ∈ seven ∧ ∃ a b : F, q = add (scale a p) (scale b u) := by
  obtain ⟨n,hn,_,u,hu,_,nz,h⟩ := quotient_check p.1 p.2.1 p.2.2 hp
  refine ⟨u,hu,nz,seven.filter (onLine n),?_,?_,?_⟩
  · exact support.1.filter _
  · rw [← List.countP_eq_length_filter]
    exact (six.2.2 n hn).2
  · intro q hq
    obtain ⟨mem,inc⟩ := List.mem_filter.mp hq
    exact ⟨mem,h q mem inc⟩

#print axioms support
#print axioms distinct
#print axioms six
#print axioms cover
#print axioms upper
#print axioms optimal
#print axioms quotient_check
#print axioms heavy_iff
#print axioms projective_normals
#print axioms discard

end Chapter14.Incidence

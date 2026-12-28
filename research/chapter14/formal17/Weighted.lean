import Plane

namespace Chapter14.Weighted
open Incidence

/-- The first component distinguishes a second coordinate carrying the same form. -/
abbrev Label := Bool × V

/-- Use natural-number parity before reduction. In particular 111 is doubled. -/
def odd (p : V) := (p.1.val + p.2.1.val + p.2.2.val) % 2 == 1
def labels (allCopies : Bool) : List Label :=
  seven.map (fun p => (false,p)) ++
    (seven.filter (fun p => allCopies || odd p)).map (fun p => (true,p))

def selected (mode : Bool) (n : V) :=
  (labels mode).filter (fun q => onLine n q.2)

def target (mode : Bool) : Nat := if mode then 6 else 5

theorem copies : seven.filter odd = [(1,0,0),(0,1,0),(0,0,1),(1,1,1)] := by decide

theorem data : ∀ mode : Bool,
    (labels mode).Nodup ∧ (labels mode).length = (if mode then 14 else 11) ∧
    (∀ q ∈ labels mode, q.2 ∈ seven) ∧
    (∀ p ∈ seven, (false,p) ∈ labels mode) := by
  intro mode
  cases mode <;> decide

theorem multiplicity : ∀ mode : Bool,
    (∀ p ∈ seven, (labels mode).countP (fun q => q.2 == p) ≤ 2) ∧
    (labels mode).countP (fun q => q.2 == (1,0,0)) = 2 := by decide

/-- All six C14.137 lines achieve the weighted target in both modes. -/
theorem attain : ∀ mode : Bool, ∀ n ∈ normals,
    (selected mode n).length = target mode := by decide

set_option maxHeartbeats 1000000 in
theorem bound : ∀ mode : Bool, ∀ x y z : F, (x,y,z) ≠ (0,0,0) →
    (selected mode (x,y,z)).length ≤ target mode := by decide

/-- The maximum through every nonzero center, including centers off the support. -/
theorem maximum (mode : Bool) (p : V) :
    ∃ n, n ≠ (0,0,0) ∧ onLine n p ∧ (selected mode n).length = target mode ∧
      ∀ m : V, m ≠ (0,0,0) → (selected mode m).length ≤ (selected mode n).length := by
  obtain ⟨n,hn,inc⟩ := cover p.1 p.2.1 p.2.2
  have eq := attain mode n hn
  refine ⟨n,(six.2.2 n hn).1,inc,eq,?_⟩
  intro m hm
  rw [eq]
  exact bound mode m.1 m.2.1 m.2.2 hm

/-- The omitted coordinates are distinct as labels. Modulo the center
    all their forms lie in the direction of the surviving label (false,u). -/
theorem quotient (mode : Bool) (p : V) (hp : p ≠ (0,0,0)) :
    ∃ n ∈ normals, onLine n p ∧ (selected mode n).Nodup ∧
      (selected mode n).length = target mode ∧
      ∃ u : V, (false,u) ∈ selected mode n ∧ (∀ a : F, scale a p ≠ u) ∧
        ∀ q ∈ selected mode n, q ∈ labels mode ∧
          ∃ a b : F, q.2 = add (scale a p) (scale b u) := by
  obtain ⟨n,hn,inc,u,hu,huLine,nz,rep⟩ := quotient_check p.1 p.2.1 p.2.2 hp
  obtain ⟨nd,_,base,first⟩ := data mode
  refine ⟨n,hn,inc,nd.filter _,attain mode n hn,u,?_,nz,?_⟩
  · exact List.mem_filter.mpr ⟨first u hu,huLine⟩
  · intro q hq
    obtain ⟨mem,line⟩ := List.mem_filter.mp hq
    exact ⟨mem,rep q.2 (base q mem) line⟩

/-- Arithmetic counts for the prescribed strategy. No minimax assumption. -/
theorem counts : ∀ mode : Bool, ∀ n ∈ normals,
    let h := (labels mode).length + 1
    let left := (selected mode n).length
    (2*h-4, h-2, h-left, left-2) =
      if mode then (26,13,9,4) else (20,10,7,3) := by
  intro mode n hn
  dsimp only
  rw [(data mode).2.1, attain mode n hn]
  cases mode <;> decide

#print axioms copies
#print axioms data
#print axioms multiplicity
#print axioms attain
#print axioms bound
#print axioms maximum
#print axioms quotient
#print axioms counts

end Chapter14.Weighted

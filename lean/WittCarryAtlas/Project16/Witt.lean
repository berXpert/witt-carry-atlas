import WittCarryAtlas.Project16.Local

/-! Cut ranks, a decoder and the minimum number of projected coordinates. -/
noncomputable section
namespace WittCarryAtlas.Project16
open Independence Module Polynomial

variable {p n j s : ℕ} [Fact p.Prime] {I : Type}

def select (p : ℕ) [Fact p.Prime] (degrees : I → ℕ) :
    (ZMod p)[X] →ₗ[ZMod p] (I → ZMod p) :=
  LinearMap.pi (fun i => lcoeff _ (degrees i))

def Independent (p n : ℕ) [Fact p.Prime] (degrees : I → ℕ) :=
  LinearIndependent (ZMod p) (select p degrees ∘ (row (n:=n)))

theorem recover {d : I → ℕ} (h : Independent p n d) :
    ∃ D : (I → ZMod p) →ₗ[ZMod p] (ZMod p)[X],
      ∀ x ∈ Submodule.span (ZMod p) (Set.range (row (p:=p) (n:=n))),
        D (select p d x) = x :=
  inverse_on_span _ h

theorem minimum [Fintype I] {d : I → ℕ} (h : Independent p n d) :
    p^n ≤ Fintype.card I := by
  have e := Submodule.finrank_le (Submodule.span (ZMod p)
    (Set.range (select p d ∘ (row (n:=n)))))
  rw [finrank_span_eq_card h,finrank_pi] at e
  simpa [Digits,ZMod.card] using e

theorem line {d : I → ℕ} (h : Independent p (j+s) d) :
    rankAt (ZMod p) (row (p:=p) (n:=j+s)) (Probes16.join (j:=j) (s:=s)) = p^j ∧
    rankAt (ZMod p) (select p d ∘ row) (Probes16.join (j:=j) (s:=s)) = p^j := by
  have hi : Function.Injective (fun u : Digits p j => Probes16.join u (0 : Digits p s)) := by
    intro x y e
    funext i
    simpa [Probes16.join] using congrFun e ⟨i.val,by omega⟩
  have e := preserved (select p d) (g:=row) h Probes16.join (0 : Digits p s) hi
  simpa [Digits,Probes16.Words,ZMod.card] using e

end WittCarryAtlas.Project16

import WittCarryAtlas.EarlySite16.Move

/-! After both sites the last suffix digit enters only linearly. -/
noncomputable section
namespace WittCarryAtlas.EarlySite16
open Module Probes16
variable {p j s : ℕ} [Fact p.Prime] {I J : Type}

def afterBoth (L : Words p j → Words p s → Option I → ZMod p)
    (R : Words p j → Words p s → Option J → ZMod p)
    (u : Words p j × Option I × Option J) (y : Words p s) :=
  L u.1 y u.2.1 * R u.1 y u.2.2

def tailMap : ((Words p s → ZMod p) × ZMod p) →ₗ[ZMod p] (Words p (s+1) → ZMod p) where
  toFun u y := u.1 (fun i => y i.castSucc) + u.2*y (Fin.last s)
  map_add' u v := by funext y; simp; ring
  map_smul' c u := by funext y; simp; ring

theorem tail_mem (r : J → ℕ) (hr : ∀ i, r i < j+(s+1))
    (x : Words p j) (i : Option J) :
    (fun y => block p j (s+1) r x y i) ∈ LinearMap.range tailMap := by
  cases i with
  | none => exact ⟨(fun _ => 1,0),by funext y; simp [tailMap,block]⟩
  | some i =>
    let k := r i
    let c := if k = j+s then (-1 : ZMod p)^(j+(s+1)-k) else 0
    refine ⟨(fun u => col (pad u : Words p (s+1)) k x,c),?_⟩
    funext y
    let z : Words p (s+1) := pad (fun a : Fin s => y a.castSucc)
    have hk : k < j+(s+1) := hr i
    have eq (a : Fin (s+1)) (ha : a.val < s) : y a = z a := by simp [z,pad,ha]
    change col z k x + c*y (Fin.last s) = col y k x
    symm
    apply sub_eq_iff_eq_add'.mp
    rw [difference x y z k hk (by intro a ha; exact eq a (by omega))]
    by_cases h : k = j+s
    ·
      have hlast : (⟨k-j,by omega⟩ : Fin (s+1)) = Fin.last s := by apply Fin.ext; simp; omega
      have hz : z (Fin.last s) = 0 := by simp [z,pad]
      simp only [Probes16.join,dif_neg (show ¬ k < j by omega),hlast,hz,sub_zero,c,if_pos h]
    · by_cases he : k < j
      · simp [Probes16.join,he,c,h]
      · simp only [Probes16.join,dif_neg he,c,if_neg h,zero_mul]
        rw [eq _ (by simp; omega),sub_self,mul_zero]

theorem late (p j s : ℕ) [Fact p.Prime] (l : I → ℕ) (r : J → ℕ)
    (hl : ∀ i, l i < j) (hr : ∀ i, r i < j+(s+1)) :
    rk (afterBoth (block p j (s+1) l) (block p j (s+1) r)) ≤ p^s+1 := by
  unfold rk
  refine (Submodule.finrank_mono ?_).trans
    ((LinearMap.finrank_range_le (tailMap (p:=p) (s:=s))).trans ?_)
  · apply Submodule.span_le.mpr
    rintro _ ⟨⟨x,i,k⟩,rfl⟩
    obtain ⟨c,hc⟩ := early (s:=s+1) l hl x i
    change (fun y => block p j (s+1) l x y i * block p j (s+1) r x y k) ∈ LinearMap.range tailMap
    simp only [hc]
    exact Submodule.smul_mem _ c (tail_mem r hr x k)
  · simp [Module.finrank_prod,Words,ZMod.card]

end WittCarryAtlas.EarlySite16

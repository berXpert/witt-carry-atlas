import WittCarryAtlas.High16.CompanionDepth
import WittCarryAtlas.Companion16.Tree

/-! Realizing the abstract paired-depth tree by actual ternary words. -/
noncomputable section
namespace WittCarryAtlas.High16
open Witt Ternary Companion16

variable {w : List (ZMod 3)} {m : ℕ}

def delaySign (w : List (ZMod 3)) (m : ℕ) := (B w).coeff (2*m)

def depths (w : List (ZMod 3)) (m : ℕ) : Depths :=
  let b := delaySign w m
  ⟨m, (A (w++[0,-b,-b])).natTrailingDegree, (A (w++[0,b,b,0])).natTrailingDegree⟩

def extend (w : List (ZMod 3)) (m : ℕ) (fast : Bool) :=
  let b := delaySign w m
  w++[0,if fast then -b else b]

def walk (w : List (ZMod 3)) (m : ℕ) : List Bool → List (ZMod 3)
  | [] => w
  | fast::rest => walk (extend w m fast) (2*m) rest

theorem Tie.branch (h : Tie w m) (hd : (depths w m).d < 8*m) (hg : (depths w m).g < 8*m)
    (fast : Bool) :
    Tie (extend w m fast) (2*m) ∧
    depths (extend w m fast) (2*m) = (depths w m).branch fast := by
  let b := delaySign w m
  have hn : b ≠ 0 := h.second.coeff_ne_zero
  have hb : IsSign b := sq_eq_one_iff.mp (ZMod.pow_card_sub_one_eq_one hn)
  have ne : b ≠ -b := (show ∀ c : ZMod 3, c ≠ 0 → c ≠ -c by decide) _ hn
  cases fast with
  | true =>
    obtain ⟨t,eq⟩ := h.child (neg_sign hb)
    refine ⟨t,?_⟩
    have hsign : delaySign (extend w m true) (2*m) = -b := eq
    have tr := h.descending_depth (neg_sign hb) hd
    rcases h.exchange (neg_sign hb) with ⟨_,_,reset⟩ | ⟨contra,_⟩
    · simp only [depths,hsign,Depths.branch,if_true,Depths.fast]
      change Depths.mk _ _ _ = Depths.mk _ _ _
      exact congrArg₂ (Depths.mk (2*m)) tr reset
    · exact (ne contra.symm).elim
  | false =>
    obtain ⟨t,eq⟩ := h.child hb
    refine ⟨t,?_⟩
    have hsign : delaySign (extend w m false) (2*m) = b := eq
    have tr := h.companion_depth hb hg
    rcases h.exchange hb with ⟨contra,_⟩ | ⟨_,reset,_⟩
    · exact (ne contra).elim
    · simp only [depths,hsign,Depths.branch,Bool.false_eq_true,if_false,Depths.slow]
      exact congrArg₂ (Depths.mk (2*m)) reset tr

theorem Tie.follow (h : Tie w m) (hd : (depths w m).d < 8*m) (hg : (depths w m).g < 8*m)
    (path : List Bool) :
    Tie (walk w m path) (2^path.length*m) ∧
    depths (walk w m path) (2^path.length*m) = (depths w m).follow path := by
  induction path generalizing w m with
  | nil => simp [walk,Depths.follow,h]
  | cons fast rest ih =>
    obtain ⟨t,eq⟩ := h.branch hd hg fast
    have small := (depths w m).below [fast] h.pos hd hg
    change ((depths w m).branch fast).d < 8*((depths w m).branch fast).r ∧
      ((depths w m).branch fast).g < 8*((depths w m).branch fast).r at small
    rw [← eq] at small
    rw [walk,List.length_cons,pow_succ,Nat.mul_assoc,Depths.follow,← eq]
    exact ih t small.1 small.2

/-- At a balanced root, complementing all branch choices exchanges the orders. -/
theorem Tie.mirror (h : Tie w m) (hd : (depths w m).d < 8*m)
    (he : (depths w m).d = (depths w m).g) (path : List Bool) :
    (depths (walk w m path) (2^path.length*m)).swap =
      depths (walk w m (path.map (!·))) (2^path.length*m) := by
  have hg : (depths w m).g < 8*m := he ▸ hd
  have hs : (depths w m).swap = depths w m := by
    generalize depths w m = x at he ⊢
    cases x with
    | mk r d g => change d = g at he; rw [he]; rfl
  have ht := (h.follow hd hg (path.map (!·))).2
  rw [List.length_map] at ht
  rw [(h.follow hd hg path).2,ht,Depths.tree_swap,hs]

end WittCarryAtlas.High16

import Std

/-! Abstract iteration of the two branch rules for companion depths. -/
namespace WittCarryAtlas.Companion16

structure Depths where
  r : Nat
  d : Nat
  g : Nat
deriving DecidableEq

namespace Depths

def swap (x : Depths) : Depths := ⟨x.r,x.g,x.d⟩
def fast (x : Depths) : Depths := ⟨2*x.r,8*x.r+x.d,14*x.r⟩
def slow (x : Depths) : Depths := ⟨2*x.r,14*x.r,8*x.r+x.g⟩
def branch (x : Depths) (b : Bool) := if b then x.fast else x.slow

def follow (x : Depths) : List Bool → Depths
  | [] => x
  | b::bs => follow (x.branch b) bs

theorem branch_swap (x : Depths) (b : Bool) :
    (x.branch b).swap = x.swap.branch (!b) := by cases b <;> rfl

theorem tree_swap (x : Depths) (bs : List Bool) :
    (x.follow bs).swap = x.swap.follow (bs.map (!·)) := by
  induction bs generalizing x with
  | nil => rfl
  | cons b bs ih => rw [follow,List.map_cons,follow,ih,branch_swap]

theorem scale (x : Depths) (bs : List Bool) :
    (x.follow bs).r = 2^bs.length*x.r := by
  induction bs generalizing x with
  | nil => simp [follow]
  | cons b bs ih =>
    rw [follow,ih,List.length_cons,Nat.pow_succ,Nat.mul_assoc]
    cases b <;> rfl

def deficits (x : Depths) : Int × Int := (8*(x.r:Int)-x.d,8*(x.r:Int)-x.g)

theorem fast_deficits (x : Depths) :
    x.fast.deficits = (x.deficits.1,2*(x.r:Int)) := by
  apply Prod.ext <;> simp [fast,deficits] <;> omega

theorem slow_deficits (x : Depths) :
    x.slow.deficits = (2*(x.r:Int),x.deficits.2) := by
  apply Prod.ext <;> simp [slow,deficits] <;> omega

theorem repeat_fast (x : Depths) (k : Nat) :
    (x.follow (List.replicate k true)).deficits.1 = x.deficits.1 := by
  induction k generalizing x with
  | zero => rfl
  | succ k ih => rw [List.replicate_succ,follow,ih]; simp [branch,fast_deficits]

theorem repeat_slow (x : Depths) (k : Nat) :
    (x.follow (List.replicate k false)).deficits.2 = x.deficits.2 := by
  induction k generalizing x with
  | zero => rfl
  | succ k ih => rw [List.replicate_succ,follow,ih]; simp [branch,slow_deficits]

theorem below (x : Depths) (bs : List Bool) (hr : 0 < x.r)
    (hd : x.d < 8*x.r) (hg : x.g < 8*x.r) :
    (x.follow bs).d < 8*(x.follow bs).r ∧ (x.follow bs).g < 8*(x.follow bs).r := by
  induction bs generalizing x with
  | nil => exact ⟨hd,hg⟩
  | cons b bs ih =>
    rw [follow]
    apply ih <;> cases b <;> simp [branch,fast,slow] <;> omega

end Depths
end WittCarryAtlas.Companion16

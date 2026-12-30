import Stops

namespace Chapter15.Joint
open Chapter15.Increments

structure State where
  r : Nat
  p : Nat
  delta : Nat
  t : Nat

def start (h : Nat) : State :=
  ⟨27*B h, a h + 85*B h + E h, 3*B h + E h, 18*B h - E h + third h⟩

def advance (s : State) : State :=
  ⟨27*s.r, s.p + 81*s.r + 3*s.delta, 3*s.delta, 23*s.r - 3*s.delta + s.t⟩

def triple (h : Nat) : Nat → State
  | 0 => start h
  | i+1 => advance (triple h i)

def Valid (s : State) :=
  0 < s.delta ∧ 3*s.delta < s.r ∧ 3*s.p ≤ 11*s.r ∧
  3*s.r + s.delta < s.p ∧ s.p < 3*s.r + s.delta + s.t ∧ s.t < s.r

theorem initial {h : Nat} (hh : 1 ≤ h) : Valid (start h) := by
  have := prefix_bounds hh
  have := restart_bound h
  have := third_bound hh
  have := scale_low hh
  unfold Valid start
  dsimp
  omega

theorem step {s : State} (hs : Valid s) : Valid (advance s) := by
  unfold Valid at *
  unfold advance
  dsimp
  omega

theorem invariant {h : Nat} (hh : 1 ≤ h) (i : Nat) : Valid (triple h i) := by
  induction i with
  | zero => exact initial hh
  | succ i ih => exact step ih

theorem scale_three (h : Nat) : B (h+3) = 27*B h := by
  rw [scale (h+2), scale (h+1), scale h]
  omega

theorem triple_scale (h i : Nat) : (triple h i).r = B (h+3+3*i) := by
  induction i with
  | zero => exact (scale_three h).symm
  | succ i ih =>
    rw [show h+3+3*(i+1) = h+3+3*i+3 by omega, scale_three, ← ih]
    rfl

def offset (h : Nat) : Nat → Nat
  | 0 => 0
  | 1 => first h
  | 2 => second h
  | 3 => third h
  | n+4 =>
    let s := triple h (n/3)
    if n%3 = 0 then s.p - 2*s.r else 2*s.r + s.t

theorem repeat_offset (h i : Nat) : offset h (3*i+5) = offset h (3*i+6) := by
  rw [offset, offset]
  simp only [show (3*i+1)%3 ≠ 0 by omega, show (3*i+2)%3 ≠ 0 by omega, if_false,
    show (3*i+1)/3 = i by omega, show (3*i+2)/3 = i by omega]

theorem long_bound {h : Nat} (hh : 1 ≤ h) (n : Nat) :
    3 * offset h (n+4) ≤ 5 * B (h+n+3) := by
  have hs := invariant hh (n/3)
  unfold Valid at hs
  have he := triple_scale h (n/3)
  rw [offset]
  split
  · rw [show h+n+3 = h+3+3*(n/3) by omega, ← he]
    omega
  · have hl := scale_mono (h := h+3+3*(n/3)+1) (g := h+n+3) (by omega)
    rw [scale, ← he] at hl
    omega

theorem other_bound {h v : Nat} (hh : 1 ≤ h) (hv : 2 ≤ v) :
    3 * offset h v ≤ 5 * B (h+v-1) := by
  match v with
  | 0 | 1 => omega
  | 2 =>
    rw [offset, show h+2-1 = h+1 by omega, scale]
    have := second_bound hh
    omega
  | 3 =>
    rw [offset, show h+3-1 = h+2 by omega, scale (h+1), scale]
    have := third_bound hh
    omega
  | n+4 =>
    rw [show h+(n+4)-1 = h+n+3 by omega]
    exact long_bound hh n

end Chapter15.Joint

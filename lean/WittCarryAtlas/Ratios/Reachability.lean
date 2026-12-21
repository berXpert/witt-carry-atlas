import WittCarryAtlas.Ratios.Programs
import WittCarryAtlas.Ratios.Itinerary
import WittCarryAtlas.Ratios.PrefixTree

/-! # Every central rational admits a finite legal block program -/
namespace WittCarryAtlas.Ratios.Descent

variable {P : ℚ → Prop} {x y : ℚ} {h i : ℕ} {e : Bool} {a b : ℤ}
set_option maxHeartbeats 1000000

theorem four_empty (hp : Closed P) (hb : 0 < b) (ho : ¬2 ∣ b) (ih : Smaller P b) :
    ¬∃ a, S P b 4 a := by
  intro hs
  obtain ⟨⟨a,ha,he⟩,hu⟩ := four_top hp hb ih hs
  obtain ⟨tail,hl,hw⟩ := walk_exists (Q := S P b 4)
    (fun _ hz => four_step hp hb ih hz) he 15
  have hall : Walk (S P b 4) b a (true::tail) := ⟨ha,hw⟩
  obtain ⟨⟨m,r,A,B,D⟩,_,ht,l,s,heq⟩ := coverage tail hl
  rw [heq] at hall
  obtain ⟨z,hz,hlo,hhi⟩ := hall.locate hb (fun t h => ⟨h.1.1.1.le,hu t h⟩) l m s
  exact row_excludes hp hb ho ih hz ht hlo hhi

theorem Closed.all_bases (hp : Closed P) (hb : 0 < b) : Base P b :=
  base_induction hp (fun _ hz ho ih => four_empty hp hz ho ih) b hb

theorem Closed.central (hp : Closed P) (hx : Central x) : P x := by
  by_contra h
  have hd : (0:ℤ) < x.den := by exact_mod_cast x.den_pos
  apply hp.all_bases hd 0 x.num
  simpa only [pow_zero,mul_one,frac,Int.cast_natCast,Rat.num_div_den] using
    (show Bad P x from ⟨hx,h⟩)

theorem program_exists (hx : Central x) : ∃ p, Legal p x :=
  reachable_closed.central hx

end WittCarryAtlas.Ratios.Descent

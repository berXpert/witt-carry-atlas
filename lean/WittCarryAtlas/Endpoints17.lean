import Std

/-!
Twelve-digit certificate. Naturals display the ternary words as decimal
strings, so digit 1 and digit 2 remain visible. The 80 literals below
are the sorted union of the first two columns in the witness table.
No claim about completeness of the external arithmetic scan is assumed
by the Lean kernel or established in this file.
-/
namespace WittCarryAtlas.Endpoints17

/-- Append n digits of 1 or 2, reading the n low bits of i most significant first. -/
def appendBits (start i : Nat) : Nat → Nat
  | 0 => start
  | n+1 => 10 * appendBits start (i / 2) n + 1 + i % 2

def decode (i : Nat) : Nat :=
  appendBits (if i < 512 then 120 else 210) i 9

def family := (List.range 1024).map decode

def extras : Nat → List Nat
  | 120122 => [112121,211212]
  | 120211 => [122121,221211,222111]
  | 120212 => [121122,122121,221211]
  | 210121 => [112122,211212]
  | 210122 => [112121,112122,211212,212211,212212,221212]
  | 210211 => [112121,121121,121122,122121,122212,211121,211211,221121,221211,221212]
  | _ => []

def vulnerable (w : Nat) : Bool :=
  let a := w / 1000000
  let b := w % 1000000
  if a / 100 % 10 != a / 10 % 10 then
    (extras a).contains b
  else
    [111211,111212,121121,212212,222121,222122].contains b ||
      (a / 10 == 21011 && [211122,211211].contains b) ||
      (a / 10 == 21022 && b == 122111)

def census : List Nat :=
  [120111111211, 120111111212, 120111121121, 120111212212, 120111222121,
   120111222122, 120112111211, 120112111212, 120112121121, 120112212212,
   120112222121, 120112222122, 120122112121, 120122211212, 120211122121,
   120211221211, 120211222111, 120212121122, 120212122121, 120212221211,
   120221111211, 120221111212, 120221121121, 120221212212, 120221222121,
   120221222122, 120222111211, 120222111212, 120222121121, 120222212212,
   120222222121, 120222222122, 210111111211, 210111111212, 210111121121,
   210111211122, 210111211211, 210111212212, 210111222121, 210111222122,
   210112111211, 210112111212, 210112121121, 210112211122, 210112211211,
   210112212212, 210112222121, 210112222122, 210121112122, 210121211212,
   210122112121, 210122112122, 210122211212, 210122212211, 210122212212,
   210122221212, 210211112121, 210211121121, 210211121122, 210211122121,
   210211122212, 210211211121, 210211211211, 210211221121, 210211221211,
   210211221212, 210221111211, 210221111212, 210221121121, 210221122111,
   210221212212, 210221222121, 210221222122, 210222111211, 210222111212,
   210222121121, 210222122111, 210222212212, 210222222121, 210222222122]

set_option maxRecDepth 100000 in
set_option maxHeartbeats 10000000 in
theorem exact_filter : family.filter vulnerable = census := by decide +kernel

theorem census_length : census.length = 80 := by decide

theorem exact_iff (w : Nat) (hw : w ∈ family) :
    vulnerable w = true ↔ w ∈ census := by
  rw [← exact_filter, List.mem_filter]
  exact ⟨fun h => ⟨hw,h⟩, And.right⟩

theorem indexed_iff (i : Fin 1024) :
    vulnerable (decode i.val) = true ↔ decode i.val ∈ census :=
  exact_iff _ (List.mem_map.mpr ⟨i.val,List.mem_range.mpr i.isLt,rfl⟩)

set_option maxRecDepth 10000 in
set_option maxHeartbeats 2000000 in
theorem census_distinct : census.Nodup := by decide +kernel

end WittCarryAtlas.Endpoints17

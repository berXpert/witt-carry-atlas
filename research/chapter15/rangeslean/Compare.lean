import Formula

open Chapter15.Ranges

-- A finite translation check. No theorem depends on this program.
def main : IO Unit := do
  for k in [2:101] do
    let q : Rat := 3^k
    for h in [1:k] do
      let p := q * (z k h + 6)
      IO.println s!"{k} {h} {p.num} {p.den}"

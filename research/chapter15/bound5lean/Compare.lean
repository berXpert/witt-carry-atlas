import Joint

open Chapter15.Joint

def main : IO Unit := do
  for k in [2:14] do
    for h in [1:k] do
      IO.println s!"{k} {h} {k-h} {degree h (k-h)}"

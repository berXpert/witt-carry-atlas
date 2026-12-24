import Prefix
import Lean.Util.CollectAxioms

/-! Check every kernel declaration in the five imported manuscript modules,
including auxiliaries and declarations absent from the selected axiom reports. -/

open Lean

run_cmd do
  let env ← getEnv
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  for mod in [`Universal, `Sharp, `Quotient, `Interpolation, `Prefix] do
    let some idx := env.getModuleIdx? mod | throwError "Missing module {mod}"
    let data := env.header.moduleData[idx.toNat]!
    if data.constants.isEmpty then throwError "No declarations in {mod}"
    let mut thms := 0
    for c in data.constants do
      if c.isAxiom then throwError "New axiom {c.name}"
      if c.isTheorem then thms := thms + 1
      for ax in ← collectAxioms c.name do
        unless allowed.contains ax do
          throwError "{c.name} depends on unapproved axiom {ax}"
    logInfo m!"{mod} passes with {data.constants.size} kernel declarations including {thms} theorem declarations"

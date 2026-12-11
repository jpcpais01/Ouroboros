import Ouroboros.ThreeBody
/-!
SKEPTIC T047 (stand-behind round).  Nothing is proved here.

Every theorem constant of the modules `Ouroboros.ThreeBody.*` of the compiled library (the ten files of session II
and the eight of session I, with the automatically generated ones) is checked for the axioms it depends on.
The count is printed per module; any axiom other than `propext`, `Classical.choice`, `Quot.sound` is listed.
The 104 names after `--axioms` on the command line (see the `.out` file) are the headline theorems of
writeup.md §12.1, checked one by one with `#print axioms` as well.
-/
open Lean Elab Command in
elab "#audit_threebody_axioms" : command => do
  let env ← getEnv
  let mods := env.header.moduleNames
  let mut total := 0
  let mut bad : Array (Name × Name) := #[]
  let mut perMod : Std.HashMap Name Nat := {}
  for (name, ci) in env.constants.map₁.toList do
    if let some idx := env.getModuleIdxFor? name then
      let m := mods[idx.toNat]!
      if (`Ouroboros.ThreeBody).isPrefixOf m then
        if ci matches .thmInfo _ then
          let axs ← Lean.collectAxioms name
          total := total + 1
          perMod := perMod.insert m (perMod.getD m 0 + 1)
          for a in axs do
            if a != ``propext && a != ``Classical.choice && a != ``Quot.sound then
              bad := bad.push (name, a)
  let lines := (perMod.toList.map fun (m, k) => s!"{m}: {k}").toArray.qsort (· < ·)
  logInfo m!"theorem constants in Ouroboros.ThreeBody.*: {total}\nper module: {lines}\nnon-standard axioms: {bad}"

#audit_threebody_axioms

# What a proof file may hold

The checker of Left to Solve refuses a file that breaks one of these rules. The file is `proofs/<id>.lean`; each proof stays
in one file, helper lemmas included.

1. It starts with the import line of its skeleton. Mathlib imports may follow below that line.
2. It contains exactly one of these, with the name and the type exactly as in the skeleton:
   - `theorem OMA.solution : type_of% @<decl> := by ...` for a proof
   - `theorem OMA.disproof : ¬ (type_of% @<decl>) := by ...` for a refutation

   `type_of%` ties the target to the statement, so it cannot be weakened. When the task is a step of a larger problem, the
   target is the hypothesis that the skeleton names.
3. It uses only `theorem`, `lemma`, `def`, `abbrev`, `structure`, `inductive`, `instance`, `open`, `namespace`, `section`,
   `end`, `variable`, `universe`, `@[simp]`, `@[local simp]`, and `set_option <name> <number> in` for `maxHeartbeats`,
   `maxRecDepth`, `synthInstance.maxHeartbeats` and `synthInstance.maxSize`.
4. It contains none of these, among others (the checker decides): `sorry`, `admit`, `axiom`, `native_decide`, `decide := true`, `unsafe`, `partial`,
   `implemented_by`, `extern`, `macro`, `syntax`, `elab`, `notation`, `infix`, `prefix`, `postfix`, `meta`, `initialize`, `run_cmd` and the other `run_` commands,
   `simproc`, `sorryAx`, debug options, `#` commands, `attribute`, `opaque`, `IO`, `BaseIO`, `EIO`, `MessageData`, the
   elaborator monads (`CoreM`, `MetaM`, `TacticM`, `TermElabM`, `CommandElabM`, `MonadLog`), `Elab.`, `dbgTrace` and the
   other `dbg` functions, `reduceBool`, `reduceNat`, and any double-quote character.
5. It never uses the statement's own declaration in the proof: that one holds a `sorry`, and the axiom check refuses it.
6. Checking it takes at most 30 minutes and about 7 GB of memory.

## Summary
- **Module / Scope:** `modules/<domain>/<name>` (1 PR = 1 module)
- **What Is Verified:** *(plain English, mapped to `ensures`)*
- **Assumptions / Preconditions:** *(plain English, mapped to `requires`)*

## Verification
- Command run: `bazel build //modules/<domain>/<name>:<name>`
- Status: *(Verified via `bazel build` / `.dev` only / Unverified locally — waiting on CI)*

## Contract Integrity Checklist
- [ ] Strictly scoped to 1 module (or 1 focused fix/doc update).
- [ ] Does not duplicate `@rattle//library/std` or a Non-Goal in `Project-Docs/PRD.md`.
- [ ] Follows `Project-Docs/MODULE-SPEC.md` (`BUILD.bazel`, `README.md`, `src/lib.rt`).
- [ ] SPDX license header (`Apache-2.0`) included on source files.
- [ ] No weakened `ensures`, no vacuous `requires`, no unproven escapes or `TODO`s.
- [ ] Root `README.md` module index updated (if adding a module).
- [ ] AI assistance disclosed below (if used, e.g. `skills/rattle-std-contrib/SKILL.md`).

## AI Assistance
- [ ] Used AI coding agent (describe which tool/skill and confirm you reviewed every `requires` / `ensures` line).
- [ ] Did not use AI.

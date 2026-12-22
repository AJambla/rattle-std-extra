---
name: rattle-std-contrib
description: Contribute a formally verified, self-contained Rattle (.rt) module to rattle-std-extra using Bazel and AnTT. Use when designing, implementing, proving, repairing, or reviewing a module PR in rattle-std-extra, ensuring strict contract integrity (no weakened ensures, no vacuous requires), proper MODULE-SPEC layout, and honest verification reporting.
---

# Rattle Std Extra — Verified Module Contributor Skill

Guide the developer through adding **one self-contained, formally verified Rattle module** to `rattle-std-extra` without duplicating existing work and without weakening mathematical contracts.

> Follow every gate in order. Do not skip a gate to move faster.

---

## Hard Guardrails (Never Violate)

1. **No weakened postconditions:** Never weaken, delete, or generalize an `ensures` clause to make a proof pass.
2. **No vacuous preconditions:** Never add `requires { false }`, impossible bounds, or artificial caps that hide real edge cases.
3. **No unverified escapes:** No unproven axioms, stubs, `TODO`s, or suppressed checks in a PR claiming completion.
4. **Contracts are locked during proof repair:** When a proof fails, change the implementation or helper lemmas first. If the spec itself appears buggy, **stop and explain the counterexample/edge case to the user**.
5. **Honest verification status:** Never claim a module is "verified" unless `bazel build //<package>:<name>` actually ran and exited 0. If running without x86-64 Linux / Bazel / Rattle, state clearly that verification was **not executed locally**.
6. **Zero fabrication:** Never invent Rattle syntax, `@rattle//library/std` paths, or AnTT tactics—inspect the pinned `anthropics/rattle` repo (`skills/rattle/SKILL.md` and `rattle/library/std`) whenever unsure.

---

## 5-Stage Gated Workflow

### Stage 1 — Scope Gate
Before writing any code:
- Confirm the request is **1 self-contained module** under a valid domain (`math`, `bits`, `slice`, `algo`, `collections`, `bytes`).
- Confirm it does **not** duplicate `@rattle//library/std`.
- Confirm it is **not** on the repo Non-Goals list (`Project-Docs/PRD.md`): no compiler forks, no `rattle-doctor` env checker, no `rattle-pm` package manager, no JSON parser (`rattle-json`), no benchmark suite (`rattle-bench`), no standalone agent harness (`Ratchet`).
- **If overlap exists:** stop immediately, tell the user what already covers it, and propose a non-overlapping alternative.

### Stage 2 — Contract Gate (Human Sign-Off First)
Draft and present to the user **before** grinding on proofs:
1. Plain-English summary of what the module guarantees.
2. Explicit list of edge cases (`len == 0`, `0`, `1`, `MIN`/`MAX` bounds, overflow).
3. Proposed `requires` and `ensures` contract sketch.
4. What is **intentionally not proved** (assumptions).

Wait for user confirmation if the contract has non-trivial tradeoffs or edge cases.

### Stage 3 — Scaffold Gate
Follow `Project-Docs/MODULE-SPEC.md` exactly:
```text
modules/<domain>/<name>/
├── BUILD.bazel      # `rattle_library` target named `<name>`
├── README.md        # What Is Verified, Assumptions, Public API, Rust vs. Rattle, Verify cmd
└── src/
    └── lib.rt       # SPDX Apache-2.0 header + contracts + implementation + proofs
```
Keep edits scoped strictly to `modules/<domain>/<name>/` (and the root `README.md` index table when ready). Never modify `.github/workflows/`.

### Stage 4 — Verification Gate
Use Bazel (not `cargo`):

1. **Fast incremental loop:**
   ```bash
   bazel run //modules/<domain>/<name>:<name>.dev
   # Focus on one failing function:
   bazel run //modules/<domain>/<name>:<name>.dev -- --only <fn_name>
   ```
2. **Proof-repair classification (on any failure):**
   - Syntax / `BUILD.bazel` wiring → fix `.rt` or `deps`.
   - Type / borrow / lifetime error → fix ownership before proofs.
   - Missing invariant / lemma → add a small helper lemma or tighten loop invariant.
   - Spec mismatch / counterexample → stop and ask the user (do **not** weaken `ensures`).
3. **Anti-loop rule:** After **3 consecutive failed attempts** on the same proof obligation with no new insight, stop and report:
   - Exact failing function and diagnostic
   - What you tried
   - 2 most likely root causes
   - Question for the user
4. **Authoritative gate:**
   ```bash
   bazel build //modules/<domain>/<name>:<name>
   ```
   Confirm full exit 0 with AnTT proof discharge before claiming verification passed.

### Stage 5 — Spec-Audit & PR Gate
Before finishing, perform a fresh self-audit:
- Re-read every `requires` / `ensures` line: does it honestly prove what `README.md` claims?
- Check that no unrelated files, CI configs, or other modules were modified.
- Check SPDX header (`Apache-2.0`) is present.
- Provide the contributor a concise PR summary containing:
  - Module name & domain
  - Verified properties (plain English)
  - Assumptions / preconditions
  - Exact verification command & status (`Verified via bazel build` / `.dev only` / `Unverified — run in Devcontainer/CI`)
  - Reminder to disclose AI assistance in the PR description per `Project-Docs/CONTRIBUTING.md`.

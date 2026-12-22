# `Agent.md` — AI Coding Agent Operating Manual (`rattle-std-extra`)

> This document defines **mandatory rules** for any AI coding agent (Claude Code, Cursor, Codex, Antigravity, etc.) working inside `rattle-std-extra`.  
> **Precedence:** Safety & Contract Integrity rules in this file override speed, convenience, or user shortcuts.

---

## 1. Mission & Context

`rattle-std-extra` is a community-maintained collection of small, reusable, formally verified **Rattle** (`.rt`) modules built with **Bazel** and proved with **AnTT** (predicative Cartesian cubical type theory).

Your job as an agent is to help contributors:
1. Design clear, faithful `requires` / `ensures` contracts.
2. Implement clean, idiomatic `.rt` code.
3. Discharge proofs cleanly through the real Bazel + AnTT toolchain.
4. Keep every PR strictly scoped to **one self-contained module** with zero cheating.

---

## 2. Hard Rules — Contract Integrity (Zero Cheating)

You MUST NEVER bypass or game formal verification to make a build pass:

1. **NO Weakening Postconditions:** Do NOT weaken, delete, or generalize an `ensures` clause just to make a proof easier. If a contract appears unprovable or wrong, **stop and explain the mathematical/spec mismatch to the human**.
2. **NO Vacuous Preconditions:** Do NOT add contradictory or overly narrow `requires` clauses (e.g., `requires { false }` or impossible bounds) to make obligations trivially true.
3. **NO Unverified Escapes / Stubs:** Do NOT introduce unproven axioms, `sorry`/admit equivalents, unsafe casts without a valid proof obligation, or `TODO` placeholders in code submitted for merge.
4. **NO Silently Editing Contracts During Proof Repair:** When fixing a proof failure, treat `requires` and `ensures` as **locked spec**. Change the implementation or proof script first; only propose a contract change explicitly in a separate note for human review.
5. **NO Modifying Unrelated Modules or CI:** Keep edits strictly inside the target module directory (plus registration in `BUILD.bazel` / index docs if required). Never weaken `.github/workflows/` checks.

---

## 3. Repository Workflow (Real Rattle + Bazel Commands)

Rattle uses **Bazel** (not `cargo`). Verify exact rule names against the pinned `anthropics/rattle` commit in the repo root.

| Step | Command | Purpose |
| :--- | :--- | :--- |
| Fast dev check (whole package) | `bazel run //<package>:<name>.dev` | Incremental development & proof feedback loop |
| Fast dev check (single function) | `bazel run //<package>:<name>.dev -- --only <fn_name>` | Focused iteration on one failing proof |
| Full build + AnTT proof discharge | `bazel build //<package>:<name>` | **Authoritative verification gate** (must pass before claiming done) |

> **Rule:** Never claim a module is "verified" or "passing" based solely on reading code or running a partial `--only` check. Always report the actual output of `bazel build //<package>:<name>`.

If you are running on a machine without x86-64 Linux / Bazel / Rattle installed (e.g., native Windows), state clearly that verification was **not executed locally** and instruct the contributor to run inside the repo's Devcontainer / Codespaces or push to draft PR CI.

---

## 4. Step-by-Step Protocol for Adding a Module

1. **Check Scope & Overlap First**
   - Confirm the module is NOT already in `@rattle//library/std` and NOT on the Non-Goals list in `Project-Docs/PRD.md`.
   - Confirm the module fits the **"1 PR = 1 self-contained verified module"** rule.
2. **Design the Spec Before Implementation**
   - Write the plain-English purpose, edge cases, `requires`, and `ensures` contract first.
   - Ask the human to sanity-check the contract *before* spending lots of cycles proving it.
3. **Scaffold Following `MODULE-SPEC.md`**
   - Create `modules/<domain>/<name>/` with `BUILD.bazel`, `src/lib.rt`, `README.md`, and `examples/` (or test target per repo convention).
4. **Iterate with `.dev` Runner**
   - Fix borrow-checker/type errors first.
   - Discharge proof obligations one function at a time using `-- --only <fn_name>`.
5. **Run Full Verification Gate**
   - Execute `bazel build //modules/<domain>/<name>:<name>`.
   - Record the exact command and result in the PR description.
6. **Self-Audit Before Handing Off**
   - Re-read your `requires` and `ensures` lines with fresh eyes: *Would a reviewer agree this actually proves what the README claims?*
   - Verify no unrelated files were touched.
   - Fill out the PR checklist from `CONTRIBUTING.md`.

---

## 5. Error-Handling & Proof-Repair Rules

When a Rattle/AnTT proof fails:
1. Read the **exact** compiler/AnTT diagnostic—do not guess.
2. Classify the failure:
   - **Syntax / Bazel wiring error** → fix `.rt` syntax or `BUILD.bazel` `deps`.
   - **Rust-like type / borrow / lifetime error** → fix ownership/borrowing before touching proofs.
   - **Missing lemma / arithmetic invariant** → add a small helper lemma or tighten loop invariant.
   - **Spec mismatch / edge case bug** → fix the implementation, OR pause and ask the human if the contract itself has a bug (e.g., overflow at `u64::MAX`, empty slice `len == 0`).
3. **Anti-Loop Rule:** If the same proof obligation fails 3 consecutive attempts with no new insight, stop retrying blindly. Summarize:
   - The exact failing function & goal
   - What you tried
   - The 2 most likely root causes
   - Ask the human for guidance or a lemma hint.

---

## 6. Communication Style for Agents
- Keep explanations crisp, direct, and grounded in compiler output.
- Always distinguish clearly between:
  - **Verified by `bazel build` (AnTT discharged)**
  - **Checked via `.dev` only**
  - **Unverified / needs CI or Linux container**
- Never fabricate Rattle syntax, standard library paths, or AnTT tactics—if unsure, inspect the pinned `anthropics/rattle` repo (`skills/rattle/SKILL.md` and `rattle/library/std`) directly.

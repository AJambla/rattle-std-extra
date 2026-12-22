# Contributing to `rattle-std-extra`

Thank you for helping build a clean, reusable, formally verified standard-library extension for **Rattle**.

Our golden rule: **1 PR = 1 self-contained verified module** (with its contract, proof, README, and passing CI).

---

## 1. Quick Start

### Recommended Environment (Linux / macOS / Windows)
Because Rattle currently targets **x86-64 Linux** with **Bazel**, the easiest path is:
- **GitHub Codespaces** (click *Code → Codespaces → Create codespace on main*), or
- **VS Code Dev Containers** (Docker Desktop required).

### Verify a Module Locally
```bash
# Fast incremental loop while writing code & proofs
bazel run //modules/<domain>/<name>:<name>.dev

# Focus on a single function
bazel run //modules/<domain>/<name>:<name>.dev -- --only <fn_name>

# Authoritative verification gate (full AnTT proof discharge)
bazel build //modules/<domain>/<name>:<name>
```

---

## 2. How to Contribute a New Module (5 Steps)

1. **Pick or Propose a Module**
   - Browse open issues labeled `good first issue` or `module-proposal`.
   - Or open a `New Module` issue first so maintainers can check overlap with `@rattle//library/std` and other community repos (see Non-Goals in `Project-Docs/PRD.md`).
2. **Agree on the Contract First**
   - Sketch the plain-English purpose, edge cases, `requires`, and `ensures` clauses in the issue or a draft PR.
3. **Create the Module**
   - Place it under `modules/<domain>/<name>/` following `Project-Docs/MODULE-SPEC.md`.
   - Optional: use the repo's AI Agent Skill (`skills/rattle-std-contrib/SKILL.md`) with Claude Code, Cursor, Codex, or Antigravity.
4. **Verify Locally & Push**
   - Ensure `bazel build //modules/<domain>/<name>:<name>` passes completely.
   - Register the module in the root `README.md` index table.
5. **Open a Pull Request**
   - Complete the PR checklist below.
   - Wait for green GitHub Actions CI + a maintainer **spec review**.

---

## 3. Contract Integrity Policy (Non-Negotiable)

Every PR is reviewed for **specification honesty**:
- **No weakened `ensures`:** Do not weaken postconditions to get past AnTT.
- **No vacuous `requires`:** Do not add impossible preconditions (e.g., `requires { false }`) or arbitrary caps that hide real edge cases.
- **No unproven escapes:** No unproven axioms, stubs, or `TODO`s in merged modules.
- **Disclose AI assistance:** Using AI agents with `skills/rattle-std-contrib/SKILL.md` is welcome—just note it in the PR description and double-check every `requires`/`ensures` line yourself.

---

## 4. Pull Request Checklist

- [ ] Scope is strictly 1 module (or 1 focused fix/doc update).
- [ ] Module does not duplicate `@rattle//library/std` or a repo Non-Goal.
- [ ] Directory follows `Project-Docs/MODULE-SPEC.md` (`BUILD.bazel`, `src/lib.rt`, `README.md`).
- [ ] SPDX license header (`Apache-2.0`) included on source files.
- [ ] `bazel build //modules/<domain>/<name>:<name>` passes (paste result or link green CI).
- [ ] `requires` and `ensures` contracts honestly match the README claims (no vacuous/weakened specs).
- [ ] Root `README.md` module table updated.

---

## 5. Review Expectations
Because **CI verifies the proofs**, maintainers primarily review:
1. **Spec honesty** — does the contract actually say what users expect?
2. **Edge cases** — empty inputs, zero, `MAX`/`MIN` integer boundaries, overflow.
3. **Readability** — clear naming, concise docs, clean Rust-vs-Rattle comparison note.

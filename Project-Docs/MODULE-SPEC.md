# Module Specification — `MODULE-SPEC.md`

> Every module merged into `rattle-std-extra` must meet this specification so users can trust its contracts and contributors know exactly what "done" looks like.

---

## 1. Required Directory Layout

```text
modules/<domain>/<name>/
├── BUILD.bazel          # Defines `rattle_library` target named `<name>`
├── README.md            # Purpose, public API, contract summary, Rust-vs-Rattle note, example
└── src/
    └── lib.rt           # Implementation + `requires` / `ensures` contracts + proofs
```

Optional (encouraged for non-trivial modules):
- `examples/` — minimal runnable example demonstrating the verified API.
- `proofs/` — separated helper lemmas if `src/lib.rt` grows large.

### Naming Conventions
- `<domain>`: lowercase singular category (`math`, `bits`, `slice`, `algo`, `collections`, `bytes`).
- `<name>`: lowercase `snake_case` matching the Bazel target name (e.g., `modules/algo/binary_search/` → target `//modules/algo/binary_search:binary_search`).

---

## 2. Quality Rubric (All 5 Must Pass)

| Dimension | Requirement |
| :--- | :--- |
| **1. Scope & Originality** | Single clear responsibility; not already in `@rattle//library/std`; not on the PRD Non-Goals list. |
| **2. Contract Honesty** | `requires` is as weak as genuinely needed; `ensures` faithfully captures the intended behavior (not just "doesn't panic"). |
| **3. Edge-Case Coverage** | Contracts explicitly handle empty slices (`len == 0`), `0`, `1`, and integer bounds (`MIN` / `MAX`) where applicable. |
| **4. Proof Completeness** | Full `bazel build` passes with AnTT proof discharge. Zero unproven axioms, stubs, or suppressed checks. |
| **5. Documentation** | `README.md` explains *what* is proved, *what is NOT proved* (assumptions), and shows a concise usage snippet. |

---

## 3. Required `README.md` Template for Modules

```markdown
# `<domain>::<name>`

**One-line summary:** What this module does.

## What Is Verified
- List each guaranteed property in plain English (mapped 1:1 to `ensures`).

## Assumptions / Preconditions
- List what callers must satisfy (mapped 1:1 to `requires`).

## Public API
| Function | Summary | Verified Property |
| :--- | :--- | :--- |
| `fn_name(...)` | ... | ... |

## Rust vs. Rattle
Briefly explain what would normally be a runtime `assert!`, `Option` check, or unit test in Rust, and how the contract moves that guarantee to compile time in Rattle.

## Verify
```bash
bazel build //modules/<domain>/<name>:<name>
```
```

---

## 4. `BUILD.bazel` Skeleton

> *Note: Confirm exact rule load path and attribute names against the pinned `anthropics/rattle` commit during Phase 0.*

```python
load("@rattle//bazel:rules.bzl", "rattle_library")

# Rattle auto-discovers src/, specs/, and proofs/ in this package directory.
rattle_library(
    name = "<name>",
    deps = [
        "@rattle//library/std",
    ],
)
```

---

## 5. Module Lifecycle Badges (Optional, for Root `README.md`)
- **`verified`** — merged, full AnTT proof discharge passing in CI.
- **`draft`** — proposal accepted, PR in progress.
- **`needs-spec-review`** — contract drafted, awaiting maintainer sign-off before proof work.

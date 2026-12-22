# Architecture — `rattle-std-extra`

> **Goal:** A clean, flat, Bazel-native monorepo where every verified module is isolated, independently buildable, and automatically checked by CI.

---

## 1. Repository Layout (Target)

```text
rattle-std-extra/
├── AGENTS.md                       # Short root pointer to Project-Docs/Agent.md (auto-discovered by agents)
├── LICENSE                         # Apache-2.0
├── README.md                       # Project pitch, quickstart, module index
├── MODULE.bazel / WORKSPACE        # Pinned @rattle commit SHA + Bazel config (Phase 0)
├── Project-Docs/
│   ├── PRD.md                      # Vision, scope, non-goals, KPIs
│   ├── Agent.md                    # Strict AI agent operating manual
│   ├── ARCHITECTURE.md             # This file
│   ├── ROADMAP.md                  # Phased growth plan (Phase 0 → Phase 4)
│   ├── CONTRIBUTING.md             # Human + AI contributor workflow
│   ├── MODULE-SPEC.md              # Standard contract, proof, and doc spec per module
│   └── SKILL-PLAN.md               # Architecture of the industry-grade contributor skill
├── skills/
│   └── rattle-std-contrib/
│       └── SKILL.md                # Drop-in AI Agent Skill for contributors
├── .devcontainer/
│   ├── Dockerfile                  # x86-64 Linux + Bazel + pinned Rattle toolchain
│   └── devcontainer.json           # One-click GitHub Codespaces / VS Code container
├── .github/
│   ├── workflows/
│   │   └── verify.yml              # CI: full `bazel build` proof discharge + hygiene checks
│   ├── ISSUE_TEMPLATE/
│   │   ├── new-module.yml          # Propose a verified module (`good first issue` ready)
│   │   └── spec-review.yml         # Report a weak/incorrect contract
│   └── PULL_REQUEST_TEMPLATE.md    # Enforces contract-integrity checklist
└── modules/
    ├── math/                       # Checked arithmetic, saturating ops, integer sqrt, gcd/lcm
    ├── bits/                       # Bit ops, masks, popcount helpers, alignment/power-of-two
    ├── slice/                      # Verified slice helpers, prefix sums, partitioning
    ├── algo/                       # Binary search, sorting helpers, bounds queries
    ├── collections/                # Ring buffer, bounded stack/queue, bitset
    └── bytes/                      # Endianness conversions, checksums (e.g., CRC), framing
```

---

## 2. Dependency Rules (Anti-Spaghetti Architecture)

To keep builds fast and modules reusable for external consumers (and future `rattle-pm` users):

```mermaid
flowchart TD
    STD["@rattle//library/std"] --> T0["Tier 0: math, bits"]
    STD --> T1["Tier 1: slice, bytes"]
    T0 --> T1
    T0 --> T2["Tier 2: algo, collections"]
    T1 --> T2
```

- **Strict acyclicity:** No circular dependencies between domains or modules.
- **Minimal dependencies:** A module should depend only on `@rattle//library/std` unless reusing a lower-tier verified module genuinely simplifies its proof.
- **One target per module:** Each module under `modules/<domain>/<name>/` has its own `BUILD.bazel` using `rattle_library` (verify exact rule attribute names against the pinned `anthropics/rattle` commit in Phase 0).

---

## 3. Target Verification Flow (Bazel + AnTT)

```mermaid
flowchart LR
    DEV["Contributor / Agent writes\ncontract + src/lib.rt"] --> FAST["Fast loop:\nbazel run //modules/d/n:n.dev\n(-- --only fn)"]
    FAST --> FULL["Full gate:\nbazel build //modules/d/n:n\n(AnTT proof discharge)"]
    FULL --> PR["Draft / Ready PR"]
    PR --> CI["GitHub Actions CI\n(x86-64 Linux + Bazel cache)"]
    CI --> REVIEW["Human Spec Review\n(audit requires/ensures diff)"]
    REVIEW --> MERGE["Merged into main"]
```

### Why Human Review Focuses on `requires` / `ensures`
- **AnTT + Bazel CI** already proves that the code *matches* its contract down to the target model.
- **Human maintainers** therefore spend 90% of review time on the highest-leverage question: *Does the contract honestly match what the module claims to do, with no vacuous preconditions or missing edge cases?*

---

## 4. Reproducibility Strategy
- Pin `anthropics/rattle` by exact **git commit SHA** (not `main` or `HEAD`).
- Store Bazel toolchain versions inside `.devcontainer/Dockerfile` and `.github/workflows/verify.yml` so local devcontainer and CI run the exact same environment.
- Keep `modules/` free of compiler forks or private patches so modules remain portable if the ecosystem consolidates around a community fork.

---

## 5. Security & Trust Boundaries
- Never accept pre-built binaries committed to git.
- Never allow PRs to weaken CI scripts (`.github/workflows/`) alongside module PRs—CI changes must be reviewed in isolated maintainer PRs.
- All modules must carry an SPDX license header matching the repo license (`Apache-2.0`).

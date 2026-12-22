# `rattle-std-extra`

A community-maintained collection of small, reusable, formally verified **Rattle** (`.rt`) modules built with **Bazel** and proved with **AnTT**.

> **Status:** Phase 0 (Foundation). Upstream [`anthropics/rattle`](https://github.com/anthropics/rattle) is an unmaintained research preview targeting **x86-64 Linux**.

## Quick Start

1. Open this repo in **GitHub Codespaces** or **VS Code Dev Containers** (`.devcontainer/` installs Bazelisk as `bazel` on Ubuntu x86-64).
2. Upstream `anthropics/rattle` is pinned in [MODULE.bazel](MODULE.bazel).
3. Verify a module:
   ```bash
   # Fast incremental loop
   bazel run //modules/<domain>/<name>:<name>.dev
   bazel run //modules/<domain>/<name>:<name>.dev -- --only <fn_name>

   # Authoritative verification gate (full AnTT proof discharge)
   bazel build //modules/<domain>/<name>:<name>
   ```

## Verified Modules

| Module | Domain | Status | Summary |
| :--- | :--- | :--- | :--- |
| [`checked_math`](modules/math/checked_math/README.md) | `math` | `pending-ci` | Overflow-checked `u64` add, sub, mul with exact `Some`/`None` contracts |
| [`gcd`](modules/math/gcd/README.md) | `math` | `pending-ci` | Iterative Euclidean `gcd` and overflow-safe `lcm` for `u64` |
| [`align_up`](modules/bits/align_up/README.md) | `bits` | `pending-ci` | Power-of-two predicate and overflow-safe `align_down` / `align_up` |
| [`binary_search`](modules/algo/binary_search/README.md) | `algo` | `pending-ci` | Overflow-safe binary search on sorted `&[u64]` slices |
| [`bounded_stack`](modules/collections/bounded_stack/README.md) | `collections` | `pending-ci` | Fixed-capacity LIFO stack preserving `len <= capacity` |

## Contributing (Humans & AI Agents)

Our rule: **1 PR = 1 self-contained verified module** with an honest `requires` / `ensures` contract and passing CI.

- Read [Project-Docs/CONTRIBUTING.md](Project-Docs/CONTRIBUTING.md) and [Project-Docs/MODULE-SPEC.md](Project-Docs/MODULE-SPEC.md).
- AI coding agents must follow [AGENTS.md](AGENTS.md) / [Project-Docs/Agent.md](Project-Docs/Agent.md) and use [skills/rattle-std-contrib/SKILL.md](skills/rattle-std-contrib/SKILL.md).

## Project Docs

- [PRD.md](Project-Docs/PRD.md) — Goals, scope, non-goals, KPIs
- [ARCHITECTURE.md](Project-Docs/ARCHITECTURE.md) — Repo layout, dependency tiers, CI flow
- [ROADMAP.md](Project-Docs/ROADMAP.md) — Step-by-step plan (Phase 0 → Phase 4)
- [SKILL-PLAN.md](Project-Docs/SKILL-PLAN.md) — Contributor skill design & evaluation plan

## License

[Apache-2.0](LICENSE)

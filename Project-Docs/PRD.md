# Product Requirements Document (PRD) — `rattle-std-extra`

> **Status:** Draft v0.1  
> **Owner:** Project Maintainers  
> **License (planned):** Apache-2.0 (matching `anthropics/rattle`)  
> **Target Ecosystem:** [Rattle](https://github.com/anthropics/rattle) (research preview, x86-64 Linux, Bazel + AnTT)

---

## 1. Problem Statement

Anthropic released **Rattle** on December 17, 2026 as an unmaintained, open-source research preview: a Rust-like, dependently typed systems language whose functions carry `requires` / `ensures` contracts checked by the **AnTT** proof assistant down to x86-64 Linux machine code.

Because the upstream repo is frozen (not accepting community PRs) and ships only minimal `core` / `alloc` / `std` primitives plus a few large demos, developers face three immediate gaps:

1. **Missing everyday building blocks** — no community-maintained library of small, reusable, verified utilities (safe math, bit ops, ring buffers, sorting, searching, byte helpers).
2. **High barrier to contributing verified code** — writing AnTT proofs and diagnosing failures is intimidating for typical Rust/systems developers.
3. **Lack of a reliable AI-assisted contribution workflow** — developers rely on coding agents (Claude Code, Cursor, Codex, Antigravity), but without strict guardrails agents can weaken postconditions (`ensures`), introduce unverified assumptions, or break Bazel proof targets.

---

## 2. Vision & Positioning

**Vision:** Become the default community-maintained collection of small, drop-in, formally verified building blocks for Rattle—designed from day one so **both humans and AI coding agents can contribute cleanly and safely**.

### What We Are
- A modular collection of self-contained, verified `.rt` modules organized by domain (`math`, `bits`, `collections`, `algo`, `slice`, `bytes`).
- A **Bazel-verified monorepo** where CI runs full proof discharge on every PR.
- A **learning resource by construction**—every module pairs readable contracts (`requires` / `ensures`) with plain-English explanations and examples.
- An **industry-grade Agent Skill** (`rattle-std-contrib`) that guides contributors' coding agents through designing, implementing, proving, and submitting a module without cheating the spec.

### Explicit Non-Goals (Avoid Duplicating Existing Community Work)
| Do Not Build Here | Covered By |
| :--- | :--- |
| Compiler forks / new backends / ARM64 ports | Community forks ("Open Rattle"), ARM64 port repos |
| Environment diagnostics CLI | `rattle-doctor` |
| Git-first package manager / lockfiles | `rattle-pm` |
| JSON parser | `rattle-json` |
| Cross-language benchmark suite | `rattle-bench` |
| Standalone general-purpose agent harness | `Ratchet` |
| Re-implementing primitives already in `@rattle//library/std` | `anthropics/rattle` |

---

## 3. Target Users & Personas

1. **The Curious Systems Developer (Rust / C / C++)**
   - Wants to see real, bite-sized Rattle modules that aren't as huge as zlib.
   - Needs zero-friction setup (Docker / Codespaces) and clear examples.
2. **The First-Time Open-Source Contributor**
   - Wants a crisp, well-scoped task (`good first issue`: *"1 PR = 1 verified module"*).
   - Doesn't want to wait weeks for a maintainer to manually audit math—wants CI to confirm proofs fast.
3. **The AI-Assisted Builder**
   - Uses Claude Code, Cursor, Codex, or Antigravity with `SKILL.md` / `Agent.md`.
   - Needs strict rules that prevent agents from silently weakening `ensures` contracts or hacking around AnTT failures.

---

## 4. Product Requirements

### P0 — MVP (Must Have for v0.1 Launch)
- [ ] Pinned upstream `anthropics/rattle` commit SHA for reproducible builds.
- [ ] Working Bazel workspace with `rattle_library` targets referencing `@rattle//library/std`.
- [ ] Reproducible **x86-64 Linux** environment (Dockerfile + GitHub Codespaces `.devcontainer`).
- [ ] **GitHub Actions CI** that runs `bazel build` (full AnTT proof discharge) on every PR.
- [ ] **3–5 reference verified modules** spanning at least 2 domains (e.g., `math`, `bits`, `algo`).
- [ ] **Module Specification (`MODULE-SPEC.md`)** and **Anti-Cheat Contract Policy** (no vacuous preconditions, no weakened postconditions, no unproven escapes).
- [ ] **`rattle-std-contrib` Agent Skill (`SKILL.md`)** ready to drop into coding agents.
- [ ] `CONTRIBUTING.md`, issue templates (`new-module`, `spec-review`), and PR template.
- [ ] **10–15 labeled `good first issue` module proposals** ready for the community to claim.

### P1 — Community Growth (v0.2)
- [ ] Side-by-side **Rust vs. Rattle** notes inside every module README.
- [ ] Automated PR hygiene checks (formatting, module layout, contract diff check, license header).
- [ ] Listing PR submitted to `Zdgsd/awesome-rattle` (and other active awesome lists).
- [ ] Compatibility notes for `rattle-pm` consumption (verify latest spec before promising).

### P2 — Ecosystem Maturity (v0.3+)
- [ ] Versioned releases synced against verified upstream Rattle tags/commits (or community fork if upstream stays frozen).
- [ ] Modular dependency matrix (modules only depend on `std` or lower-tier verified modules).
- [ ] Dedicated proof-pattern cookbook distilled from real merged PRs.

---

## 5. Success Metrics (KPIs)

| Metric | 30-Day Target (v0.1) | 90-Day Target (v0.2) |
| :--- | :--- | :--- |
| Merged, CI-verified modules | 5 | 20+ |
| External contributors (merged PRs) | 3+ | 15+ |
| Time to first green CI proof run (new contributor) | < 15 min (via Codespaces) | < 10 min |
| PRs rejected for weakened/vacuous specs | Tracked (goal: caught before merge) | Automated check active |
| Community adoption | Listed on `awesome-rattle` | Referenced by external Rattle projects |

---

## 6. Key Risks & Mitigations

| Risk | Impact | Mitigation |
| :--- | :--- | :--- |
| Upstream `anthropics/rattle` is frozen / unmaintained | High | Pin a specific commit SHA; isolate modules from compiler internals so they remain portable to community forks. |
| x86-64 Linux requirement blocks Windows/Mac contributors | High | Ship Codespaces + Docker devcontainer as a first-class workflow. |
| AI-generated PRs pass CI by weakening `ensures` or adding `requires { false }` | Critical | Enforce strict Contract Integrity Rules in `Agent.md`, `SKILL.md`, and mandatory human review of `requires`/`ensures` diffs. |
| Slow Bazel/AnTT CI builds frustrate contributors | Medium | Use incremental `bazel run //pkg:target.dev -- --only <fn>` locally; cache Bazel outputs in GitHub Actions. |
| Scope creep into package manager / compiler territory | Medium | Enforce Non-Goals table during issue triage. |

---

## 7. Open Decisions to Resolve in Phase 0
1. Exact pinned commit SHA of `anthropics/rattle` to build against.
2. Whether root `AGENTS.md` will symlink/mirror `Project-Docs/Agent.md` (recommended: keep a concise `AGENTS.md` at repo root pointing to `Project-Docs/Agent.md`).
3. License confirmation (`Apache-2.0` vs. dual `Apache-2.0 / MIT`).
4. Initial 5 starter modules (see `ROADMAP.md` for proposed list).

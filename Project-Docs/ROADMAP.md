# Roadmap — Step-by-Step Growth Plan (`rattle-std-extra`)

> Philosophy: **Ship small, prove real things, earn contributor trust in layers.**  
> Never move to the next phase until the current phase's exit criteria are met.

---

## Phase 0 — Foundation & Reproducible Toolchain (Week 1)
**Goal:** A green, zero-setup repo that anyone can open and run.

- [ ] Choose and record the exact pinned commit SHA of `anthropics/rattle`.
- [ ] Add `LICENSE` (Apache-2.0), root `README.md`, and root `AGENTS.md` (pointing to `Project-Docs/Agent.md`).
- [ ] Configure Bazel workspace (`MODULE.bazel` / `WORKSPACE`) referencing `@rattle//library/std`.
- [ ] Add `.devcontainer/Dockerfile` + `devcontainer.json` (x86-64 Linux + Bazel + Rattle).
- [ ] Add `.github/workflows/verify.yml` (runs `bazel build` on changed/all targets with Bazel cache).
- [ ] Add `.github/ISSUE_TEMPLATE/` and `PULL_REQUEST_TEMPLATE.md`.

**Exit Criteria:** A fresh clone opened in Docker / Codespaces builds a minimal smoke-test `.rt` library and passes GitHub Actions CI.

---

## Phase 1 — Seed Library & Proof of Workflow (Weeks 2–3)
**Goal:** Prove the *"1 PR = 1 verified module"* loop works end-to-end with 5 starter modules.

### Proposed First 5 Verified Modules (Small, High-Utility, Zero Overlap with Existing Repos)
| # | Module | Domain | Why Start Here |
| :- | :--- | :--- | :--- |
| 1 | `checked_math` | `math` | Small, crisp overflow contracts; ideal first template |
| 2 | `is_power_of_two` / `align_up` | `bits` | Classic systems utility; crystal-clear invariants |
| 3 | `gcd` | `math` | Clean inductive/recursive proof showcase |
| 4 | `binary_search` | `algo` | Famous bug-prone algorithm; great Rust-vs-Rattle story |
| 5 | `bounded_stack` | `collections` | Shows stateful invariants across push/pop/len |

- [ ] Implement each module following `MODULE-SPEC.md` and verify via `bazel build`.
- [ ] Test the `skills/rattle-std-contrib/SKILL.md` workflow on at least 2 of these modules and refine any friction points.
- [ ] Update root `README.md` with a clean table of verified modules.

**Exit Criteria:** 5 merged, CI-verified modules; `SKILL.md` battle-tested on real builds; zero broken links or placeholder docs.

---

## Phase 2 — Community Launch & First Contributors (Weeks 4–6)
**Goal:** Attract external contributors and make their first PR effortless.

- [ ] Open **10–15 curated `good first issue` issues**, each with:
  - Module name & domain
  - Proposed `requires` / `ensures` contract sketch
  - Link to `MODULE-SPEC.md` and `SKILL.md`
  - Clear "done when" criteria
- [ ] Add a concise **"Rattle vs. Rust"** callout inside each module README.
- [ ] Submit a listing PR to `Zdgsd/awesome-rattle` (and other active community lists).
- [ ] Publish a short launch post showing: *how to pick an issue, run the skill, get CI-verified, merge in one PR.*

**Exit Criteria:** 3+ external contributors merged, 10+ total verified modules, feedback incorporated into `SKILL.md` v1.1.

---

## Phase 3 — Quality Automation & Contributor Scaling (Months 2–3)
**Goal:** Keep review load low as module count grows.

- [ ] Add automated PR hygiene workflow (SPDX headers, required files per `MODULE-SPEC.md`, `README` index check).
- [ ] Add a lightweight **contract-diff reviewer helper** (flags PRs that touch existing `requires` / `ensures` lines so maintainers spot them immediately).
- [ ] Distill common proof failures & fixes from merged PRs into `skills/rattle-std-contrib/references/proof-patterns.md`.
- [ ] Expand Tier 2 modules (`collections`: ring buffer, bitset; `bytes`: endianness, CRC; `algo`: sorting invariants).

**Exit Criteria:** 20+ verified modules, 15+ contributors, maintainer review takes < 10 minutes per typical module PR.

---

## Phase 4 — Ecosystem Integration & Releases (Month 3+)
**Goal:** Make `rattle-std-extra` easy to consume across real Rattle projects.

- [ ] Cut tagged releases tied to verified upstream Rattle commits (or active community fork if upstream stays frozen).
- [ ] Evaluate and document clean consumption via `rattle-pm` (once stable).
- [ ] Publish a curated **Proof Patterns Handbook** generated from real merged modules.
- [ ] Re-evaluate roadmap based on community demand and upstream Rattle status.

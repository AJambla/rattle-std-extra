# `bits::align_up`

**One-line summary:** Power-of-two predicate and overflow-safe `align_down` / `align_up` helpers for `u64`.

> **Verification status:** `pending-ci` — not yet built locally on Windows (no Bazel / Rattle x86-64 Linux toolchain). Run `bazel build` in Codespaces or GitHub Actions CI to discharge proofs.

## What Is Verified
- `is_power_of_two(x)` returns `true` iff `x > 0 && (x & (x - 1)) == 0`.
- `align_down(value, align)` returns the largest multiple of `align` less than or equal to `value`.
- `align_up(value, align)` returns `Some(aligned)` with the smallest multiple of `align` `>= value`, or `None` iff rounding up would overflow `u64::MAX`.

## Assumptions / Preconditions
- `align_down` and `align_up` require `align` to be a non-zero power of two (`align > 0 && (align & (align - 1)) == 0`).

## Public API
| Function | Summary | Verified Property |
| :--- | :--- | :--- |
| `is_power_of_two(x: u64) -> bool` | Checks if `x` is a power of two | Exact predicate matching `x > 0 && (x & (x - 1)) == 0` |
| `align_down(value: u64, align: u64) -> u64` | Round down to multiple of `align` | `result <= value`, multiple of `align`, gap `< align` |
| `align_up(value: u64, align: u64) -> Option<u64>` | Overflow-safe round up to multiple of `align` | Smallest multiple `>= value`, or `None` iff overflow |

## Rust vs. Rattle
In Rust, alignment helpers frequently hide subtle overflow bugs near `u64::MAX` or panic when `align` is zero/non-power-of-two. Rattle enforces the power-of-two precondition at call sites and proves overflow freedom and alignment invariants at compile time.

## Verify
```bash
bazel build //modules/bits/align_up:align_up
```

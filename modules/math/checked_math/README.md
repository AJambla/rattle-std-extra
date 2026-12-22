# `math::checked_math`

**One-line summary:** Overflow-checked `u64` addition, subtraction, and multiplication with exact `Some` / `None` postconditions.

> **Verification status:** `pending-ci` — not yet built locally on Windows (no Bazel / Rattle x86-64 Linux toolchain). Run `bazel build` in Codespaces or GitHub Actions CI to discharge proofs.

## What Is Verified
- `checked_add(a, b)` returns `Some(a + b)` iff `a + b <= u64::MAX`, otherwise `None`.
- `checked_sub(a, b)` returns `Some(a - b)` iff `a >= b`, otherwise `None`.
- `checked_mul(a, b)` returns `Some(a * b)` iff `a * b <= u64::MAX`, otherwise `None` (handles `a == 0` without dividing by zero).

## Assumptions / Preconditions
- None — all three functions are total over all `u64` inputs.
- Only `u64` is included in v0.1 (no signed `i64` or generic traits yet).

## Public API
| Function | Summary | Verified Property |
| :--- | :--- | :--- |
| `checked_add(a: u64, b: u64) -> Option<u64>` | Overflow-safe addition | Exact sum in `Some` iff no overflow, else `None` |
| `checked_sub(a: u64, b: u64) -> Option<u64>` | Underflow-safe subtraction | Exact difference in `Some` iff `a >= b`, else `None` |
| `checked_mul(a: u64, b: u64) -> Option<u64>` | Overflow-safe multiplication | Exact product in `Some` iff no overflow, else `None` |

## Rust vs. Rattle
In Rust, `u64::checked_add` / `checked_sub` / `checked_mul` rely on unit tests and standard library trust. In Rattle, the `ensures` contract requires the compiler and AnTT proof assistant to mathematically guarantee that `Some` returns the exact arithmetic value and `None` occurs *if and only if* the operation would overflow or underflow.

## Verify
```bash
# Fast incremental check
bazel run //modules/math/checked_math:checked_math.dev

# Full AnTT proof discharge
bazel build //modules/math/checked_math:checked_math
```

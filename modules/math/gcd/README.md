# `math::gcd`

**One-line summary:** Iterative Euclidean `gcd` and overflow-safe `lcm` for `u64`.

> **Verification status:** `pending-ci` — not yet built locally on Windows (no Bazel / Rattle x86-64 Linux toolchain). Run `bazel build` in Codespaces or GitHub Actions CI to discharge proofs.

## What Is Verified
- `gcd(0, 0) == 0`.
- When `a > 0 || b > 0`, `gcd(a, b) > 0` and divides both `a` and `b`.
- `lcm(a, b)` returns `Some(0)` if either input is `0`, `Some(m)` divisible by both `a` and `b` when it fits in `u64`, and `None` iff `(a / gcd(a, b)) * b` would overflow `u64::MAX`.

## Assumptions / Preconditions
- None — both functions are total over all `u64` inputs.

## Public API
| Function | Summary | Verified Property |
| :--- | :--- | :--- |
| `gcd(a: u64, b: u64) -> u64` | Greatest common divisor (iterative Euclidean) | `0` iff both zero; positive common divisor otherwise |
| `lcm(a: u64, b: u64) -> Option<u64>` | Overflow-safe least common multiple | `0` if either zero; common multiple or `None` iff overflow |

## Rust vs. Rattle
In Rust, naive `a * b / gcd(a, b)` overflows prematurely and division-by-zero edge cases are caught only by tests. Rattle's contracts require proving common divisibility, `0, 0` handling, and overflow safety statically.

## Verify
```bash
bazel build //modules/math/gcd:gcd
```

# `algo::binary_search`

**One-line summary:** Overflow-safe binary search over a sorted `&[u64]` slice returning `Some(idx)` or `None`.

> **Verification status:** `pending-ci` — not yet built locally on Windows (no Bazel / Rattle x86-64 Linux toolchain). Run `bazel build` in Codespaces or GitHub Actions CI to discharge proofs.

## What Is Verified
- Uses `lo + (hi - lo) / 2` so midpoint calculation never overflows `usize`.
- If `Some(idx)` is returned, `idx < slice.len()` and `slice[idx] == target`.
- If `None` is returned, no element in `slice` equals `target`.
- Handles empty slices (`slice.len() == 0`) cleanly by returning `None`.

## Assumptions / Preconditions
- Input `slice` must be sorted in non-decreasing order (`i < j ==> slice[i] <= slice[j]`).

## Public API
| Function | Summary | Verified Property |
| :--- | :--- | :--- |
| `binary_search(slice: &[u64], target: u64) -> Option<usize>` | Search sorted slice for `target` | Found index holds `target`, or `None` proves absence |

## Rust vs. Rattle
Rust's famous midpoint overflow bug (`(lo + hi) / 2`) and off-by-one boundary bugs can only be caught by tests. In Rattle, `requires` captures sortedness and `ensures` guarantees both soundness (`Some`) and completeness (`None`) statically.

## Verify
```bash
bazel build //modules/algo/binary_search:binary_search
```

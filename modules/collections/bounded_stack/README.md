# `collections::bounded_stack`

**One-line summary:** Fixed-capacity LIFO stack over `u64` maintaining `len <= capacity` across all operations.

> **Verification status:** `pending-ci` — not yet built locally on Windows (no Bazel / Rattle x86-64 Linux toolchain). Run `bazel build` in Codespaces or GitHub Actions CI to discharge proofs.

## What Is Verified
- `new(capacity)` starts empty with `len() == 0` and `capacity() == capacity`.
- `push(value)` never exceeds `capacity`: returns `true` and increments `len` by 1 iff space remained, or returns `false` leaving `len` unchanged when full.
- `pop()` returns `Some(_)` and decrements `len` by 1 iff non-empty, or returns `None` leaving `len == 0` when empty.
- `is_empty()` and `is_full()` match `len == 0` and `len == capacity`.

## Assumptions / Preconditions
- `push` and `pop` preserve the invariant `len <= capacity`.
- Uses `u64` items in v0.1 (generic `T` can follow once CI verifies the baseline).

## Public API
| Method | Summary | Verified Property |
| :--- | :--- | :--- |
| `new(capacity: usize) -> BoundedStack` | Create empty stack | `len == 0`, `capacity == cap` |
| `len(&self) -> usize` | Current item count | `result <= capacity` |
| `capacity(&self) -> usize` | Max item count | `result == capacity` |
| `is_empty(&self) -> bool` | Empty check | `result == (len == 0)` |
| `is_full(&self) -> bool` | Full check | `result == (len == capacity)` |
| `push(&mut self, value: u64) -> bool` | Push if space remains | Preserves `len <= capacity`; exact length transition |
| `pop(&mut self) -> Option<u64>` | Pop top item if any | Exact `Some`/`None` and length transition |

## Rust vs. Rattle
In Rust, a bounded wrapper around `Vec` enforces `len <= capacity` only by runtime convention and unit tests. Rattle's contracts make the capacity bound and exact length transitions part of the verified interface.

## Verify
```bash
bazel build //modules/collections/bounded_stack:bounded_stack
```

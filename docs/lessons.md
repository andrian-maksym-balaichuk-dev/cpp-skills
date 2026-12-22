# Lessons from the examples

## A cleared vector still owns storage

**Scope** — A growing C++20 pmr::vector<int> using the counting resource in [Memory.cpp](../examples/Memory.cpp).

**Observation** — After 100,000 pushes and clear(), the growing vector still held 524,288 requested bytes in one GCC 14.2 Linux run. The live count returned to zero at destruction.

**Cause** — clear() removed the elements and retained capacity. During growth, the old and new allocations overlapped.

**Decision** — Reserve once when the exact size is known. Reuse the buffer for repeated equal workloads. For a rare oversized batch, consider a shorter ownership scope. Reserving an untrusted upper bound can make the peak worse.

**Guard** — Run `python3 tools/check.py`. Check retained bytes after clear and zero after destruction. Revisit when the allocator or container changes. Growth factors vary by library.

## Record your own lesson

Keep project-specific observations in the consuming project. Include the failing input, measured cause, smallest change, regression command and condition for revisiting it. Never transfer private logs into a public example.

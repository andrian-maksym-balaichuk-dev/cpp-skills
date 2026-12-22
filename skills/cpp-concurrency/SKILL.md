---
name: cpp-concurrency
description: "Use for C++ threads, mutexes, atomics, coroutines or thread pools: races, deadlocks, shutdown, cancellation, shared state."
effort: high
---

# C++ Concurrency

First list the shared mutable state, its owner and what protects it. Prefer not sharing: immutable data, per-thread state, message passing.

- `std::scoped_lock` for several mutexes; one documented lock order. No callbacks, I/O or blocking calls under a lock (a condition variable's own wait aside).
- Condition variables wait with a predicate.
- Atomics for single values; keep default ordering unless a measurement justifies weaker and the pairing is written down. `volatile` is not synchronization.
- Threads have an owner: `std::jthread` and `stop_token`, or explicit join. No `detach`.
- Define shutdown: stop accepting, cancel, drain or drop, join. Callbacks must not outlive what they capture.
- Lazy init with function statics or `std::call_once`, not hand-made double check.
- Coroutines: reference parameters and capturing lambdas can dangle after the first suspension; never hold a mutex across `co_await`; name who destroys the handle.
- False sharing and contention are performance claims: measure them.

Test with latches or barriers, repeat many times, run TSan in its own build with all code instrumented; raise `TSAN_OPTIONS=history_size=7` when a stack cannot be restored. A clean run is not proof.

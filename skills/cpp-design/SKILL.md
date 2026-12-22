---
name: cpp-design
description: "Use when designing C++ architecture: module boundaries, dependency direction, ownership changes, new providers or plugins, splitting components."
effort: high
---

# C++ Design

Start with one real caller and one failure path. State inputs, output, owners, valid states, lifetime, error behavior and hot-path cost. Find public ABI and serialized fields before touching them.

1. Sketch the smallest change inside existing boundaries and compare one alternative: dependency direction, testability, memory, migration cost. Take the simpler one that satisfies the caller.
2. Separate policy from mechanism: decide what to do, translate it, execute it. Skip this for a two-function utility.
3. Interchangeable providers: one registry, capabilities defined as real operations, unsupported requests rejected before side effects, one contract test run against every provider. No scattered name checks or boolean mode flags.
4. Prefer values and composition. Templates for compile-time variation, virtual dispatch for real runtime selection. Weigh code size and build time.
5. Add an abstraction only at an actual substitution boundary. Keep domain types free of I/O and serialization.
6. Apply SOLID, KISS, DRY and YAGNI as judgment, not ceremony; register implementations instead of growing boolean flags. Public contract changes: `cpp-api`.

Deliver a short decision, the change, and a test of the key invariant. Record a decision note only if it constrains later work.

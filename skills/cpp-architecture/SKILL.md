---
name: cpp-architecture
description: "Use when designing C++ modules or systems: boundaries, dependency direction, layers, new providers or plugins, where a feature belongs."
effort: high
---

# C++ Architecture

Start with one real caller and one failure path. State inputs, output, owners, errors and hot-path cost. Read the existing boundaries first.

1. Sketch the smallest change inside them and compare one alternative: dependency direction, testability, memory, migration cost. Take the simpler one that satisfies the caller.
2. Dependencies point toward the domain. Domain code knows no I/O, serialization, database or vendor types; adapters translate at the edge. An interface belongs to the side that needs it and exposes no vendor, row or JSON types.
3. Separate policy from mechanism: decide what to do, translate it, execute it. Skip this for a two-function utility.
4. Interchangeable providers: one registry, capabilities defined as real operations, unsupported requests rejected before side effects, one contract test run against every provider. No scattered name checks or boolean mode flags.
   Build no extension point without a second implementation or a named need, unless adding it later would be costly. This never blocks refactoring.
5. A module has one reason to change and a small public surface; no cycles between modules; no singletons or mutable globals, pass dependencies in.
6. Templates for compile-time variation, virtual dispatch for runtime selection. Weigh code size and build time.

Deliver a short decision, the change and a test of the key invariant. Record a decision only if it constrains later work: context, choice, alternative rejected, consequences, when to revisit. Never rewrite an accepted record; supersede it. Types inside a module: `cpp-design`. Public contracts: `cpp-api`.

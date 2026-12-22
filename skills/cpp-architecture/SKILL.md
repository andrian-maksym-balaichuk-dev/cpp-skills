---
name: cpp-architecture
description: "Use when designing C++ modules, providers or plugins, or changing a public header or SDK: dependencies, ABI, exports, versioning."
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

Deliver a short decision, the change and a test of the key invariant. Record a decision only if it constrains later work: context, choice, alternative rejected, consequences, when to revisit. Never rewrite an accepted record; supersede it. Types inside a module: `cpp-design`.

## Public API and ABI
List who consumes it and how: source, static or shared binary, plugin, another language.

- Source: overload ambiguity, default arguments, removed includes, changed `noexcept`, new enumerators in consumer switches.
- ABI breaks: a new parameter even with a default (add an overload), changed return type, added or reordered virtuals or data members, changed bases, inline bodies old binaries already hold, standard types across compiler or runtime boundaries. Use pImpl only if binary stability is promised.
- Give public enums a fixed underlying type.
- C, JNI and plugin boundaries: no exceptions or STL types cross; state who allocates and who frees; validate every argument.
- Document ownership, lifetime, thread safety and errors of each public call.
- Version by the project's policy. Deprecate (`[[deprecated("use X")]]`) before removing. Serialized data stays readable or gets a migration.
- Verify: each public header compiles alone, a clean downstream consumer builds against the installed package, only intended symbols are exported.

Keep the existing interface unless the task needs a break.

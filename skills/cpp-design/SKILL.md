---
name: cpp-design
description: "Design small C++ APIs and module boundaries. Use when adding provider support, changing ownership, splitting a component or reviewing a public contract."
---

# C++ Design

Start with one real caller and one failure path. State inputs, output, resource owners, valid states, lifetime, error behavior and hot-path cost. Identify public ABI and serialized fields before touching them.

1. Sketch the smallest change inside existing boundaries. Compare it with one alternative using dependency direction, tests, memory and migration cost. Implement the simpler solution that satisfies the caller.
2. Keep policy separate from mechanism. For a build tool, the planner selects operations, adapters translate them into commands and a runner owns processes. Do not copy this structure into a two-function utility.
3. For interchangeable providers, centralize registration and define capabilities in terms of actual operations. Reject unsupported requests before side effects. Add a contract test run against every provider. Avoid scattered provider-name branches or a chain of boolean mode flags.
4. Prefer values and composition. Use templates for compile-time variation that benefits from specialization, runtime polymorphism for genuinely dynamic selection. Account for code size and rebuild cost. Avoid allocating one polymorphic object per graph edge.
5. For a public change, check source compatibility, binary layout, exception guarantees and package exports. Compile a standalone downstream caller. Keep the existing interface unless the task needs a break. Document migration when it does.

Deliver a brief decision, a working change and tests of the important invariant. Record an architecture decision only when it will constrain later work.


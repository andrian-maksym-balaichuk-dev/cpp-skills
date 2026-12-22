---
name: cpp-design
description: "Use when deciding classes, structs or functions: SOLID, splitting a large class, reuse, inheritance, or too many small types."
effort: high
---

# C++ Design

Fewest types that keep every invariant safe. Decide in this order:

1. An existing type changes for the same reason: extend or reuse it. Search first.
2. Nothing kept between calls: free function.
3. Values that travel together, no invariant: one `struct`. Not for a single local use. A named result still beats `pair` or `tuple`.
4. Invariant, resource or shared state: `class` with private data. A member only if it needs the representation.
5. Split when there are two reasons to change, separate method groups use separate fields, or a part needs its own lifetime, lock or test. Never by line count, or when the halves always change together.
6. Extract at the second real use that changes for the same reason. Similar code with different reasons stays apart. A shared function growing mode flags or per-caller branches is the wrong abstraction: inline it back, then extract only what is still common.
7. Interface only for a second implementation or an I/O boundary.
8. Adjacent parameters of one type that can be swapped: use a named struct or distinct types.

SOLID, applied as checks:
- **S:** describe the class without "and".
- **O:** a new variant is a new registration, not edits across callers. A closed set stays an `enum class` with an exhaustive `switch`.
- **L:** an override accepts no less and promises no less; otherwise do not inherit.
- **I:** callers do not depend on operations they never call; a concept or `span` often suffices.
- **D:** pass dependencies in through the constructor; policy does not create its I/O.

Reuse by composition; a template or concept for one algorithm over several types; inheritance only for substitution.

Before done: for each new type name its invariant, what it owns, its second user or the mix-up it prevents. If there is none, remove it.

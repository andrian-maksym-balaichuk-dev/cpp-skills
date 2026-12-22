---
name: cpp-api
description: "Use when changing a public C++ header or SDK: source and ABI compatibility, exports, versioning, deprecation, C or JNI boundaries."
effort: high
---

# C++ API

List who consumes it and how: source, static or shared binary, plugin, another language.

- Source: overload ambiguity, default arguments, removed includes, changed `noexcept`, new enumerators in consumer switches.
- ABI: data member or virtual changes, layout, inline bodies, standard types across compiler or runtime boundaries. Use pImpl only if binary stability is promised.
- C, JNI and plugin boundaries: no exceptions or STL types cross; state who allocates and who frees; validate every argument.
- Document ownership, lifetime, thread safety and errors of each public call.
- Version by the project's policy. Deprecate (`[[deprecated("use X")]]`) before removing. Serialized data stays readable or gets a migration.
- Verify: each public header compiles alone, a clean downstream consumer builds against the installed package, only intended symbols are exported.

Keep the existing interface unless the task needs a break.

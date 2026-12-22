---
name: cpp-portability
description: "Use when C++ must build or behave the same on Linux, macOS, Windows, Android or iOS, or fails on one compiler or platform."
---

# C++ Portability

List supported OS, architecture, compiler and standard library versions; test each or say it was not.

- Feature-test macros (`__cpp_lib_*`), not compiler versions; include `<version>` or the feature's header, or the macro is silently undefined. Include what you use.
- `long`, `char` signedness, `wchar_t`, alignment and padding differ. Use fixed-width types in formats; handle endianness.
- `std::filesystem` for paths; watch case sensitivity, separators, Unicode and line endings.
- Keep platform code in separate files behind one interface, not `#ifdef` through logic.
- Windows: `NOMINMAX`, DLL export macros, runtime library match.
- Android and iOS: NDK ABI and STL choice, JNI references and exceptions, background limits, memory budget.
- Floating point and unordered iteration order may differ; do not compare them bit for bit.

---
name: cpp-security
description: "Use when C++ handles untrusted input (files, network, IPC, parsers): overflow, memory safety, injection, fuzzing, hardening."
effort: high
---

# C++ Security

Mark trust boundaries and what an attacker controls.

1. Sizes and indices: check before narrowing, adding or multiplying; reject, do not truncate. Bound allocation, recursion, loops and decompression.
2. Parsing: `span`/`string_view` with checked access, `from_chars`, no unchecked `reinterpret_cast` of input, no `strcpy`/`sprintf` family.
3. UB to hunt: out of bounds, use after free, uninitialized read, signed overflow, bad shift, misalignment, strict aliasing.
4. Processes and paths: argument vectors, never shell strings; resolve paths and keep them inside the allowed root.
5. Secrets never logged or committed.
6. Fuzz parsers (libFuzzer with ASan and UBSan), keep crashing inputs as regression tests.
7. Harden where supported: warnings as errors, `-D_FORTIFY_SOURCE`, stack protector, PIE, RELRO, libc++/libstdc++ assertions.

Report attacker input, impact, fix and test. Separate proven from theoretical.

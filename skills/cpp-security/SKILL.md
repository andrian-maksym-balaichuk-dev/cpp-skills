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
6. Fuzz parsers (libFuzzer with ASan and UBSan), keep crashing inputs as regression tests (`./fuzz crash-file` replays). Fuzz on Linux: Apple Clang ships no libFuzzer.
7. Harden release builds, one flag group at a time:
   `-Wall -Wformat=2 -Wconversion -Wimplicit-fallthrough -fstack-protector-strong -U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=3` (needs `-O1`+, not with ASan), `-D_GLIBCXX_ASSERTIONS` or `-D_LIBCPP_HARDENING_MODE=_LIBCPP_HARDENING_MODE_FAST` (libc++ 18+), `-fPIE -pie` for executables, `-fPIC` for shared libraries; Linux only: `-fstack-clash-protection -Wl,-z,relro,-z,now,-z,noexecstack`.

Report attacker input, impact, fix and test. Separate proven from theoretical.

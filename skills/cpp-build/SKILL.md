---
name: cpp-build
description: "Use for CMake, presets, Ninja, Meson, Conan or vcpkg, new targets or dependencies, clang-tidy, sanitizers, and compile or linker errors."
---

# C++ Build

Read `CMakePresets.json`, the lockfile or recipe, and existing targets first. Use the project's tool; do not switch generator or package manager.

## CMake
- `cmake --list-presets`, then `cmake --workflow --preset debug`, or configure, `cmake --build --preset X`, `ctest --preset X`.
- Target-based only: `target_link_libraries` with `PRIVATE`/`PUBLIC`/`INTERFACE`, `target_compile_features(t PUBLIC cxx_std_NN)`. No global flags.
- Warnings are errors where the project says so. A `NOLINT` needs check name and reason.
- A new dependency needs approval, then goes in the package recipe and the exported config (`find_dependency`).
- Do not delete a build directory you did not create; prefer `cmake --fresh`.

Ninja and Meson: use the project's build directory, `meson setup/compile/test`; vcpkg: edit the manifest `vcpkg.json` and keep the baseline pinned.

Conan 2: `conan profile detect` once, then `conan install . --build=missing -s build_type=Debug` and use the generated `conan-*` preset (CMake 3.23+) or `-DCMAKE_TOOLCHAIN_FILE=.../conan_toolchain.cmake`.
Version floors: workflow presets 3.25, `ctest --test-dir` 3.20. `CMakeUserPresets.json` is personal; do not commit it. `ctest` exits 0 with zero matches: add `--no-tests=error` (3.26).

## Errors
- Fix the first error only, then rebuild.
- Templates: find the first line in project code and the failed constraint.
- Undefined reference: is the source in the target, the library linked, the template visible, the signature identical?
- Duplicate symbol: definition in a header without `inline`.
- Works only on one compiler: check missing includes and standard version.
- `compile_commands.json` (`CMAKE_EXPORT_COMPILE_COMMANDS=ON`) drives clang-tidy.

macOS: if Homebrew LLVM hangs under ASan, use `CXX=/usr/bin/clang++` with `CXXFLAGS` and `LDFLAGS` unset.

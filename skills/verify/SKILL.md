---
name: verify
description: "Use before reporting a code or build change as done: run build, tests, sanitizers, tidy and format checks."
effort: low
---

# Verify

Use the commands in AGENTS.md or CI if they exist. Otherwise, for CMake presets:

```bash
for p in debug asan tidy; do
  (
    if [ $p = asan ] && [ "$(uname)" = Darwin ]; then export CXX=/usr/bin/clang++; unset CXXFLAGS LDFLAGS; fi
    cmake --fresh --preset $p && cmake --build --preset $p && ctest --preset $p
  ) || echo "FAILED: $p"
done
git ls-files -co --exclude-standard '*.h' '*.hpp' '*.cpp' | while read -r f; do [ ! -f "$f" ] || clang-format --dry-run --Werror "$f"; done
```

Skip presets that do not exist and say so. Packaging change: also `conan create . --build=missing`.

Report every failure and skipped step. Compiled is not tested.

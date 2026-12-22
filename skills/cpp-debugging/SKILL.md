---
name: cpp-debugging
description: "Use when the cause of a C++ crash, hang, wrong result or flaky failure is unknown: root-cause it before changing code."
effort: high
---

# C++ Debugging

No fix before the cause is shown.

1. Reproduce: exact input, build, flags, platform and frequency. Shrink to the smallest failing case.
2. Name the violated invariant.
3. Trace the bad value back to where it was created, not where it crashed. Use a debugger (`lldb`/`gdb`: `bt all`, watchpoints), sanitizers, assertions or temporary logs.
   - `-g -O1 -fno-omit-frame-pointer -fsanitize=address,undefined`; separately `-fsanitize=thread` (never both). `ASAN_OPTIONS=help=1` lists options.
   - macOS: build sanitizers with `/usr/bin/clang++`; Homebrew LLVM can hang. Leak detection is not available there: use `leaks` or Linux.
4. State one hypothesis and what would disprove it. Test it; change one thing at a time.
5. Write a test that fails for this cause, then fix it at the source. No added sleeps, retries, broad catches or null checks that only hide it.
6. Check sibling call sites and edge cases, run the suite, remove temporary logs.

Cannot reproduce: say so, list what was ruled out and what data would decide. Regression in history: `git-search` (bisect).

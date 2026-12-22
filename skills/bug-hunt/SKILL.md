---
name: bug-hunt
description: "Use to look for unknown bugs in existing code: audit a module or app for failures before users hit them."
effort: high
---

# Bug Hunt

Read-only unless fixes were requested. Known symptom: `debugging`. A diff: `cpp-review` or the repo's review process.

1. Scope with the user's concern or risk. Frequently changed files: `git log --since='6 months ago' --name-only --format= | sort | uniq -c | sort -rn | head -20`.
2. Follow external input to where it is stored or acted on.
3. Probe error paths, empty and huge inputs, boundaries, retries and repeated calls, concurrency and cancellation, resource cleanup, permissions, time zones and encodings.
4. Prove each suspect with an input, failing test or trace.

Report by impact: location, trigger, consequence, smallest fix. Separate proven from suspected; no style remarks. Say what was not examined.

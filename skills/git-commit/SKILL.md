---
name: git-commit
description: "Use when committing or writing a commit message."
effort: low
---

# Git Commit

Commit only when asked.

1. `git status`, `git diff --stat`, then the diff of files you have not seen.
2. Stage by path, then check `git diff --staged`. No blind `git add -A`; never secrets or build output.
3. One logical change per commit, passing build and tests.

```
type(scope): Summary in the imperative

- What changed and why.
- Tests added or updated.
```

Types: `feat`, `fix`, `refactor`, `test`, `docs`, `build`, `ci`, `chore`. Scope optional. Subject under 72 characters, no period. Small change: no body. Follow the repo's existing format if it differs.

No AI attribution, generator credits or tool co-author trailers. Keep real human credit.

Never unless asked: `push`, `--force`, amending or rebasing pushed work, `reset --hard`, `--no-verify`.

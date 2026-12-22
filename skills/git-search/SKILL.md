---
name: git-search
description: "Use to find code, usages or history: who changed a line, when a symbol appeared or vanished, which commit broke something."
effort: low
---

# Git Search

Narrow by path and type first; read only matching ranges.

| Need | Command |
|---|---|
| Text in tree | `rg -n 'Name' -t cpp` (or `git grep -n 'Name'`) |
| Whole word, files only | `rg -lw 'Name'` |
| Files by name | `rg --files -g '*Turns*'` |
| In another revision | `git grep -n 'Name' <rev> -- src` |
| Commits adding or removing a string | `git log -S'Name' --oneline` |
| Commits whose diff matches regex | `git log -G'regex' --oneline` |
| History of a function | `git log -L :Name:path/File.cpp` |
| History across renames | `git log --follow --oneline -- path` |
| Who changed lines | `git blame -w -C -L 10,30 path` |
| By message or author | `git log --grep='x' --author='y' --oneline` |
| Branches containing a commit | `git branch -a --contains <sha>` |
| Lost commit | `git reflog` |

Find the breaking commit:
```bash
git bisect start <bad> <good>
git bisect run sh -c 'cmake --build build || exit 125; ctest --test-dir build --no-tests=error -R Name'
git bisect reset
```
The test must exist at both ends, else use a repro script kept outside the tree; confirm it passes on `<good>` and fails on `<bad>` first. Bisect needs a clean tree; use a worktree otherwise.

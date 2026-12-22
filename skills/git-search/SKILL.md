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
| History of lines | `git log -L 10,30:path/File.cpp` |
| History across renames | `git log --follow --oneline -- path` |
| Who changed lines | `git blame -w -C -L 10,30 path` |
| By message or author | `git log --grep='x' --author='y' --oneline` |
| Branches containing a commit | `git branch -a --contains <sha>` |
| Lost commit | `git reflog` |

`-L :Name:file` misses indented functions, so use line numbers.

Find the breaking commit with a script kept outside the tree (`/tmp/check.sh`):
```bash
cmake -S . -B build >/dev/null || exit 125   # 125 = skip
cmake --build build || exit 125
ctest --test-dir build -N -R Name | grep -q "Total Tests: 0" && exit 125
ctest --test-dir build -R Name
```
```bash
git bisect start <bad> <good>
git bisect run sh /tmp/check.sh
git bisect reset
```
A missing test must skip, not pass or fail. Confirm the script passes on `<good>` and fails on `<bad>`. Add `--first-parent` to blame a merge. Bisect needs a clean tree or a worktree.

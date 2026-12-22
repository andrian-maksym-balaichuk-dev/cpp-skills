---
name: git-search
description: "Use to find code, usages or history: who changed a line, when a symbol appeared or vanished, which commit broke something."
---

# Git Search

Narrow by path and type first; list files (`-l`) or count (`-c`) before printing matches, and read only matching ranges.

| Need | Command |
|---|---|
| Text in tree | `rg -n 'Name'` (or `git grep -n 'Name'`) |
| Whole word, files only | `rg -lw 'Name'` |
| Files by name | `rg --files -g '*Turns*'` (or `git ls-files '*Turns*'`) |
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

Find the breaking commit: write `check.sh` outside the tree from this repo's own build and test commands (CLAUDE.md/AGENTS.md, CI, build files).

```bash
git bisect start <bad> <good>
git bisect run sh /tmp/check.sh
git bisect reset
```
The script exits 0 for good, 125 to skip (does not build, or the test does not exist yet), another code from 1 to 127 for bad. Many runners exit 0 when a filter matches nothing, so check the test exists. Confirm it passes on `<good>` and fails on `<bad>`. Add `--first-parent` to blame a merge. Bisect needs a clean tree or a worktree.

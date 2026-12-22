---
name: git-branch
description: "Use when creating, switching, syncing, stashing or deleting a git branch, using worktrees, or opening a pull request."
effort: low
---

# Git Branch

Start with `git status`. Names: `type/short-kebab` with commit types (`feat/road-importer`, `fix/empty-span-crash`).

- New: `git switch main && git pull --ff-only && git switch -c feat/x`.
- Switch: `git switch <branch>`; `git switch -` goes back.
- Uncommitted work: commit, or `git stash push -u -m why`, later `git stash pop`.
- Parallel work: `git worktree add ../repo-x -b feat/x`; `git worktree remove ../repo-x`.
- Sync: `git fetch && git rebase origin/main` on a private branch; merge if shared.
- Conflicts: resolve, test, `--continue`; `--abort` to back out.
- Delete after merge: `git branch -d`.

Replace `main` with the repo's default branch.

PR only when asked: `git push -u origin HEAD`, `gh pr create`. Title like a commit subject; body: what, why, how tested.

Ask before discarding anything: `switch -f`, `restore`, `reset --hard`, `clean -fd`, `branch -D`, `stash drop`, force push.

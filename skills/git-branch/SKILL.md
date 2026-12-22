---
name: git-branch
description: "Use when creating, switching, syncing, stashing or deleting a git branch, using worktrees, or opening a pull request."
effort: low
---

# Git Branch

Start with `git status`. Copy the repo's branch names, base branch and merge style (AGENTS.md, `git branch -r`, recent log). No convention: `type/short-kebab` with commit types (`fix/empty-span-crash`).

- New: `git switch main && git pull --ff-only && git switch -c feat/x`.
- Switch: `git switch <branch>`; `git switch -` goes back.
- Uncommitted work: commit, or `git stash push -u -m why`, later `git stash pop`.
- Parallel work: `git worktree add ../repo-x -b feat/x`; `git worktree remove ../repo-x`.
- Sync: `git fetch && git rebase origin/main` on a private branch; merge if shared.
- Conflicts: resolve, test, `--continue`; `--abort` to back out.
- Delete after merge: `git branch -d`.

`main` stands for the base branch: `git symbolic-ref --short refs/remotes/origin/HEAD` shows the default (unset: `git remote set-head origin -a`).

PR only when asked: `git push -u origin HEAD`, then the host's tool (`gh pr create`, `glab mr create`). Use the repo's PR template. Title like a commit subject; body: what, why, how tested.

Ask before discarding anything: `switch -f`, `restore`, `reset --hard`, `clean -fd`, `branch -D`, `stash drop`, force push.

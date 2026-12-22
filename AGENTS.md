# Agent notes

Plugin of developer skills (strongest in C++) for Claude Code, Codex and GitHub Copilot. The repository root is the plugin.

## Layout

- `skills/<name>/SKILL.md`: one skill each; `assets/` only for files a user copies.
- `plugin.json`, `.claude-plugin/`, `.codex-plugin/`, `.agents/`, `.github/plugin/`: manifests; same name and version.
- `tools/`: `check.sh`, `install.sh`, `check_commit.sh`, `test.sh`; POSIX `sh`, no Python.
- `evaluations/`: with and without comparison cases. `skills/lessons/LESSONS.md`: local lessons, git-ignored.

## Commands

```bash
sh tools/check.sh   # frontmatter, budgets, manifests, memory example (C++20 compiler)
sh tools/test.sh    # installer and commit check
```

## Writing a skill

- Add a line only if a capable model would likely get it wrong without it.
- One owner per rule; link to the other skill instead of repeating it.
- Description: up to 200 characters, starts with "Use", names a trigger no other skill has. It is always loaded.
- Body: up to 4 KB. Frontmatter: `name`, `description`, optional `effort: low` or `high`. No model pin.
- Do not assume a build system, layout or platform; detect it. Local project rules win.
- Give work to tools (search, formatter, codemod, script) and keep their output small.
- Run every command you write, or say that it comes from documentation.
- Write in your own words. Add the skill to the README table and the changelog.

## Boundaries

- Commit or push only when asked. `type(scope): Summary`, no AI attribution.

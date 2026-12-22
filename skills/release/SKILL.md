---
name: release
description: "Use when preparing a release: version bump, changelog, tag, release notes, package publishing."
---

# Release

Every repo releases differently: learn this one before changing anything. Publish, tag or push only when asked.

Detect, in order:
1. Release docs (CLAUDE.md/AGENTS.md, CONTRIBUTING, RELEASING) and CI release workflows. If a script or workflow releases, use it; do not repeat its steps by hand.
2. Past releases: `git tag --sort=-creatordate | head`, the changelog, the last release commit. Copy the tag format, branch, commit message and notes style.
3. Where the version lives: search for the last version number; some repos derive it from the tag.

Nothing to copy: propose a process and ask.

Then:
- Clean tree on the release branch, CI green.
- Review `git log <last-tag>..HEAD` (no tag: full history).
- Version by the project's scheme (SemVer, CalVer or other). C++ ABI changes: `cpp-architecture`.
- Changelog for users: what changed, what breaks, how to migrate.
- Build and test the artifact the repo ships, from a clean consumer.

A published version is never moved or reused; fix forward.

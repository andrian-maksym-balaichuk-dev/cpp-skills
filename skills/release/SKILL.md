---
name: release
description: "Use when preparing a release: version bump, changelog, tag, release notes, package publishing."
---

# Release

Follow the repo's release document or workflow; publish, tag or push only when asked.

1. Clean tree on the release branch, CI green.
2. Changes since the last tag: `git describe --tags --abbrev=0`, `git log <tag>..HEAD --oneline`.
3. Version by the project's policy (SemVer: break major, feature minor, fix patch; `0.x` may break in minor). C++ ABI changes: `cpp-api`.
4. Update every place holding the version (build file, package recipe, manifests); search for the old number.
5. Changelog for users: what changed, what breaks, how to migrate. Not a commit dump.
6. Build and test the packaged artifact from a clean consumer.
7. Annotated tag `git tag -a vX.Y.Z -m vX.Y.Z`; draft with `gh release create vX.Y.Z --draft --notes-file notes.md`.

A published version is never moved or reused; fix forward.

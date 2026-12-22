#!/bin/sh
# Installer and commit-message regression checks.
tools=$(cd "$(dirname "$0")" && pwd) || exit 1
fail() { echo "test: $*" >&2; exit 1; }
work=$(mktemp -d) || exit 1
trap 'rm -rf "$work"' EXIT
total=$(ls "$tools"/../skills/*/SKILL.md | wc -l | tr -d ' ')
installed() { find "$1" -name SKILL.md | wc -l | tr -d ' '; }
install() { sh "$tools/install.sh" "$@" >/dev/null 2>&1; }

for folder in .claude .agents .github "with space"; do
	dest="$work/$folder/skills"
	install --dry-run "$dest" || fail "dry run"
	[ ! -e "$dest" ] || fail "dry run wrote files"
	install "$dest" cpp-code git-commit || fail "subset"
	[ "$(installed "$dest")" = 2 ] || fail "subset count"
	[ -f "$dest/cpp-code/assets/.clang-format" ] || fail "assets missing"
	install "$dest" && install "$dest" || fail "full install"
	[ "$(installed "$dest")" = "$total" ] || fail "full count"
	[ -z "$(find "$dest" -name LESSONS.md)" ] || fail "local lessons copied"
	echo custom >"$dest/cpp-code/SKILL.md"
	install "$dest" && fail "overwrote local edits"
	[ "$(cat "$dest/cpp-code/SKILL.md")" = custom ] || fail "local edit lost"
	install "$dest" ../bad && fail "bad name accepted"
done

for line in "Fix parser" "Co-authored-by: Jane Doe <jane@example.org>" "Support Claude Code"; do
	echo "$line" | sh "$tools/check_commit.sh" 2>/dev/null || fail "rejected: $line"
done
for line in "Co-Authored-By: Claude <noreply@anthropic.com>" "Generated with ChatGPT" "  Assisted-by: Codex"; do
	echo "$line" | sh "$tools/check_commit.sh" 2>/dev/null && fail "accepted: $line"
done
echo "Tool tests passed"

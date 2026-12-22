#!/bin/sh
# Validate skills and manifests, then run the allocation example.
cd "$(dirname "$0")/.." || exit 1
fail() { echo "check: $*" >&2; exit 1; }

count=0
for dir in skills/*/; do
	name=$(basename "$dir")
	file=${dir}SKILL.md
	[ -f "$file" ] || fail "missing $file"
	[ "$(sed -n 1p "$file")" = "---" ] || fail "frontmatter: $name"
	[ "$(sed -n 2p "$file")" = "name: $name" ] || fail "name: $name"
	description=$(sed -n '3s/^description: "\([^"]*\)"$/\1/p' "$file")
	[ -n "$description" ] || fail "description: $name"
	[ "${#description}" -le 200 ] || fail "description over 200: $name"
	case $(sed -n 4p "$file") in
		"---") ;;
		"effort: low" | "effort: high") [ "$(sed -n 5p "$file")" = "---" ] || fail "frontmatter: $name" ;;
		*) fail "frontmatter: $name" ;;
	esac
	[ "$(wc -c <"$file")" -le 4096 ] || fail "over 4 KB: $name"
	grep -q TODO "$file" && fail "TODO: $name"
	count=$((count + 1))
done

version=
for file in plugin.json .claude-plugin/plugin.json .codex-plugin/plugin.json \
	.claude-plugin/marketplace.json .agents/plugins/marketplace.json .github/plugin/marketplace.json; do
	[ -f "$file" ] || fail "missing $file"
	if command -v jq >/dev/null 2>&1; then
		jq empty "$file" || fail "invalid JSON: $file"
	fi
	grep -q '"name": "cpp-skills"' "$file" || fail "plugin name: $file"
	for found in $(sed -n 's/.*"version": "\([^"]*\)".*/\1/p' "$file"); do
		[ -z "$version" ] || [ "$version" = "$found" ] || fail "version differs: $file"
		version=$found
	done
done
echo "Checked $count skills and 6 manifests"

compiler=${CXX:-}
for candidate in c++ g++ clang++; do
	[ -n "$compiler" ] || ! command -v "$candidate" >/dev/null 2>&1 || compiler=$candidate
done
[ -n "$compiler" ] || { echo "No C++ compiler found: example skipped"; exit 0; }
work=$(mktemp -d) || exit 1
trap 'rm -rf "$work"' EXIT
"$compiler" -std=c++20 -O2 -Wall -Wextra -Werror examples/Memory.cpp -o "$work/memory" || fail "example does not compile"
"$work/memory" || fail "example failed"

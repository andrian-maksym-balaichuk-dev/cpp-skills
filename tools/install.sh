#!/bin/sh
# Copy skill folders into a project without overwriting local edits.
# Usage: install.sh [--dry-run] <destination> [skill...]
source=$(cd "$(dirname "$0")/../skills" && pwd) || exit 1
fail() { echo "install: $*" >&2; exit 1; }

dry=
destination=
names=
for arg in "$@"; do
	case $arg in
		--dry-run) dry=1 ;;
		-*) fail "unknown option $arg" ;;
		*)
			if [ -z "$destination" ]; then
				destination=$arg
			else
				case $arg in */* | .*) fail "unknown skill $arg" ;; esac
				[ -f "$source/$arg/SKILL.md" ] || fail "unknown skill $arg"
				names="$names $arg"
			fi
			;;
	esac
done
[ -n "$destination" ] || fail "usage: install.sh [--dry-run] <destination> [skill...]"
[ -n "$names" ] || for dir in "$source"/*/; do names="$names $(basename "$dir")"; done

list=$(mktemp) || exit 1
trap 'rm -f "$list"' EXIT
for name in $names; do
	(cd "$source/$name" && find . -type f ! -name LESSONS.md) | while IFS= read -r file; do
		printf '%s\n' "$name/${file#./}"
	done >>"$list"
done

# Check everything first, so a conflict leaves the destination untouched.
while IFS= read -r file; do
	path=$destination/$file
	part=$path
	while [ "$part" != "$destination" ]; do
		[ ! -L "$part" ] || fail "refusing symlink $part"
		part=$(dirname "$part")
	done
	if [ -e "$path" ]; then
		cmp -s "$source/$file" "$path" || fail "local changes in $path. Compare manually before replacing."
	fi
done <"$list"

while IFS= read -r file; do
	path=$destination/$file
	if [ -e "$path" ]; then
		echo "Unchanged $path"
	elif [ -n "$dry" ]; then
		echo "Would install $path"
	else
		mkdir -p "$(dirname "$path")" && cp "$source/$file" "$path" || fail "cannot write $path"
		echo "Installed $path"
	fi
done <"$list"

#!/bin/sh
# Reject automated attribution. Reads a file (commit-msg hook) or stdin.
tools='claude|anthropic|chatgpt|openai|codex|copilot|gemini|cursor|ai'
message=$(cat "${1:--}") || exit 2
lines=$(printf '%s\n' "$message" | tr -d '\r' | sed 's/^[[:space:]]*//')
if printf '%s\n' "$lines" | grep -qiE '^(🤖[[:space:]]*)?(generated|created|written|assisted)[[:space:]]+(by|with)([^[:alnum:]_]|$)' ||
	printf '%s\n' "$lines" | grep -iE '^(co-authored-by|assisted-by|generated-by|signed-off-by|ai-assisted):' | grep -qiwE "$tools"; then
	echo "Remove automated attribution from the commit message." >&2
	exit 1
fi

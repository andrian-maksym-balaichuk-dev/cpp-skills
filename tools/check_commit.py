"""Read one commit message from stdin or a Git commit-msg hook file."""
import re
import sys
from pathlib import Path

message = Path(sys.argv[1]).read_text(encoding="utf-8") if len(sys.argv) > 1 else sys.stdin.read()
tool = re.compile(r"\b(claude|anthropic|chatgpt|openai|codex|copilot|gemini|cursor|ai)\b", re.I)
for line in message.splitlines():
    line = line.strip()
    if re.match(r"^(?:🤖\s*)?(?:generated|created|written|assisted)\s+(?:by|with)\b", line, re.I) or (
        re.match(r"^(?:co-authored-by|assisted-by|generated-by|signed-off-by|ai-assisted):", line, re.I)
        and tool.search(line)
    ):
        sys.exit("Remove automated attribution from the commit message.")

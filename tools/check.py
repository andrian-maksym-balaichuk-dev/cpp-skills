"""Validate the collection and run the allocation regression test."""
from pathlib import Path
import json
import os
import re
import subprocess
import tempfile

root = Path(__file__).resolve().parents[1]
skills = sorted(path for path in (root / "skills").iterdir() if path.is_dir())
for path in skills:
    name = path.name
    text = (path / "SKILL.md").read_text(encoding="utf-8")
    head = re.match(rf'---\nname: {name}\ndescription: "([^"\n]+)"\n(?:effort: (?:low|high)\n)?---\n', text)
    if not head or "TODO" in text:
        raise ValueError("Invalid frontmatter in " + name)
    if len(head[1]) > 200 or len(text.encode()) > 4096:
        raise ValueError("Over the token budget: " + name)
    if "$" + name not in (path / "agents/openai.yaml").read_text(encoding="utf-8"):
        raise ValueError("Invalid prompt for " + name)

manifests = ["plugin.json", ".claude-plugin/plugin.json", ".codex-plugin/plugin.json"]
for market in (".claude-plugin", ".agents/plugins", ".github/plugin"):
    manifests.append(market + "/marketplace.json")
versions = set()
for file in manifests:
    data = json.loads((root / file).read_text(encoding="utf-8"))
    for item in data.get("plugins", [data]):
        if item["name"] != "cpp-skills":
            raise ValueError("Plugin name in " + file)
        if "version" in item:
            versions.add(item["version"])
if len(versions) != 1:
    raise ValueError(f"Manifest versions differ: {versions}")
print(f"Checked {len(skills)} skills and {len(manifests)} manifests", flush=True)
with tempfile.TemporaryDirectory() as work:
    app = Path(work) / "memory"
    subprocess.run([os.environ.get("CXX", "c++"), "-std=c++20", "-O2", "-Wall", "-Wextra",
                    "-Werror", str(root / "examples/Memory.cpp"), "-o", str(app)], check=True)
    subprocess.run([str(app)], check=True)

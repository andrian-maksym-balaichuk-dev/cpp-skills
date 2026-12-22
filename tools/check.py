"""Validate the collection and run the allocation regression test."""
from pathlib import Path
import os
import subprocess
import tempfile

root = Path(__file__).resolve().parents[1]
names = ("code", "design", "memory", "performance", "testing", "review", "lessons")
for suffix in names:
    name = "cpp-" + suffix
    path = root / "skills" / name
    text = (path / "SKILL.md").read_text(encoding="utf-8")
    if not text.startswith(f"---\nname: {name}\ndescription: ") or "TODO" in text:
        raise ValueError(name)
    if "$" + name not in (path / "agents/openai.yaml").read_text(encoding="utf-8"):
        raise ValueError("Invalid prompt for " + name)
print("Checked seven skill folders", flush=True)
with tempfile.TemporaryDirectory() as work:
    app = Path(work) / "memory"
    subprocess.run([os.environ.get("CXX", "c++"), "-std=c++20", "-O2", "-Wall", "-Wextra",
                    "-Werror", str(root / "examples/Memory.cpp"), "-o", str(app)], check=True)
    subprocess.run([str(app)], check=True)

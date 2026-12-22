"""Install skill folders into a project without overwriting local edits."""
import argparse
from pathlib import Path

source = Path(__file__).resolve().parents[1] / "skills"
available = {path.parent.name: path for path in source.glob("*/SKILL.md")}
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("destination", type=Path, help="Project skill directory")
parser.add_argument("names", nargs="*", help="Selected skill names, default all")
parser.add_argument("--dry-run", action="store_true")
args = parser.parse_args()
pending = []
for name in sorted(set(args.names or available)):
    if name not in available:
        parser.error(f"Unknown skill {name}")
    folder = available[name].parent
    for origin in sorted(path for path in folder.rglob("*") if path.is_file()):
        relative = origin.relative_to(folder)
        if relative.parts[0] == "agents":
            continue
        file = args.destination / name / relative
        parts = [file, *file.parents][: len(relative.parts) + 1]
        if any(part.is_symlink() for part in parts):
            parser.error(f"Refusing symlink {file}")
        content = origin.read_bytes()
        if file.exists():
            if not file.is_file() or file.read_bytes() != content:
                parser.error(f"Local changes in {file}. Compare manually before replacing.")
            print("Unchanged", file)
            continue
        pending.append((file, content))
for file, content in pending:
    if args.dry_run:
        print("Would install", file)
        continue
    file.parent.mkdir(parents=True, exist_ok=True)
    with file.open("xb") as stream:
        stream.write(content)
    print("Installed", file)

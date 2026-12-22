"""Install portable SKILL.md files into a project without overwriting local edits."""
import argparse
from pathlib import Path

source = Path(__file__).resolve().parents[1] / "skills"
available = {path.parent.name: path for path in source.glob("cpp-*/SKILL.md")}
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("destination", type=Path, help="Project skill directory")
parser.add_argument("names", nargs="*", help="Selected skill names, default all")
parser.add_argument("--dry-run", action="store_true")
args = parser.parse_args()
pending = []
for name in sorted(set(args.names or available)):
    if name not in available:
        parser.error(f"Unknown skill {name}")
    file = args.destination / name / "SKILL.md"
    if file.parent.is_symlink() or file.is_symlink():
        parser.error(f"Refusing symlink {file}")
    content = available[name].read_bytes()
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

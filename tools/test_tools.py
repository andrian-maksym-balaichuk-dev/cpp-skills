import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

tools = Path(__file__).resolve().parent

def run(name, *args, message=""):
    return subprocess.run([sys.executable, tools / name, *args], input=message, capture_output=True, text=True)

class ToolsTest(unittest.TestCase):
    def test_install(self):
        total = len(list(tools.parent.glob("skills/*/SKILL.md")))
        with tempfile.TemporaryDirectory() as work:
            for folder in (".claude", ".agents", ".github"):
                dest = Path(work) / folder / "skills"
                self.assertEqual(run("install.py", dest, "--dry-run").returncode, 0)
                self.assertFalse(dest.exists())
                self.assertEqual(run("install.py", dest, "cpp-code", "git-commit").returncode, 0)
                self.assertEqual(len(list(dest.rglob("SKILL.md"))), 2)
                self.assertTrue((dest / "cpp-code/assets/.clang-format").is_file())
                for _ in range(2):
                    self.assertEqual(run("install.py", dest).returncode, 0)
                    self.assertEqual(len(list(dest.rglob("SKILL.md"))), total)
                file = dest / "cpp-code/SKILL.md"
                file.write_text("custom", encoding="utf-8")
                self.assertNotEqual(run("install.py", dest).returncode, 0)
                self.assertEqual(file.read_text(encoding="utf-8"), "custom")
                self.assertNotEqual(run("install.py", dest, "../bad").returncode, 0)

    def test_messages(self):
        for line in ["Fix parser", "Co-authored-by: Jane Doe <jane@example.org>", "Support Claude Code"]:
            self.assertEqual(run("check_commit.py", message=line).returncode, 0)
        for line in ["Co-Authored-By: Claude <noreply@anthropic.com>", "Generated with ChatGPT", "Assisted-by: Codex"]:
            self.assertNotEqual(run("check_commit.py", message=line).returncode, 0)

if __name__ == "__main__":
    unittest.main()

"""Check the repository's basic skill structure using Python 3."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
required = (
    "SKILL.md", "README.md", "LICENSE", "CONTRIBUTING.md",
    "assets/handbook-outline.md", "references/quality-checklist.md",
    "examples/sample-notes.md", "docs/install.md",
)
errors = [f"Missing: {name}" for name in required if not (ROOT / name).is_file()]
skill = ROOT / "SKILL.md"
if skill.is_file():
    match = re.match(r"^---\n(.*?)\n---\n", skill.read_text(encoding="utf-8"), re.S)
    if not match:
        errors.append("Missing YAML front matter")
    else:
        metadata = match.group(1)
        for field, value in (("name", "handbook-anything"), ("license", "MIT")):
            if not re.search(rf"^{field}: {value}$", metadata, re.M):
                errors.append(f"Invalid or missing {field}")
        if not re.search(r"^description: .+", metadata, re.M):
            errors.append("Missing description")
for error in errors:
    print(error, file=sys.stderr)
if not errors:
    print("Skill package structure OK")
sys.exit(bool(errors))

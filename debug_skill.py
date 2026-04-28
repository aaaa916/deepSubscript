import sys
from pathlib import Path

# Add backend to path
backend_dir = Path("/app/backend")
sys.path.insert(0, str(backend_dir))

import logging
logging.basicConfig(level=logging.DEBUG)

from deerflow.skills import load_skills
from deerflow.skills.parser import parse_skill_file
from deerflow.config.extensions_config import ExtensionsConfig

print("=== Debugging why github_subscription is not loaded ===")

# Check the directory structure
skills_dir = Path("/app/skills")
custom_dir = skills_dir / "custom"
github_skill_dir = custom_dir / "github_subscription"
skill_md = github_skill_dir / "SKILL.md"

print(f"\nSkills dir: {skills_dir}")
print(f"Custom dir: {custom_dir}")
print(f"GitHub skill dir: {github_skill_dir}")
print(f"GitHub skill dir exists: {github_skill_dir.exists()}")
print(f"SKILL.md exists: {skill_md.exists()}")

if skill_md.exists():
    print(f"\nSKILL.md content:")
    print(skill_md.read_text())

# Try to parse the skill directly
print(f"\n=== Trying to parse the skill directly ===")
try:
    skill = parse_skill_file(skill_md, category="custom")
    if skill:
        print(f"SUCCESS! Parsed skill:")
        print(f"  Name: {skill.name}")
        print(f"  Description: {skill.description}")
    else:
        print("FAILED! parse_skill_file returned None")
except Exception as e:
    print(f"ERROR parsing skill: {e}")
    import traceback
    traceback.print_exc()

# Let's see what files are in the custom directory
print(f"\n=== Custom directory contents ===")
for item in custom_dir.iterdir():
    print(f"  {item.name} ({'dir' if item.is_dir() else 'file'})")
    if item.is_dir() and item.name != ".subscriptions":
        print(f"    Has SKILL.md: {(item / 'SKILL.md').exists()}")

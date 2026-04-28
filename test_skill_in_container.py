import sys
from pathlib import Path

# Add backend to path
backend_dir = Path("/app/backend")
sys.path.insert(0, str(backend_dir))

import logging
logging.basicConfig(level=logging.DEBUG)

from deerflow.skills import load_skills
from deerflow.config.extensions_config import ExtensionsConfig

print("=== Testing skill loading ===")

# Load skills without enabled_only
print("\n=== Loading all skills ===")
all_skills = load_skills(enabled_only=False)
print(f"Total skills: {len(all_skills)}")
for skill in all_skills:
    print(f"  - {skill.name} ({skill.category}): {skill.description[:50]}...")
    print(f"    Enabled (from config): {skill.enabled}")

# Load skills with enabled_only
print("\n=== Loading enabled skills ===")
enabled_skills = load_skills(enabled_only=True)
print(f"Enabled skills: {len(enabled_skills)}")
for skill in enabled_skills:
    print(f"  - {skill.name} ({skill.category}): {skill.description[:50]}...")

# Test Extensions config
print("\n=== Extensions config ===")
config = ExtensionsConfig.from_file()
print(f"Config skills: {list(config.skills.keys())}")

for skill in all_skills:
    is_enabled = config.is_skill_enabled(skill.name, skill.category)
    print(f"  {skill.name} (category={skill.category}): enabled={is_enabled}")


import sys
from pathlib import Path

backend_dir = Path("/app/backend")
sys.path.insert(0, str(backend_dir))

from deerflow.skills import load_skills
from deerflow.skills.parser import parse_skill_file

print("=== Loading all skills...")
skills = list(load_skills(enabled_only=False))
print(f"Total skills: {len(skills)}")
print()

for skill in skills:
    print(f"✓ {skill.name} ({skill.category}")
    print(f"  Description: {skill.description}")
    if hasattr(skill, 'triggers'):
        print(f"  Triggers: {getattr(skill, 'triggers')}")

print()
print("=== Now loading enabled skills...")
enabled_skills = list(load_skills(enabled_only=True))
print(f"Enabled skills: {len(enabled_skills)}")

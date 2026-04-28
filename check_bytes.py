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

print("=== Debugging file content ===")

skill_md = Path("/app/skills/custom/github_subscription/SKILL.md")

# Read the file as bytes
with open(skill_md, "rb") as f:
    content_bytes = f.read()
    print(f"First 10 bytes: {[hex(b) for b in content_bytes[:10]]}")
    print(f"Content length: {len(content_bytes)}")

# Try to decode
try:
    content_utf8 = content_bytes.decode("utf-8")
    print(f"\nSuccessfully decoded as UTF-8")
    print(f"First 100 chars: {repr(content_utf8[:100])}")
    
    # Check if it starts with ---
    if content_utf8.startswith("---"):
        print("\n✅ File starts with ---")
    else:
        print("\n❌ File does NOT start with ---")
        
except Exception as e:
    print(f"Error decoding: {e}")

# Try to parse it
print(f"\n=== Trying to parse the skill ===")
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

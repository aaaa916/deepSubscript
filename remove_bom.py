import sys
from pathlib import Path

skill_md = Path("/app/skills/custom/github_subscription/SKILL.md")

print("=== Removing BOM from SKILL.md ===")

# Read the file as bytes
with open(skill_md, "rb") as f:
    content_bytes = f.read()

# Remove BOM if present
if content_bytes.startswith(b'\xef\xbb\xbf'):
    content_bytes = content_bytes[3:]
    print("✅ BOM removed")
else:
    print("✅ No BOM found")

# Write back
with open(skill_md, "wb") as f:
    f.write(content_bytes)

print("✅ File written")

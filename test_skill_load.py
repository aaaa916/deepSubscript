import sys
from pathlib import Path

# Add backend to path
backend_dir = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_dir))

from deerflow.skills import load_skills
from deerflow.config.extensions_config import ExtensionsConfig

print("=== Testing skill loading ===")

# Test 1: List skills directory
skills_dir = Path(__file__).parent / "skills"
print(f"\nSkills directory: {skills_dir}")
print(f"Skills directory exists: {skills_dir.exists()}")

if skills_dir.exists():
    print(f"Contents: {list(skills_dir.iterdir())}")
    
    custom_dir = skills_dir / "custom"
    print(f"\nCustom skills directory: {custom_dir}")
    print(f"Custom skills exists: {custom_dir.exists()}")
    
    if custom_dir.exists():
        print(f"Custom skills contents: {list(custom_dir.iterdir())}")
        
        github_skill = custom_dir / "github_subscription"
        print(f"\nGitHub skill directory: {github_skill}")
        print(f"GitHub skill exists: {github_skill.exists()}")
        
        if github_skill.exists():
            skill_md = github_skill / "SKILL.md"
            print(f"SKILL.md exists: {skill_md.exists()}")
            
            if skill_md.exists():
                print(f"\nSKILL.md content:")
                print(skill_md.read_text())

# Test 2: Load skills
print("\n=== Loading skills ===")
skills = load_skills()
print(f"Total skills found: {len(skills)}")

for skill in skills:
    print(f"  - {skill.name} ({skill.category}): {skill.description[:50]}...")
    print(f"    Enabled: {skill.enabled}")

# Test 3: Extensions config
print("\n=== Extensions config ===")
try:
    config = ExtensionsConfig.from_file()
    print(f"MCP servers: {list(config.mcp_servers.keys())}")
    print(f"Skills: {list(config.skills.keys())}")
    
    for skill in skills:
        is_enabled = config.is_skill_enabled(skill.name, skill.category)
        print(f"  {skill.name}: enabled={is_enabled}")
except Exception as e:
    print(f"Error loading extensions config: {e}")
    import traceback
    traceback.print_exc()

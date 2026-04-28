#!/usr/bin/env python3
"""Test script to verify skill loading."""

import sys
from pathlib import Path

# Add the backend packages harness to the path
backend_dir = Path(__file__).parent / "backend" / "packages" / "harness"
sys.path.insert(0, str(backend_dir))

try:
    from deerflow.skills import load_skills
    from deerflow.config import get_app_config
    
    print("=" * 60)
    print("Testing skill loading...")
    print("=" * 60)
    
    # Try to load all skills
    print("\nLoading all skills...")
    skills = list(load_skills())
    
    print(f"\nFound {len(skills)} skills:")
    for skill in skills:
        print(f"\n- Name: {skill.name}")
        print(f"  Description: {skill.description}")
        print(f"  Category: {skill.category}")
        print(f"  Enabled: {skill.enabled}")
        if hasattr(skill, 'triggers') and skill.triggers:
            print(f"  Triggers: {skill.triggers}")
    
    # Check if github-subscription is loaded
    github_skill = next((s for s in skills if s.name == "github-subscription"), None)
    
    print("\n" + "=" * 60)
    if github_skill:
        print("✅ SUCCESS: github-subscription skill is loaded!")
        print(f"   Enabled: {github_skill.enabled}")
        if hasattr(github_skill, 'triggers') and github_skill.triggers:
            print(f"   Triggers: {github_skill.triggers}")
    else:
        print("❌ FAILURE: github-subscription skill NOT found!")
        
    print("=" * 60)
    
    # Check config
    print("\nChecking config...")
    config = get_app_config()
    print(f"Skills config: {config.skills}")
    if hasattr(config.skills, 'paths') and config.skills.paths:
        print(f"Skills paths: {config.skills.paths}")
        
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

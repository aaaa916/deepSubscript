#!/usr/bin/env python3
"""Test script for github-subscription skill."""

import sys
import os
import json
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent / "backend" / "packages" / "harness"))

def test_skill_frontmatter():
    """Test SKILL.md frontmatter validation."""
    skill_dir = Path(__file__).parent.parent.parent / "skills" / "custom" / "github_subscription"
    skill_md = skill_dir / "SKILL.md"

    if not skill_md.exists():
        print("SKILL.md not found")
        return False

    content = skill_md.read_text(encoding="utf-8")

    if not content.startswith("---"):
        print("No YAML frontmatter found")
        return False

    import yaml
    import re
    match = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not match:
        print("Invalid frontmatter format")
        return False

    frontmatter = yaml.safe_load(match.group(1))

    required_fields = ["name", "description"]
    for field in required_fields:
        if field not in frontmatter:
            print(f"Missing required field: {field}")
            return False

    name = frontmatter.get("name", "")
    if not re.match(r"^[a-z0-9-]+$", name):
        print(f"Invalid name format: {name}")
        return False

    print(f"SKILL.md validation: OK (name={name})")
    return True


def test_github_tracker():
    """Test GitHubTracker class."""
    skill_dir = Path(__file__).parent.parent.parent / "skills" / "custom" / "github_subscription"
    sys.path.insert(0, str(skill_dir / "scripts"))

    from github_tracker import GitHubTracker, ChangeType, SubscriptionStore

    tracker = GitHubTracker()
    assert tracker.BASE_URL == "https://api.github.com"
    print("GitHubTracker: OK")

    commit = {"sha": "abc123", "commit": {"message": "feat: test feature", "author": {"name": "Test", "date": "2024-01-01"}}, "html_url": "https://github.com/test/test/commit/abc123"}
    change_type = tracker.classify_commit(commit)
    assert change_type == ChangeType.FEATURE, f"Expected FEATURE, got {change_type}"
    print(f"classify_commit (feat): OK -> {change_type.value}")

    commit_break = {"sha": "def456", "commit": {"message": "breaking change: test", "author": {"name": "Test", "date": "2024-01-01"}}, "html_url": "https://github.com/test/test/commit/def456"}
    change_type = tracker.classify_commit(commit_break)
    assert change_type == ChangeType.BREAKING, f"Expected BREAKING, got {change_type}"
    print(f"classify_commit (breaking): OK -> {change_type.value}")

    return True


def test_subscription_store():
    """Test SubscriptionStore with temp file."""
    skill_dir = Path(__file__).parent.parent.parent / "skills" / "custom" / "github_subscription"
    sys.path.insert(0, str(skill_dir / "scripts"))

    import tempfile
    import os
    from github_tracker import SubscriptionStore

    with tempfile.TemporaryDirectory() as tmpdir:
        store_path = os.path.join(tmpdir, "test_subscriptions.json")
        store = SubscriptionStore(store_path)

        store.set("test/repo", {"last_commit": "abc123", "enabled": True})
        result = store.get("test/repo")
        assert result is not None
        assert result["last_commit"] == "abc123"
        print("SubscriptionStore set/get: OK")

        repos = store.list_all()
        assert "test/repo" in repos
        print("SubscriptionStore list: OK")

        store.delete("test/repo")
        assert store.get("test/repo") is None
        print("SubscriptionStore delete: OK")

    return True


def main():
    print("=" * 50)
    print("Testing github-subscription skill")
    print("=" * 50)

    results = []

    print("\n[1] Testing SKILL.md frontmatter...")
    try:
        results.append(("SKILL.md validation", test_skill_frontmatter()))
    except Exception as e:
        print(f"SKILL.md validation FAILED: {e}")
        results.append(("SKILL.md validation", False))

    print("\n[2] Testing GitHubTracker...")
    try:
        results.append(("GitHubTracker", test_github_tracker()))
    except Exception as e:
        print(f"GitHubTracker FAILED: {e}")
        results.append(("GitHubTracker", False))

    print("\n[3] Testing SubscriptionStore...")
    try:
        results.append(("SubscriptionStore", test_subscription_store()))
    except Exception as e:
        print(f"SubscriptionStore FAILED: {e}")
        results.append(("SubscriptionStore", False))

    print("\n" + "=" * 50)
    print("Test Results:")
    print("=" * 50)
    for name, passed in results:
        status = "PASS" if passed else "FAIL"
        print(f"  {name}: {status}")

    all_passed = all(p for _, p in results)
    print("\n" + ("All tests passed!" if all_passed else "Some tests failed."))
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""
Quick validation for genai_test_plan_architect skill
"""

import sys
import re
import yaml
from pathlib import Path


def validate_skill(skill_path):
    """Validate the skill"""
    skill_path = Path(skill_path)

    skill_md = skill_path / "SKILL.md"
    if not skill_md.exists():
        return False, "SKILL.md not found"

    content = skill_md.read_text()
    if not content.startswith("---"):
        return False, "No YAML frontmatter found"

    match = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not match:
        return False, "Invalid frontmatter format"

    frontmatter_text = match.group(1)

    try:
        frontmatter = yaml.safe_load(frontmatter_text)
        if not isinstance(frontmatter, dict):
            return False, "Frontmatter must be a YAML dictionary"
    except yaml.YAMLError as e:
        return False, f"Invalid YAML: {e}"

    ALLOWED_PROPERTIES = {
        "name",
        "description",
        "license",
        "allowed-tools",
        "metadata",
        "compatibility",
    }
    unexpected_keys = set(frontmatter.keys()) - ALLOWED_PROPERTIES
    if unexpected_keys:
        return False, f"Unexpected keys: {', '.join(sorted(unexpected_keys))}"

    if "name" not in frontmatter:
        return False, "Missing 'name'"
    if "description" not in frontmatter:
        return False, "Missing 'description'"

    name = frontmatter.get("name", "")
    if not re.match(r"^[a-z0-9-]+$", name):
        return False, "Name must be kebab-case"
    if name.startswith("-") or name.endswith("-"):
        return False, "Name cannot start/end with hyphen"

    description = frontmatter.get("description", "")
    if "<" in description or ">" in description:
        return False, "Description cannot contain angle brackets"
    if len(description) > 1024:
        return False, "Description too long (max 1024 chars)"

    return True, "Skill is valid!"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python quick_validate.py <skill_directory>")
        sys.exit(1)

    valid, message = validate_skill(sys.argv[1])
    print(message)
    sys.exit(0 if valid else 1)

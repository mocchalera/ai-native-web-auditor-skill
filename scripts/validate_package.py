#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md",
    "README.ja.md",
    "LICENSE",
    "AGENTS.md",
    "CLAUDE.md",
    ".cursor/rules/ai-native-web-auditor.mdc",
    "skills/ai-native-web-auditor/SKILL.md",
    ".agents/skills/ai-native-web-auditor/SKILL.md",
    ".claude/skills/ai-native-web-auditor/SKILL.md",
    ".agent/skills/ai-native-web-auditor/SKILL.md",
    "scripts/audit_site.py",
]
SKILL_DIRS = [
    "skills/ai-native-web-auditor",
    ".agents/skills/ai-native-web-auditor",
    ".claude/skills/ai-native-web-auditor",
    ".agent/skills/ai-native-web-auditor",
]
FORBIDDEN_SKILL_FILES = {
    "README.md",
    "CHANGELOG.md",
    "INSTALLATION_GUIDE.md",
    "QUICK_REFERENCE.md",
}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_frontmatter(text: str) -> dict:
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("unterminated YAML frontmatter")
    raw = text[4:end].strip()
    out = {}
    for line in raw.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def parse_quoted_yaml_value(text: str, key: str) -> str:
    pattern = re.compile(rf"^\s*{re.escape(key)}:\s*([\"'])(.*?)\1\s*$", re.M)
    match = pattern.search(text)
    return match.group(2) if match else ""


def main() -> int:
    errors = []
    for rel in REQUIRED:
        if not (ROOT / rel).exists():
            errors.append(f"Missing required file: {rel}")

    for rel in SKILL_DIRS:
        skill = ROOT / rel / "SKILL.md"
        if skill.exists():
            text = skill.read_text(encoding="utf-8")
            try:
                fm = parse_frontmatter(text)
            except Exception as e:
                errors.append(f"{rel}/SKILL.md frontmatter error: {e}")
                continue
            if not fm.get("name"):
                errors.append(f"{rel}/SKILL.md missing name")
            if not fm.get("description"):
                errors.append(f"{rel}/SKILL.md missing description")
            if re.search(r"guarantee(d)? (ranking|traffic|citation|indexing)", text, re.I):
                errors.append(f"{rel}/SKILL.md contains unsafe guarantee wording")
        for forbidden in FORBIDDEN_SKILL_FILES:
            if (ROOT / rel / forbidden).exists():
                errors.append(f"{rel} contains auxiliary documentation file: {forbidden}")

        openai_yaml = ROOT / rel / "agents" / "openai.yaml"
        if openai_yaml.exists():
            metadata = openai_yaml.read_text(encoding="utf-8")
            short_description = parse_quoted_yaml_value(metadata, "short_description")
            default_prompt = parse_quoted_yaml_value(metadata, "default_prompt")
            if short_description and not 25 <= len(short_description) <= 64:
                errors.append(f"{rel}/agents/openai.yaml short_description must be 25-64 chars")
            if default_prompt and "$ai-native-web-auditor" not in default_prompt:
                errors.append(f"{rel}/agents/openai.yaml default_prompt must mention $ai-native-web-auditor")

    canonical = ROOT / "skills" / "ai-native-web-auditor"
    canonical_files = sorted(p.relative_to(canonical) for p in canonical.rglob("*") if p.is_file())
    for rel in SKILL_DIRS[1:]:
        target = ROOT / rel
        target_files = sorted(p.relative_to(target) for p in target.rglob("*") if p.is_file()) if target.exists() else []
        if canonical_files != target_files:
            errors.append(f"Skill copy file list differs: {rel}")
            continue
        for sub in canonical_files:
            if sha(canonical / sub) != sha(target / sub):
                errors.append(f"Skill copy differs: {rel}/{sub}")

    manifest = ROOT / "package-manifest.json"
    if manifest.exists():
        try:
            json.loads(manifest.read_text(encoding="utf-8"))
        except Exception as e:
            errors.append(f"package-manifest.json invalid: {e}")

    if errors:
        for err in errors:
            print(f"ERROR: {err}")
        return 1
    print("Package validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

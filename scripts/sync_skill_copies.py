#!/usr/bin/env python3
from __future__ import annotations

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANONICAL = ROOT / "skills" / "ai-native-web-auditor"
TARGETS = [
    ROOT / ".agents" / "skills" / "ai-native-web-auditor",
    ROOT / ".claude" / "skills" / "ai-native-web-auditor",
    ROOT / ".agent" / "skills" / "ai-native-web-auditor",
]


def main() -> int:
    if not (CANONICAL / "SKILL.md").exists():
        raise SystemExit(f"Missing canonical skill: {CANONICAL}")
    for target in TARGETS:
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(CANONICAL, target)
        print(f"synced {target.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

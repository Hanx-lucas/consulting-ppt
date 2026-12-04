#!/usr/bin/env python3
"""Resolve supporting SKILL.md files locally. Does not install or change anything."""
import argparse
import os
from pathlib import Path

NAMES = ("huashu-design", "dashi-ppt", "cyber-ppt", "ppt-master", "anti-defensive-writing",
         "academic-writing-skills-zh-cn", "academic-humanizer-bilingual", "guizang-ppt-skill",
         "frontend-slides", "imagegen")

def locate(roots, names=NAMES):
    found = {}
    for name in names:
        candidates = (name, "cyberppt") if name == "cyber-ppt" else (name,)
        for root in roots:
            for sub in candidates:
                path = root / sub / "SKILL.md"
                if path.is_file():
                    found[name] = path
                    break
            if name in found:
                break
    return found

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", action="append", default=[], type=Path, help="additional parent of child skills")
    args = parser.parse_args()
    home = Path.home()
    codex = Path(os.environ.get("CODEX_HOME", home / ".codex")) / "skills"
    cwd = Path.cwd()
    roots = list(args.root) + [Path(__file__).resolve().parents[1] / ".deps", codex, codex / ".system", home / ".agents/skills"]
    for d in (cwd, *cwd.parents):
        roots += [d / ".tools", d / ".agents/skills", d / ".codex/skills"]
    roots.extend(Path(p).expanduser() for p in os.environ.get("CONSULTING_PPT_SKILL_ROOTS", "").split(os.pathsep) if p)
    found = locate(list(dict.fromkeys(root.expanduser() for root in roots)))
    for name in NAMES:
        print(f"{name}\t{found.get(name, '未找到')}")
if __name__ == "__main__":
    main()

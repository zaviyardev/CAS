#!/usr/bin/env python3
"""Validate a skill folder against the CAS checklist.

Usage: python validate_skill.py <skill-folder> [--json]
Exit code 1 if there are errors, 0 otherwise (warnings do not fail).
"""
import json
import os
import re
import sys

REQUIRED_SECTIONS = {
    "hard rules": r"hard rules",
    "first-run": r"first[- ]run",
    "workflow": r"workflow",
    "quality guard": r"quality guard|anti-slop",
    "error handling": r"error handling",
    "self-review": r"self-review|self review",
    "author": r"created with cas|author",
}
COMPANIONS = ["README.md", "EXAMPLE_PROMPTS.md", "CHANGELOG.md", "TROUBLESHOOTING.md"]
PLACEHOLDERS = [r"\bTODO\b", r"\bFIXME\b", r"lorem ipsum", r"\[INSERT[^\]]*\]", r"\bTBD\b"]
PAID = [r"subscription required", r"paid plan required", r"credit card required", r"paid[- ]only"]


def frontmatter(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return None, text
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, text[m.end():]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(2)
    root = os.path.abspath(args[0])
    errors, warnings = [], []
    skill_md = os.path.join(root, "SKILL.md")
    if not os.path.isfile(skill_md):
        errors.append("SKILL.md is missing")
        report(errors, warnings)
    text = open(skill_md, encoding="utf-8").read()
    fm, body = frontmatter(text)
    if fm is None:
        errors.append("SKILL.md has no valid frontmatter block")
        fm = {}
    name, desc = fm.get("name", ""), fm.get("description", "")
    if not name:
        errors.append("frontmatter 'name' is missing")
    elif not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        errors.append(f"name '{name}' must be lowercase letters, digits and hyphens")
    elif name != os.path.basename(root):
        warnings.append(f"folder name '{os.path.basename(root)}' differs from skill name '{name}'")
    if not desc:
        errors.append("frontmatter 'description' is missing")
    else:
        if len(desc) < 80:
            warnings.append("description is short; add what it does and when to use it")
        if len(desc) > 1024:
            errors.append("description is longer than 1024 characters")
        if not re.search(r"\buse (this skill )?(when|whenever)|\bwhen the user\b|\bwhenever\b", desc, re.I):
            warnings.append("description should say when to use the skill")
    lines = text.count("\n") + 1
    if lines > 500:
        errors.append(f"SKILL.md has {lines} lines (max 500); move detail into references/")

    for pattern, label in ((r"(?:references|scripts|assets|examples)/[\w./-]+\.\w+", "path"),):
        for ref in sorted(set(re.findall(pattern, text))):
            ref = ref.rstrip(".,;:)`")
            if "<" in ref or "*" in ref:
                continue
            if not os.path.exists(os.path.join(root, ref)):
                errors.append(f"referenced {label} does not exist: {ref}")

    lower = text.lower()
    for label, pat in REQUIRED_SECTIONS.items():
        if not re.search(pat, lower):
            errors.append(f"required section missing: {label}")
    for c in COMPANIONS:
        if not os.path.isfile(os.path.join(root, c)):
            errors.append(f"companion file missing: {c}")

    for dirpath, _, files in os.walk(root):
        if "__pycache__" in dirpath:
            continue
        for f in files:
            path = os.path.join(dirpath, f)
            rel = os.path.relpath(path, root)
            if f.endswith(".py"):
                try:
                    with open(path, encoding="utf-8") as fh:
                        compile(fh.read(), path, "exec")
                except SyntaxError as e:
                    errors.append(f"python script does not compile: {rel}: {e}")
            if f.endswith((".md", ".txt", ".py", ".json", ".yml", ".yaml")):
                try:
                    content = open(path, encoding="utf-8").read()
                except Exception:
                    continue
                skip_ph = rel in ("scripts/validate_skill.py", "references/validation-checklist.md",
                                  "references/skill-template.md")
                for pat in ([] if skip_ph else PLACEHOLDERS):
                    if re.search(pat, content, re.I):
                        errors.append(f"placeholder text found in {rel}: {pat}")
                if rel not in ("references/research-engine.md", "references/validation-checklist.md",
                               "scripts/validate_skill.py"):
                    for line in content.splitlines():
                        if re.search(r"never|reject|flag|must not|do not", line, re.I):
                            continue
                        for pat in PAID:
                            if re.search(pat, line, re.I):
                                warnings.append(f"possible paid-only dependency in {rel}: {line.strip()[:80]}")
                if re.search(r":\s*\[ADD LINK\]", content):
                    warnings.append(f"author link placeholder not filled in {rel}")

    report(errors, warnings, as_json="--json" in sys.argv)


def report(errors, warnings, as_json=False):
    if as_json:
        print(json.dumps({"errors": errors, "warnings": sorted(set(warnings)), "ok": not errors}, indent=2))
    else:
        for e in errors:
            print(f"ERROR   {e}")
        for w in sorted(set(warnings)):
            print(f"WARNING {w}")
        print(f"\n{len(errors)} error(s), {len(set(warnings))} warning(s). {'PASS' if not errors else 'FAIL'}")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()

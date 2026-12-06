#!/usr/bin/env python3
"""Validate a skill folder and package it as a zip.

Usage: python package_zip.py <skill-folder> <output.zip> [--force]
Refuses to package if validation has errors (unless --force).
The zip keeps the skill folder as its top-level directory.
"""
import os
import subprocess
import sys
import zipfile

EXCLUDE_DIRS = {"__pycache__", ".git", ".cas", "node_modules"}
EXCLUDE_FILES = {".DS_Store", "Thumbs.db"}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        print(__doc__)
        sys.exit(2)
    src, out = os.path.abspath(args[0]), os.path.abspath(args[1])
    here = os.path.dirname(os.path.abspath(__file__))
    result = subprocess.run([sys.executable, os.path.join(here, "validate_skill.py"), src])
    if result.returncode != 0 and "--force" not in sys.argv:
        print("Validation failed. Fix the errors or use --force.", file=sys.stderr)
        sys.exit(1)
    base = os.path.dirname(src)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    count = 0
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for dirpath, dirs, files in os.walk(src):
            dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
            for f in files:
                if f in EXCLUDE_FILES or f.endswith(".pyc"):
                    continue
                full = os.path.join(dirpath, f)
                z.write(full, os.path.relpath(full, base))
                count += 1
    print(f"Packaged {count} files -> {out}")


if __name__ == "__main__":
    main()

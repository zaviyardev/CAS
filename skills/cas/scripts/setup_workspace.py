#!/usr/bin/env python3
"""Create a project workspace folder tree with a short README in each folder.

Usage:
  python setup_workspace.py --root PATH --template video-editing [--dry-run]
  python setup_workspace.py --root PATH --spec spec.json [--dry-run]

spec.json format: {"folders": {"01_raw": "Raw footage", "06_projects": "Project files"}}
Only creates folders inside --root. Never deletes or overwrites existing files.
"""
import argparse
import datetime
import json
import os
import sys

TEMPLATES = {
    "video-editing": {
        "00_references": "Style frames, sample videos, brand kit.",
        "01_raw": "Raw footage to be edited.",
        "02_broll": "B-roll clips.",
        "03_sfx": "Sound effects.",
        "04_music": "Music tracks (check licenses).",
        "05_graphics": "Logos, overlays, lower thirds, fonts.",
        "06_projects": "Project files, scripts and timelines.",
        "07_exports": "Finished videos.",
        "_engine": "Installed tools and configs.",
        "_logs": "Setup and run logs.",
    },
    "animation-2d": {
        "00_references": "Reference frames and style guides.",
        "01_script": "Scripts, storyboards, voice notes.",
        "02_characters": "Character art and rigs.",
        "03_backgrounds": "Background art.",
        "04_audio": "Voice, music and sound effects.",
        "05_projects": "Animation project files.",
        "06_renders": "Rendered clips.",
        "07_exports": "Finished videos.",
        "_engine": "Installed tools and configs.",
        "_logs": "Setup and run logs.",
    },
    "motion-graphics": {
        "00_references": "Reference frames and style guides.",
        "01_brand": "Logos, colours, fonts.",
        "02_footage": "Source clips and images.",
        "03_audio": "Music and sound effects.",
        "04_compositions": "Compositions and project code.",
        "05_renders": "Rendered clips.",
        "06_exports": "Finished videos.",
        "_engine": "Installed tools and configs.",
        "_logs": "Setup and run logs.",
    },
    "web-dev": {
        "00_references": "Design references and screenshots.",
        "01_brand": "Logos, colours, fonts.",
        "02_content": "Copy, images and data.",
        "03_site": "Source code of the site.",
        "04_builds": "Production builds.",
        "05_reports": "Audit and test reports.",
        "_engine": "Installed tools and configs.",
        "_logs": "Setup and run logs.",
    },
    "generic": {
        "00_references": "Reference material.",
        "01_inputs": "Input files.",
        "02_work": "Work in progress.",
        "03_outputs": "Finished outputs.",
        "_engine": "Installed tools and configs.",
        "_logs": "Setup and run logs.",
    },
}


def safe_join(root, name):
    target = os.path.abspath(os.path.join(root, name))
    if not (target == root or target.startswith(root + os.sep)):
        raise ValueError(f"Refusing path outside root: {name}")
    return target


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--root", required=True)
    p.add_argument("--template", choices=sorted(TEMPLATES))
    p.add_argument("--spec")
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args()

    if a.spec:
        with open(a.spec, encoding="utf-8") as f:
            folders = json.load(f)["folders"]
    elif a.template:
        folders = TEMPLATES[a.template]
    else:
        print("Provide --template or --spec", file=sys.stderr)
        sys.exit(2)

    root = os.path.abspath(a.root)
    try:
        for name in folders:
            safe_join(root, name)
    except ValueError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)
    print(f"{root}/")
    for name, note in folders.items():
        print(f"  {name}/  - {note}")
    if a.dry_run:
        print("\n(dry run, nothing created)")
        return

    os.makedirs(root, exist_ok=True)
    for name, note in folders.items():
        path = safe_join(root, name)
        os.makedirs(path, exist_ok=True)
        readme = os.path.join(path, "README.txt")
        if not os.path.exists(readme):
            with open(readme, "w", encoding="utf-8") as f:
                f.write(f"{name}\n\n{note}\n")
    log = safe_join(root, os.path.join("_logs", "setup-log.md")) if "_logs" in folders else None
    if log and not os.path.exists(log):
        with open(log, "w", encoding="utf-8") as f:
            f.write(f"# Setup log\n\nWorkspace created {datetime.datetime.now().isoformat(timespec='seconds')}\n")
    print("\nWorkspace created.")


if __name__ == "__main__":
    main()

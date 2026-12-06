#!/usr/bin/env python3
"""Fill the creator's links into NOTICE.md, README.md and references/author.md.

Edit config/creator.json first, then run:  python apply_creator_profile.py
Empty links keep the [ADD LINK] placeholder. Afterwards the integrity manifest is refreshed.
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
TARGETS = ["NOTICE.md", "README.md", "references/author.md"]
LABELS = [("whatsapp_channel", "WhatsApp Channel"), ("instagram", "Instagram"), ("tiktok", "TikTok"),
          ("youtube", "YouTube"), ("github", "GitHub"), ("linkedin", "LinkedIn"), ("website", "Website")]
PATTERN = re.compile(r"(<!-- CREATOR-LINKS:START -->\n)(.*?)(<!-- CREATOR-LINKS:END -->)", re.S)


def main():
    cfg_path = os.path.join(ROOT, "config", "creator.json")
    with open(cfg_path, encoding="utf-8") as f:
        cfg = json.load(f)
    links = cfg.get("links", {})
    lines = []
    for key, label in LABELS:
        value = (links.get(key) or "").strip()
        if value and not value.lower().startswith(("http://", "https://", "@")) and len(value.split()) > 3:
            print(f"Warning: '{value}' for {label} is long text; use a link, an @handle or a short phrase like 'Coming soon'.")
        lines.append(f"- {label}: {value or '[ADD LINK]'}")
    block = "\n".join(lines) + "\n"
    extra = os.environ.get("CAS_EXTRA_TARGETS", "")
    targets = TARGETS + [t for t in extra.split(os.pathsep) if t]
    for rel in targets:
        path = rel if os.path.isabs(rel) else os.path.join(ROOT, rel)
        if not os.path.isfile(path):
            print(f"Skipped (missing): {rel}")
            continue
        with open(path, encoding="utf-8") as f:
            text = f.read()
        new, n = PATTERN.subn(lambda m: m.group(1) + block + m.group(3), text)
        if n == 0:
            print(f"No creator-links block in {rel}")
            continue
        with open(path, "w", encoding="utf-8") as f:
            f.write(new)
        print(f"Updated {rel}")
    subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "integrity.py"), "update"], check=False)


if __name__ == "__main__":
    main()

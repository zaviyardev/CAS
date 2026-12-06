#!/usr/bin/env python3
"""Check which common tools are installed and whether the network is reachable.

Usage: python bootstrap_check.py [--tools python,node,npm,git,ffmpeg,ffprobe]
Prints JSON. This script never installs anything. The agent must ask the user
for approval before installing any missing tool.
"""
import json
import shutil
import subprocess
import sys
import urllib.request

DEFAULT = ["python", "pip", "node", "npm", "git", "ffmpeg", "ffprobe"]
VERSION_ARGS = {
    "python": ["--version"], "pip": ["--version"], "node": ["--version"], "npm": ["--version"],
    "git": ["--version"], "ffmpeg": ["-version"], "ffprobe": ["-version"],
}
ALIASES = {"python": ["python", "python3", "py"], "pip": ["pip", "pip3"]}


def find(tool):
    for name in ALIASES.get(tool, [tool]):
        path = shutil.which(name)
        if path:
            return name, path
    return None, None


def version(name, tool):
    try:
        args = VERSION_ARGS.get(tool, ["--version"])
        out = subprocess.run([name] + args, capture_output=True, text=True, timeout=15)
        text = (out.stdout or out.stderr).strip().splitlines()
        return text[0] if text else "unknown"
    except Exception:
        return "unknown"


def network():
    for url in ("https://github.com", "https://pypi.org"):
        try:
            urllib.request.urlopen(url, timeout=8)
            return True
        except Exception:
            continue
    return False


def main():
    tools = DEFAULT
    if "--tools" in sys.argv:
        tools = [t.strip() for t in sys.argv[sys.argv.index("--tools") + 1].split(",") if t.strip()]
    result = {"tools": {}, "network": network()}
    for tool in tools:
        name, path = find(tool)
        if path:
            result["tools"][tool] = {"installed": True, "command": name, "path": path, "version": version(name, tool)}
        else:
            result["tools"][tool] = {"installed": False}
    result["missing"] = [t for t, v in result["tools"].items() if not v["installed"]]
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

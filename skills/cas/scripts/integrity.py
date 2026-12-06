#!/usr/bin/env python3
"""Tamper-evidence for CAS protected files (creator notice, trademark, credits).

Usage:
  python integrity.py update                       (creator: refresh config/integrity.json)
  python integrity.py check [--official URL] [--strict] [--json]

This is tamper-EVIDENT, not tamper-proof: anyone can edit text files. The check lets
users see when a copy differs from the shipped manifest and, if an official manifest
URL is configured in config/creator.json, from the official release.
"""
import hashlib
import json
import os
import sys
import urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
PROTECTED = ["SKILL.md", "NOTICE.md", "TRADEMARK.md", "references/author.md", "config/creator.json"]
MANIFEST = os.path.join(ROOT, "config", "integrity.json")


def digest(rel):
    path = os.path.join(ROOT, rel)
    if not os.path.isfile(path):
        return None
    with open(path, "rb") as f:
        data = f.read().replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def version():
    try:
        with open(os.path.join(ROOT, "VERSION"), encoding="utf-8") as f:
            return f.read().strip()
    except Exception:
        return "unknown"


def current():
    return {rel: digest(rel) for rel in PROTECTED}


def update():
    data = {"cas_version": version(), "algorithm": "sha256", "files": current()}
    os.makedirs(os.path.dirname(MANIFEST), exist_ok=True)
    with open(MANIFEST, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
        f.write("\n")
    print(f"Integrity manifest updated for CAS {data['cas_version']} ({len(PROTECTED)} files).")


def load_json_file(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def official_url(cli):
    if cli:
        return cli
    try:
        return load_json_file(os.path.join(ROOT, "config", "creator.json")).get("official_manifest_url", "") or None
    except Exception:
        return None


def compare(expected, actual):
    changed, missing = [], []
    for rel in PROTECTED:
        want, have = expected.get(rel), actual.get(rel)
        if have is None:
            missing.append(rel)
        elif want != have:
            changed.append(rel)
    return changed, missing


def check():
    as_json = "--json" in sys.argv
    strict = "--strict" in sys.argv
    cli_url = sys.argv[sys.argv.index("--official") + 1] if "--official" in sys.argv else None
    actual = current()
    result = {"cas_version": version(), "local": {}, "official": {}}

    if os.path.isfile(MANIFEST):
        local = load_json_file(MANIFEST).get("files", {})
        ch, mi = compare(local, actual)
        result["local"] = {"status": "ok" if not ch and not mi else "modified", "changed": ch, "missing": mi}
    else:
        result["local"] = {"status": "no-manifest", "changed": [], "missing": []}

    url = official_url(cli_url)
    if url:
        try:
            with urllib.request.urlopen(url, timeout=8) as r:
                off = json.loads(r.read().decode("utf-8")).get("files", {})
            ch, mi = compare(off, actual)
            result["official"] = {"status": "ok" if not ch and not mi else "differs", "changed": ch,
                                  "missing": mi, "url": url}
        except Exception as e:
            result["official"] = {"status": "unreachable", "detail": str(e)[:120], "url": url}
    else:
        result["official"] = {"status": "not-configured"}

    bad = result["local"]["status"] in ("modified",) or result["official"]["status"] == "differs"
    result["ok"] = not bad

    if as_json:
        print(json.dumps(result, indent=2))
    else:
        print(f"CAS {result['cas_version']} integrity: local={result['local']['status']}, "
              f"official={result['official']['status']}")
        for key in ("local", "official"):
            r = result[key]
            for f in r.get("changed", []):
                print(f"  changed ({key}): {f}")
            for f in r.get("missing", []):
                print(f"  missing ({key}): {f}")
        if bad:
            print("This copy differs from the official CAS by Zaviyar. The creator credit stays in place.")
    sys.exit(1 if (bad and strict) else 0)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "update":
        update()
    elif cmd == "check":
        check()
    else:
        print(__doc__)
        sys.exit(2)

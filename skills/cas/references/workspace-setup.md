# Workspace and Environment Setup

CAS can act like a desktop application: it may create folders, write files and install tools on the user's machine. Everything here needs the user's approval and must stay inside the locations the user agreed to.

## Contents
1. Choose the location
2. Folder templates
3. Installing engines
4. Telling the user what goes where
5. Safety rules
6. Logging

## 1. Choose the location

Ask which drive and folder to use (popup of detected drives plus a free-text path). Check free disk space against the plan (video work needs a lot). Confirm the final root path before creating anything.

## 2. Folder templates

Show the planned tree and get approval, then create it with:
`python scripts/setup_workspace.py --root "<path>" --template <name>`
Templates: `video-editing`, `animation-2d`, `motion-graphics`, `web-dev`, `generic`. For other needs pass `--spec spec.json` with a custom folder list. Use `--dry-run` first to print the tree.

Video-editing layout example:
```
<root>/
  00_references/   style frames, sample videos, brand kit
  01_raw/          raw footage
  02_broll/        B-roll clips
  03_sfx/          sound effects
  04_music/        music tracks
  05_graphics/     logos, overlays, lower thirds, fonts
  06_projects/     project files and scripts
  07_exports/      finished videos
  _engine/         installed tools and configs
  _logs/           setup and run logs
```
Each folder gets a small README.txt explaining what belongs there.

## 3. Installing engines

For each tool in the approved plan:
1. State the tool, version, size, license, why it is needed.
2. Ask approval (popup: install, skip, or stop).
3. Check if already installed first (`bootstrap_check.py`); skip if present.
4. Install with the official method (OS package manager, `pip`, `npm`) into the workspace `_engine` or the standard location. Prefer user-level installs over system-wide ones.
5. Verify with a version command and a tiny smoke test.
6. Log the result. On failure, show the error, try one documented fix, then ask the user.

Install one tool at a time. Never run unknown scripts piped from the internet. Never use elevated rights without asking, and explain why when needed.

## 4. Telling the user what goes where

After setup, give a short, friendly drop-off guide. Example for video editing: "Put your raw clips in `01_raw`, your B-roll in `02_broll`, sound effects in `03_sfx`, music in `04_music`, logos and fonts in `05_graphics`, and style references in `00_references`." Tell them they can rename files freely, and that the agent will read the folders when they ask for an edit.

## 5. Safety rules

- Only write inside the approved root. `setup_workspace.py` refuses paths that escape it.
- Never delete the user's files. Never overwrite without asking.
- Do not store secrets in the workspace in plain text unless the user insists, and warn if they do.
- Respect licenses of downloaded assets and tools; do not download copyrighted media.

## 6. Logging

Write `_logs/setup-log.md` (the script starts it) and append every install, version, date and result. Update `.cas/session.json` with the workspace path so the generated skill and later runs can find it.

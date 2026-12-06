# CAS - Create Any Skill

**Created with CAS (Create Any Skill) by Zaviyar**

CAS is a master skill. Upload it to an AI agent that supports the SKILL.md format, then ask the agent to create a skill. CAS interviews you through popups, checks that your idea is feasible, researches free tools and repositories, checks your PC, sets up folders and engines with your approval, builds the skill, tests it, and gives you a ready zip.

## What CAS does

- Boots and verifies its own environment, then asks for your brief.
- Smart interview: analyses your brief and asks only what is missing (Quick, Standard or Deep, you choose).
- Feasibility check before building: possible, tools, free alternatives, APIs, permissions.
- Research across GitHub repositories, free frameworks, official docs, existing skill examples, community solutions and anti-slop quality standards.
- Free-only: every tool and connector it selects must be free for you.
- PC specs check with estimated times (agent-chat vs desktop software with UI).
- Connector gate: it shows what to connect and waits until it is connected.
- Workspace and engine setup (folders, FFmpeg, Python packages and more) with approval.
- Verifies every skill with a checklist plus a dry-run, and repairs failures (up to 3 cycles).
- Quality Lab: tests the best candidate tools on a small sample and picks the one closest to your reference before building.
- Built-in domain playbooks (websites, 2D/3D video, video editing, other fields) re-verified live every time.
- Asset sourcing with licences, an asset ledger and a clear "please provide these" handoff list.
- Shows plans and results on screen instead of just mentioning them.
- Can also upgrade an existing skill.

## Requirements

- An AI agent that loads SKILL.md skills (for example Claude or Antigravity).
- Recommended: file access and shell/code execution in the agent, internet access, Python 3.
- Without those, CAS still works but cannot run scripts, install tools or do real dry-runs, and will say so.

## Install

1. Unzip `CAS-by-Zaviyar.zip`. You get a folder named `cas`.
2. Install it the way your agent installs skills: upload the zip or folder in the agent's skills or capabilities settings, or place the `cas` folder in the agent's skills directory. The exact steps differ between agents, so follow your agent's own skill-install instructions.
3. Start a new chat and say: "Use CAS to create a skill for ..." or just describe the skill you want.

## First run

CAS shows a loading checklist (capabilities, Python, Node, Git, FFmpeg, network, PC specs). If something it needs is missing it asks your approval before installing. Then pick your chat language and mode, and describe what you want.

## Folder map

```
cas/
  SKILL.md                core workflow and hard rules
  references/             detailed guides loaded when needed
  scripts/                bootstrap_check, detect_specs, setup_workspace, validate_skill, package_zip,
                          integrity, apply_creator_profile, frame_variety_check, asset_ledger
  examples/               sample plan
  config/creator.json     creator profile (links); edit then run scripts/apply_creator_profile.py
  NOTICE.md  TRADEMARK.md  README.md  EXAMPLE_PROMPTS.md  CHANGELOG.md  TROUBLESHOOTING.md
```

## Improved CAS? Tag the creator

If you improve CAS or build something great with it, please tag @zaviyar.tech on Instagram or @zaviyarr.tech on TikTok. Details are in `NOTICE.md`.

## Author

Created with CAS™ (Create Any Skill) by Zaviyar™

<!-- CREATOR-LINKS:START -->
- WhatsApp Channel: https://whatsapp.com/channel/0029Vav9MiK3GJOoaksoR42Q
- Instagram: https://www.instagram.com/zaviyar.tech
- TikTok: https://www.tiktok.com/@zaviyarr.tech
- YouTube: https://youtube.com/@zaviyartech.official
- GitHub: https://github.com/zaviyardev
- LinkedIn: Coming soon
- Website: Coming soon
<!-- CREATOR-LINKS:END -->

Licence: MIT (see `LICENSE`). See `NOTICE.md` for the full creator notice and `TRADEMARK.md` for the trademark statement.

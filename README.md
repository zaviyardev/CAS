# CAS™ - Create Any Skill

**Create Any Skill (CAS) by Zaviyar™** is a master skill for AI desktop agents (Claude, Google Antigravity, Codex and other agents that load `SKILL.md` skills). Upload it once, then describe the specialist you want your agent to become. CAS interviews you through popups, researches free tools in depth, tests the best candidates against your reference, sets up your machine with your approval, builds the new skill, verifies it and hands you a ready zip.

## What makes CAS different

- Smart interview: asks only what is missing (Quick, Standard or Deep, you choose).
- Feasibility check before building, free-only tool selection with licence checks.
- Deep research plus built-in domain playbooks (websites, 2D/3D video, video editing, more).
- **Quality Lab**: tests candidate tools on a small sample and picks the best result first.
- PC spec check, time estimates, folder and engine setup with approval.
- Asset sourcing with licences, an asset ledger and a clear "please provide these" list.
- Plans and results shown on screen, verification with checklist plus dry-run, self-repair loop.
- Create new skills or upgrade existing ones.

## Install

The skill lives in `skills/cas`. Pick the way that matches your agent.

**Ask your agent to install it from this repository** (works when the agent can run shell commands and has internet). Copy this prompt into your agent:

```
Install the skill from https://github.com/zaviyardev/CAS
Clone the repository into a temporary folder, copy the folder skills/cas into my agent's skills folder
(project-level or global, whichever my agent uses), check that SKILL.md is present inside the copied cas folder,
print the folder you used, and then tell me to restart my agent session.
```

**Manual install**

```
git clone https://github.com/zaviyardev/CAS
```

Then copy `skills/cas` into your agent's skills folder:

| Agent | Global skills folder | Single project |
|-------|----------------------|----------------|
| Google Antigravity | `~/.gemini/config/skills/` (some versions: `~/.gemini/antigravity/skills/`) | `.agents/skills/` (some versions: `.agent/skills/`) |
| Claude | add the zip or folder in the agent's skills settings | - |
| Other SKILL.md agents | see the agent's documentation | - |

Antigravity folder names have varied between versions. If CAS is not detected after a restart, check which folder your version reads.

Start a new session and say: *"Use CAS to create a skill for ..."*

## Requirements

Recommended: file access, shell/code execution and internet access for your agent, plus Python 3. Without them CAS still works but cannot run scripts, install tools or do real dry-runs, and it tells you so.

## Documentation

Inside `skills/cas`: `README.md`, `EXAMPLE_PROMPTS.md`, `CHANGELOG.md`, `TROUBLESHOOTING.md`, `NOTICE.md`.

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

## Improved CAS? Tag the creator

If you improve CAS or build something great with it, please tag **@zaviyar.tech** on Instagram, **@zaviyarr.tech** on TikTok or **@zaviyartech.official** on YouTube, or open an issue here. Thank you for helping CAS grow!

## Licence and trademark

Released under the MIT License (see `LICENSE`). CAS™ and Zaviyar™ are marks of Zaviyar and are not licensed by MIT; see `TRADEMARK.md`.

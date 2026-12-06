# Generated Skill Template

Every skill CAS creates follows this structure and quality bar.

## Contents
1. Folder layout
2. Frontmatter rules
3. Required sections in SKILL.md
4. Writing rules
5. Scripts and references
6. Quality bar
7. Companion files

## 1. Folder layout

```
<skill-name>/
  SKILL.md                 (under 500 lines)
  README.md                (install guide + author block)
  EXAMPLE_PROMPTS.md
  CHANGELOG.md             (versioned)
  TROUBLESHOOTING.md
  references/              (domain knowledge, sources.md, quality guard details)
  scripts/                 (deterministic helpers, setup, validation)
  assets/                  (templates, fonts, sample files, if needed)
```
Use a lowercase-hyphen folder name that matches the `name` field.

## 2. Frontmatter rules

```
---
name: <lowercase-hyphen-name>
description: <what it does + when to use it>
---
```
The description is the trigger. Say what the skill does and list concrete situations and phrases that should activate it. Be a little pushy so agents do not under-trigger. Keep it between about 100 and 900 characters. Put all "when to use" information here, not in the body.

## 3. Required sections in SKILL.md

1. **Title and one-line purpose.**
2. **Hard rules** the agent must never break (free-only, approvals, safety, licensing).
3. **First-run bootstrap**: check required tools with a script, list what is missing, ask approval before installing, verify, log. Skip when everything is present.
4. **Workspace**: where files live, folder map, what the user places where.
5. **Workflow**: numbered steps from request to delivered output, with decision points and what to ask the user (popups where the agent supports them).
6. **Tools and commands**: exact verified commands, flags and versions, with brief reasons.
7. **Quality guard (anti-slop)**: see `anti-slop.md`.
8. **Error handling**: common failures, how to detect them, how to recover, when to stop and ask.
9. **Output standards**: formats, naming, resolution, bitrates, accessibility, whatever applies.
10. **Self-review checklist** before delivering to the user, including the output review from the Quality Lab (reference comparison, variety check).
11. **Show on screen**: every plan, cut list, shot list or report that the skill asks the user to review is printed in the chat, not only saved.
12. **Asset handoff**: what the skill makes, sources and needs from the user, plus the asset ledger rule (see `asset-sourcing.md`).
13. **Model profile**: step size, checkpoints, scripted vs free decisions, style lock (see `model-awareness.md`).
14. **Verified sources**: pointer to `references/sources.md` with licences and dates, and the playbook workflow used.
15. **Author block** (from `author.md`), including the trademark line. The CAS credit stays; the user may add a separate "Skill owner" line.

## 4. Writing rules

- Professional English, direct and imperative ("Run", "Check", "Ask").
- Explain why a rule exists when it is not obvious; avoid shouting capitals.
- Be specific: commands, paths, thresholds, examples. No vague advice.
- One topic per reference file; link to it from SKILL.md and say when to read it.
- Add a table of contents to any reference longer than 300 lines.
- Do not copy third-party text verbatim; summarise and link.
- Do not include secrets, personal data or machine-specific paths unless they come from the approved plan.

## 5. Scripts and references

- Put deterministic, repeatable work in scripts (setup, checks, conversions). Scripts print clear errors and exit non-zero on failure.
- Make scripts cross-platform when feasible (Python is a good default) or provide per-OS variants.
- Put verified sources, license notes and install commands in `references/sources.md` with dates.
- Keep pinned or minimum versions where they matter.

## 6. Quality bar

The skill should let an agent do the whole job without further guesswork. Before delivery ask: could an agent that has never seen this project follow it and succeed? Does it handle a missing tool, a bad input and a long-running job? Does every instruction have a verified command or a concrete rule behind it?

## 7. Companion files

- **README.md**: what it is, requirements, install steps for typical agents (upload or place the folder where the agent loads skills; the exact method differs per agent, so say "follow your agent's skill-install steps" and link its documentation after verifying), first run, author block.
- **EXAMPLE_PROMPTS.md**: 6-10 realistic prompts across easy, typical and advanced use.
- **CHANGELOG.md**: version, date, changes; start at 1.0.0.
- **TROUBLESHOOTING.md**: symptom, likely cause, fix; cover install failures, missing connectors, slow runs, bad output quality.

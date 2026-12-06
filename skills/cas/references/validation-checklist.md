# Validation, Dry-Run and Self-Improvement

## Contents
1. Automated checklist
2. Manual review checklist
3. Dry-run protocol
4. Self-improvement loop
5. Reporting

## 1. Automated checklist

Run `python scripts/validate_skill.py <skill-folder>`. It checks:
- SKILL.md exists with valid frontmatter (`name`, `description`), name is lowercase-hyphen and matches the folder.
- Description length is sensible and mentions when to use the skill.
- SKILL.md is at most 500 lines.
- Every `references/...`, `scripts/...`, `assets/...` path mentioned exists.
- Required sections are present (hard rules, first-run, workflow, quality guard, error handling, self-review, author).
- Companion files exist (README, EXAMPLE_PROMPTS, CHANGELOG, TROUBLESHOOTING).
- Python scripts compile.
- No leftover placeholders (TODO, lorem, unfilled brackets) except the author link placeholders, which produce a warning.
- No obvious paid-only markers (subscription, paid plan, credit card required) outside rejection notes.
Errors must be fixed. Warnings must be reviewed and either fixed or explained.

## 2. Manual review checklist

- Does the plan the user approved match what was built (tools, folders, workflow)?
- Are all tools free for this user, with license notes recorded?
- Is every command verified against current docs?
- Are approvals required before installs and system changes?
- Is the anti-slop guard specific to the domain?
- Is the first-run bootstrap correct for the user's OS?
- Are language rules right (skill in English, chat per the user's choice)?
- Was the plan printed on screen before approval (not only saved)?
- Did the Quality Lab run, and does the chosen pipeline match the evidence?
- For video: did `frame_variety_check.py` pass, and was one sample compared with the reference?
- For web: was the unslop pass run (when the playbook requires it) and credited?
- Are external assets in the ledger, with licences, and is the asset handoff list complete?
- Does the skill include a model profile and honest expectations?

## 3. Dry-run protocol

Pick 2-3 realistic test tasks:
1. A typical request.
2. An edge case (odd input, large file, unusual setting).
3. A failure case (required tool missing, wrong path, no internet).

If the agent can run code: execute the skill's scripts and setup steps in a temporary folder, run a small real sample (for example render a 3-second clip, generate one page, process one file), and check that outputs exist and meet the output standards. Review one output against the quality guard.

If the agent cannot run code: walk through each task step by step against the skill text, mark every point where it is ambiguous or unverified, and tell the user the dry-run was a walkthrough, not an execution.

Record results in `.cas/iterations/run-<n>.md`: tasks, steps, pass/fail, evidence.

## 4. Self-improvement loop (max 3 cycles)

On any failure:
1. **Identify** the exact error or flaw (message, step, output).
2. **Root cause**: instruction unclear, wrong command, missing prerequisite, script bug, wrong assumption, or environment limit.
3. **Improve**: fix the skill's instructions or scripts. Prefer fixing causes over adding warnings.
4. **Re-run** the checklist and the same dry-run tasks.
5. Stop when everything passes, or after 3 cycles.

If it still fails: explain the failure in plain words, say whether it comes from the skill, the tools or the environment, state what is not fixable, and ask the user how to proceed (accept the limit, narrow scope, or try another tool).

## 5. Reporting

Give the user a short verification report: checklist result (errors/warnings), dry-run tasks and outcomes, number of improvement cycles, known limits. Never claim success for anything that was not actually tested.

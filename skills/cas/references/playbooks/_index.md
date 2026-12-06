# Domain Playbooks

A playbook is the author's curated starting point for a domain: standard workflow, quality bar and a shortlist of tools and repositories. It never replaces live verification. Every item must be re-checked (exists, licence, maintenance, fit for this user's machine and team size) in the research phase, and anything that fails is dropped or flagged.

## Contents
1. How to use playbooks
2. Available playbooks
3. Discovery protocol for domains without a playbook
4. Rules that apply to every playbook
5. Adding a new playbook

## 1. How to use playbooks

1. Match the interview's domain to one or more playbooks below (a project can need several, for example a 2D video skill with a landing page).
2. Load only the matching playbook files.
3. Treat the playbook's list as the first candidates. Research may add or remove items.
4. Feed the candidates into the Quality Lab.
5. Copy the playbook's workflow and quality bar into the generated skill, with verified sources recorded in its `references/sources.md`.

## 2. Available playbooks

| Domain | File |
|--------|------|
| Websites and web apps (premium look, 3D, motion, final unslop pass) | `website.md` |
| 2D / 3D / motion-graphics video generation (shorts, explainers) | `video-2d-3d.md` |
| Video editing and long-form production (footage, captions, stock, assets) | `video-editing.md` |
| Automation, software, content pipelines, research, design | `other-domains.md` |

## 3. Discovery protocol for domains without a playbook

1. Define the outcome and who judges quality (a viewer, a customer, a compiler, a client).
2. Search for how practitioners in that field work today: communities, tutorials, reference projects, award or showcase sites, official docs.
3. Find the free tools and repositories that practitioners actually use; check stars, recent activity, issues, licence.
4. Find the field's quality failures ("slop") and the tools or standards that fix them (`anti-slop.md`).
5. Find the asset needs and where free, licensed assets come from (`asset-sourcing.md`).
6. Draft a temporary playbook: workflow, shortlist, quality bar, asset handoff, checks.
7. Run the Quality Lab on the top candidates.
8. Offer to save the temporary playbook as a new file for future runs (see section 5).

## 4. Rules that apply to every playbook

- Free-only and licence-aware: if a tool is free only for individuals or small teams, ask the user's situation and say which side they are on.
- Best result first: the Quality Lab decides, not habit.
- Show, never just mention: print research tables and plans on screen.
- Credit sources: respect licences that require attribution (several recommended tools do) and put credits in the generated skill and its output.
- No invented facts: verification dates and licence notes go into `references/sources.md`.

## 5. Adding a new playbook

Create `playbooks/<domain>.md` with: purpose, standard workflow, quality bar, anti-slop signatures, candidate shortlist (name, role, licence status, verified date or "unverified"), asset needs, automated checks, final pass. Add it to the table above. Keep it under about 200 lines and re-run `validate_skill.py`.

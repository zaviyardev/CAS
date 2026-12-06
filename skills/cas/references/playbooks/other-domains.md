# Playbook: Automation, Software, Content Pipelines, Research, Design

Starting seeds for common domains outside video and web. Use the discovery protocol in `_index.md` to go deeper, and verify everything live.

## Contents
1. Automation agents
2. Desktop software and tools
3. Content and channel automation (for example YouTube)
4. Research and writing
5. Design and graphics
6. Any other domain

## 1. Automation agents

Workflow: define trigger, inputs, systems touched, outputs, schedule, failure handling and approval points. Tools to evaluate: Python or Node scripts, OS schedulers (cron, Task Scheduler), Playwright for browser tasks (respect each site's terms), SQLite for state. Quality bar: idempotent runs, logs, dry-run mode, secrets kept out of code, human approval before irreversible actions. Check: run on sample data and a failure case.

## 2. Desktop software and tools

Workflow: user stories, UI sketch, stack choice by research (for example a cross-platform GUI framework the agent can drive well), packaging, tests. Quality bar: clear UI states, error messages, installer, no telemetry without consent. Check: build, run, package on the user's OS. Time estimates must include UI design and build time.

## 3. Content and channel automation

Pipeline: niche and format, topic research, script, voice, visuals (route to the video playbooks), captions, thumbnail, metadata, upload through the platform's official free API or manual step. Respect platform policies and licensing; do not use unlicensed media; disclose synthetic media where the platform requires it. Check: policy review list, ledger of assets, dry-run to a private upload or local export.

## 4. Research and writing

Workflow: question definition, source plan, collection, cross-checking, synthesis, citations. Quality bar: primary sources, dates, no invented citations, short quotes only with credit. Slop signatures: filler intros, buzzwords, uniform rhythm. Check: every claim traceable to a source.

## 5. Design and graphics

Workflow: brand kit, reference styles, grid and type scale, layouts, export sizes. Free tools to evaluate: Inkscape, GIMP, Krita, Penpot, Pillow and ImageMagick for scripting. Quality bar: consistent system, contrast, alignment, no stock-template look. Check: review against references at actual sizes.

## 6. Any other domain

Run the discovery protocol, build a temporary playbook, run the Quality Lab, and offer to save the playbook. Domains are open-ended; CAS must never answer "unsupported" before researching how practitioners work and what free tools exist.

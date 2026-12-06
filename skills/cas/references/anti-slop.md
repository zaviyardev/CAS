# Anti-Slop Detection and Quality Guard

"AI slop" is output that looks generic, templated and unconsidered. Every skill CAS creates must include a quality guard so its output does not read as slop.

## Contents
1. Detect whether the domain has slop
2. Research current standards
3. Seed signatures by domain
4. Writing the quality guard into the generated skill
5. Verification

## 1. Detect

For the target domain ask: if a default model did this task with no taste, what would the typical result look like, and would an expert instantly call it low quality? If yes, the domain has slop. CAS decides this itself. Almost every creative or content domain does: web and UI, graphic design, video and animation, writing and copy, music, presentations, code structure, data visualisation.

## 2. Research current standards

Run the anti-slop part of the research phase (see `research-engine.md`, source class 6):
- Search GitHub for tools, rule sets, prompt guides and "unslop" or "de-AI" style repositories relevant to the domain (for web and UI work there are public repositories that turn generic AI-built sites into professional-looking ones; find the best current one, verify it and its license).
- Look for design-system guidance, style guides, editorial standards and checklists from respected sources.
- Look at how experts critique bad examples.

Verify every source exactly like any other candidate. Record it in the generated skill's `references/sources.md`.

## 3. Seed signatures (starting points, not a replacement for research)

**Web / UI**: stock purple-blue gradients, default system or overused fonts used without a type scale, everything centred, identical rounded card grids, emoji as icons, vague hero copy, no real content hierarchy, inconsistent spacing, missing hover/focus/empty/error states, low contrast, no responsive thought, placeholder images.

**Design**: generic stock layouts, no grid, too many typefaces, weak contrast, no brand system.

**Video / animation**: default transitions on every cut, no pacing rhythm, flat audio mix, robotic voice with no pauses, captions without timing care, repetitive stock motion, no visual hierarchy, inconsistent frame style.

**Writing / copy**: filler openers and closers, stacked buzzwords, uniform sentence rhythm, empty superlatives, lists where prose is better, no concrete detail or examples.

**Code**: boilerplate without need, over-abstraction, dead comments, no error handling, no tests, inconsistent naming.

## 4. Writing the quality guard

In the generated skill add a section "Quality guard (anti-slop)" containing:
- The domain's slop signatures (specific, observable).
- The positive standard: what professional work looks like here (concrete rules, ranges, examples).
- A pre-delivery self-review checklist the agent runs on its own output.
- Tools or repositories to use for cleanup, with verified install steps.
- A rule to revise before showing the user, not after.

## 5. Verification

During the dry-run (see `validation-checklist.md`), review one sample output against the guard. If the sample shows any listed signature, strengthen the guard and rerun.

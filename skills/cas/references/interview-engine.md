# Smart Interview Engine

Goal: collect exactly what is needed to build an excellent skill, with the fewest questions.

## Contents
1. Intent analysis
2. Requirement slots by domain
3. Depth modes
4. Asking rules (popups)
5. Reference frames and assets
6. Output of this phase

## 1. Intent analysis (do this silently before asking anything)

From the brief and earlier answers, extract:
- **Domain** (video editing, 2D animation, motion graphics, web development, design, content creation, automation, desktop software, research, writing, data, other).
- **Outcome**: what finished thing the user wants produced (a video, a site, a posting pipeline, a tool).
- **Audience / platform**: where the output goes (YouTube, Instagram, client site, internal use).
- **Constraints already stated**: budget (must be free), OS, drive, time, quality bar, language.
- **Autonomy level**: fully automatic, step-by-step with approvals, or hybrid.

Then fill the requirement slots below. Mark each slot `known`, `inferred` (state your inference and confirm in one batched popup), or `missing`. Ask only about `missing` slots and risky `inferred` ones.

Example: brief "I need a YouTube automation skill". Known: domain = content automation, platform = YouTube. Missing: niche, faceless or on-camera, long-form or Shorts, which steps to automate (script, voice, edit, thumbnail, upload), voice source, posting cadence, upload method (manual, YouTube API, scheduler). Ask those, not generic questions about colour or name.

## 2. Requirement slots by domain

Universal slots (every skill): trigger phrases, expected outputs and formats, quality bar, autonomy level, error behaviour, user's OS and drive, files the user already has.

**Video editing**: input footage types, target platform and aspect ratio, resolution and fps, editing style (fast cuts, cinematic, tutorial), captions and language, music and sound-effect handling, B-roll source, colour treatment, export format, batch or single.

**2D animation / motion graphics**: art style (flat, cut-out, hand-drawn, kinetic typography), character or no character, script/voice source, asset sources (own, open-licensed), frame rate and size, transitions, brand colours and fonts, loop or linear, reference frames.

**Web development**: site type, pages, stack preference (or "choose for me"), design direction, brand assets, content source, SEO and accessibility needs, hosting target (free), anti-slop strictness, interactivity.

**Design**: deliverable types (posters, social, UI), brand kit, formats and sizes, tooling, reference styles.

**Automation agent**: trigger, systems touched, data in/out, schedule, failure handling, human approval points, secrets handling.

**Desktop software**: platform, language/framework preference, core features, offline or online, packaging, UI style.

**Content creation / writing / research**: voice and tone, formats, sources allowed, fact-checking rules, publishing path.

For a domain not listed, derive slots from the outcome: inputs, process, outputs, quality criteria, failure modes, environment.

## 3. Depth modes (user picks by popup)

- **Quick**: confirm only blocking slots. Typically 3-6 questions in 1-2 popup groups. Use sensible defaults for the rest and list them in the plan so the user can still change them.
- **Standard**: blocking slots plus quality and workflow slots. Typically 8-15 questions.
- **Deep**: everything in Standard plus technical detail: exact versions, codecs, naming conventions, error budgets, performance targets, logging, test cases. Typically 15-30 questions, still skipping anything already known.

Never exceed the mode's budget just to be thorough. If a slot is unimportant for the outcome, skip it.

## 4. Asking rules

- Max 3 questions per popup group, each with 2-4 short, mutually exclusive options (use multi-select where several can apply). Always include an "Other / type my own" path.
- Put the recommended option first and label it "(recommended)" when you have a reason.
- Do not ask yes/no questions in free text. Use a popup.
- Batch related questions. Stop and summarise understanding after each group in two or three lines.
- If an answer contradicts an earlier one, point it out and ask which to keep.
- Free-text is only for the brief, links, paths, names.

## 5. Reference frames and assets

For visual domains, if the user gave no visual reference, ask for one. Offer by popup: upload 3-5 reference frames or screenshots, share a sample video link, describe the style in words, or let CAS propose three style directions to choose from.

Explain precisely what is wanted ("one frame each of your favourite opening, a mid-scene, and an ending, as PNG or JPG") and where to place them (the workspace `00_references` folder, see `workspace-setup.md`). Record style findings (palette, line weight, motion feel, pacing) in the plan.

## 6. Output of this phase

A short "Understanding summary": domain, outcome, audience, slot table (known/inferred/missing resolved), defaults applied, open risks. Save it in `.cas/session.json` and carry it into feasibility and the plan.

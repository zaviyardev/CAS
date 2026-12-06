# Model Awareness

The quality of what an agent produces is limited by the model behind it, the tools it can run and the clarity of the instructions. CAS must plan for this honestly.

## Contents
1. Ask about the model
2. Profiles
3. What to change in the generated skill
4. Expectation setting

## 1. Ask about the model

Use a popup: "Which kind of model will run this skill?" Options: free or fast tier, standard tier, top tier, not sure. If the agent exposes its model name, record it. This is not a gatekeeping question; it only tunes the skill.

## 2. Profiles

- **Light (free or fast models)**: weaker long-horizon planning, more drift from instructions, less consistent taste. Strategy: small steps, explicit checklists, templates and scripts that do the heavy and repetitive work, fewer open-ended creative decisions, automated checks after every step.
- **Standard**: balanced; moderate autonomy with checkpoints.
- **Strong**: more autonomy and richer creative judgement; still keep checks.

## 3. What to change in the generated skill

For the chosen profile the generated skill's SKILL.md includes a "Model profile" section stating:
- Step size and checkpoints (Light: confirm after each stage; Strong: after milestones).
- Which decisions are scripted or template-driven (Light) and which are left to the model.
- Mandatory automated checks (variety check, loudness, screenshots, link checks).
- A retry policy: on a failed check, fix and rerun up to 3 times before asking the user.
- A "style lock": a short written style guide (palette, type, motion feel, pacing, shot list) created once from the reference and re-read at every stage so weaker models do not drift.
- A shot list or section list written before any rendering, so repetition is caught on paper first.

## 4. Expectation setting

Tell the user plainly, on screen: output quality depends on the model and hardware; with a light model expect solid but plainer creative results, and the skill will lean on templates and checks to keep the floor high. Offer to re-tune the skill later if they switch to a stronger model (Upgrade mode). Never imply that the skill alone guarantees a particular quality.

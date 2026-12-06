# Quality Lab - Best Result First

Purpose: choose the pipeline that gives the best result for this user's target before building the real project. This prevents the failure pattern "build with the easy option, discover the output is repetitive or off-reference, then offer the better option afterwards".

## Contents
1. When to run it
2. Define the target
3. Shortlist candidates
4. Build the spike
5. Score
6. Decide and show the evidence
7. Pre-delivery output review
8. Limits and honesty

## 1. When to run it

Always for creative or visual output (video, animation, web design, graphics, audio). For purely mechanical automation, run a lighter version (compare reliability and speed). Skip only if the user explicitly supplied the exact tool and accepts the risk; note that in the plan.

## 2. Define the target

Write down, on screen:
- **Reference**: the user's reference frames, screenshots, sample videos or links. If none exist, ask for them (see `interview-engine.md` section 5) or propose three style directions and let the user pick one.
- **Success criteria** (measurable where possible): style match, scene and composition variety, motion quality, text legibility, audio quality, resolution, render time, file size, accessibility, performance score.
- **Constraints**: free-only licensing, the user's hardware tier, delivery mode, deadline.

For short-form video also define: hook in the first 2 seconds, minimum number of distinct scenes or compositions, maximum time any single static composition stays on screen, and caption legibility.

## 3. Shortlist candidates

Pick 2-4 pipelines from the research: always include the safest option, the most ambitious option that is plausible on this hardware, and any option the playbook flags as strongest for this domain. Check each one's licence for this user first (for example a framework that is free only for individuals or very small teams).

## 4. Build the spike

For each candidate build the smallest representative sample that exercises what matters:
- Video / animation: one real scene of 3-6 seconds with text, a camera or composition change, and audio sync.
- Web: one hero section plus one content section with the planned motion.
- Design: one hero asset.
Use the same content and the same reference for every candidate. Time-box each spike (for example 15-30 minutes of agent work) and record the real render or build time on the user's machine.

## 5. Score

Use a table with weights that match the user's priorities. Default weights: closeness to reference 30, variety and visual richness 20, motion/interaction quality 15, automation and reliability 15, speed on this hardware 10, licence fit 10. Score 0-5 per criterion, with one line of evidence each. Support the visual score with automated checks where possible:
- `scripts/frame_variety_check.py <video>` for repetition and static runs.
- Resolution, fps, loudness (FFmpeg), accessibility and performance audits for web (for example Lighthouse via the free CLI).

## 6. Decide and show the evidence

Print on screen: the target, the candidate table, the scores, the evidence (render times, variety numbers, what each sample looked like against the reference) and a clear recommendation. State honestly if the best-scoring candidate is slower, heavier or needs a licence the user may not qualify for, and show the next best with the expected quality gap. Ask the user to confirm by popup (Use recommended, Choose another, Run another spike). Record the decision and evidence in the plan and in `references/sources.md` of the generated skill.

Do not present the weaker option as an equal choice. Recommend, evidence, then let the user override.

## 7. Pre-delivery output review (applies to every real output later)

Before the user sees the first real output, CAS and the generated skill must review it themselves:
1. Compare it with the reference (style, palette, composition, pacing).
2. Run the variety check (video) or screenshot + anti-slop review (web).
3. If the output shows one repeated frame or composition, a static background for most of the runtime, default-looking styling or reference drift, fix it and re-render before showing it.
4. Tell the user what was checked and what remains imperfect.

## 8. Limits and honesty

If the agent cannot run code, score by desk research, mark confidence low, and say the lab was not executed. If a free model limits creative judgement (see `model-awareness.md`), say so and lean on deterministic scripts, templates and checklists rather than free-form taste.

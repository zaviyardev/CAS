# Playbook: 2D, 3D and Motion-Graphics Video Generation

Goal: videos (shorts, explainers, promos) generated from code or scripted pipelines with real visual variety and fidelity to the user's reference.

## Contents
1. Candidate pipelines
2. Choosing with the Quality Lab
3. Standard workflow
4. Short-form (vertical) bar
5. Variety and repetition guard
6. Assets
7. Checks

## 1. Candidate pipelines (verify each live)

| Candidate | Type | Licence status | Notes |
|-----------|------|----------------|-------|
| Remotion | React video framework, headless rendering, strong ecosystem, 3D via three.js integration | Free for individuals and organisations of up to 3 people, including commercial and automation use; larger companies need a paid Company License (verified 2026-12). Source-available, not open source | Ask the user's team size before choosing |
| HyperFrames (HeyGen) | HTML/CSS and seekable animations to video | Apache-2.0 per a third-party comparison (2026); verify on the repository | No company-size threshold reported; newer project, check maturity |
| Revideo | TypeScript generator-based animation to video; canvas-based; audio support | MIT (verified 2026-12 via repository and comparisons) | Narrower than DOM-based tools, strong for vector animation |
| Motion Canvas | Standalone animation editor in TypeScript | MIT; last stable release reported Dec 2024 | Editor-centred, not library-first |
| Blender | Full 3D and 2D animation, renders locally | Open source (GPL), re-verify | Highest 3D fidelity; heavier setup and render times; scriptable with Python |
| Manim Community | Python animations for explainers and maths | Open source, re-verify | Great for diagrams and equations |
| FFmpeg | Assembly, encoding, audio mixing, filters | Open source, re-verify | Always part of the pipeline |
| Lottie / SVG animation | Vector motion assets | Tool-dependent, verify | Good for icons and UI-like motion |

Research may add better options. The user named Remotion and HyperFrames, so both must be evaluated.

## 2. Choosing with the Quality Lab

Run `quality-lab.md`. Typical shortlist for a 2D short: the user's preferred code framework (Remotion or HyperFrames or Revideo), plus Blender when 3D depth or complex camera work is the reference. Judge on closeness to the reference, variety, render time on the user's hardware, licence fit and reliability. A fully scripted code pipeline wins when automation and consistency matter; Blender wins when the reference needs true 3D lighting and camera. Show the evidence and recommend one.

## 3. Standard workflow

1. Brief, reference frames and style lock (palette, line weight, motion feel, typography, aspect ratio, fps).
2. Script or narration, then a **shot list**: for every beat, the composition, camera or layout change, assets and motion. Write it before rendering.
3. Asset plan (create / source / user provides) and the handoff checklist.
4. Build scenes from reusable components; one scene per beat.
5. Voice and audio: user voice, or a free licensed text-to-speech engine if the user accepts it; mix with FFmpeg to a loudness target.
6. Captions timed from the audio (free speech-to-text), styled to the style lock.
7. Render a low-resolution preview, run the checks, then render final.
8. Self-review against the reference before showing the user.

## 4. Short-form (vertical) bar

Default 1080x1920, 30 fps. Hook within the first 2 seconds. A new composition, framing or visual element every 2-4 seconds. Large legible captions with safe margins. Clear audio. Strong last beat or loop. Adjust to the user's platform and reference.

## 5. Variety and repetition guard

The most common failure is one composition repeating, as if the whole video was filmed in one place. Prevent it:
- The shot list must contain several distinct compositions, backgrounds or camera positions.
- Never reuse one static background for most of the runtime.
- After rendering, run `python scripts/frame_variety_check.py <video> --min-scenes N --max-static 4`. Fix and re-render on failure.

## 6. Assets

Follow `asset-sourcing.md`: create graphics procedurally or from open-licensed sources, source stock media from verified free sites, keep an assets ledger, and ask the user for what cannot be created (own footage, voice, brand assets). Characters: user-supplied art, openly licensed art, or locally run free image models only if the user's hardware allows and the model licence permits it.

## 7. Checks

Frame variety check, resolution and fps check (`ffprobe`), loudness check, caption timing review, reference comparison. Report results to the user.

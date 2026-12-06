# Starter Registry of Free Tools (unverified seed list)

This is a starting point only. Tool status, licenses and install commands change. **Always verify live** (see `research-engine.md`) before recommending anything. Items are chosen because they are commonly free; licensing conditions may still apply.

## Video, audio, animation
- FFmpeg: command-line video/audio processing. Open source.
- Programmatic video frameworks (React/JS or Python based): check the license carefully; some are free only for individuals or small teams. Candidates the user named: Remotion, HyperFrames. Verify both.
- MoviePy (Python), OpenCV (Python): scripted editing and frame work.
- Manim Community Edition: mathematical and explainer animation in Python.
- Blender: 3D and 2D (Grease Pencil) animation, video sequencer. Open source.
- Kdenlive, Shotcut, OpenShot: open-source editors.
- Audacity: audio editing. Open source.
- Speech-to-text: OpenAI Whisper and whisper.cpp (open source). Verify model sizes against the user's RAM/GPU.
- Text-to-speech: Piper and other open-source engines. Verify voice licenses.
- Lottie / animation JSON tooling for vector motion.

## Design and images
- Inkscape (vector), GIMP and Krita (raster), Penpot (design and prototyping, open source).
- Pillow, ImageMagick, sharp: scripted image processing.
- Mermaid, Graphviz, draw.io: diagrams.
- Canva: has a free plan; features and limits vary. Treat as optional and check which features are free.

## Web
- Static and app frameworks (Astro, Next.js, SvelteKit, Vite): verify license and hosting needs.
- Tailwind CSS, shadcn/ui, Radix: UI building blocks.
- Playwright: browser automation and screenshot testing. Free, open source.
- Free hosting tiers: verify current limits and terms.
- Lighthouse: performance and accessibility audits.

## Automation and data
- Python, Node.js, Git, curl, jq.
- n8n (self-hosted community edition: check license terms), cron or Task Scheduler.
- Playwright / Puppeteer for web automation. Respect each site's terms.
- SQLite, DuckDB: local data.

## Dev environment (CAS first-run candidates)
- Python 3, pip, Node.js LTS, npm, Git, FFmpeg. Installed with the OS package manager (winget, Homebrew, apt) only with user approval.

## Verified during CAS v1.1 research (re-check before use)
- Remotion: free for individuals and organisations up to 3 people; paid Company License above that.
- Revideo: MIT, TypeScript, canvas-based video.
- HyperFrames (HeyGen): reported Apache-2.0 by a third-party comparison; verify on its repository.
- Motion Canvas: MIT; last stable release reported Dec 2024.
- GSAP: free including commercial use under GreenSock's "no charge" licence; not open source.
- unslop (heydamir): CC BY 4.0, credit required; skill for Claude Code, Codex and Google Antigravity.
- Pexels: free licence, attribution optional, free API key.

## Rules when using this list
- Mark each pick "verified on <date>" only after you actually checked it.
- Prefer one well-supported tool per capability over many overlapping ones.
- Remove an item from the plan if the user's OS, hardware or license situation rules it out.

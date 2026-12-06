# Playbook: Websites and Web Apps

Goal: sites that feel premium and designed, never generic or AI-generated.

## Contents
1. Author-curated stack
2. Licence notes
3. Standard workflow
4. When to use what
5. Quality bar and guards
6. Checks
7. Mandatory final pass: unslop

## 1. Author-curated stack (starting shortlist by Zaviyar)

| Tool | Role | Licence status | Notes |
|------|------|----------------|-------|
| heydamir/unslop | Skill that audits and fixes AI-looking UI; final pass | CC BY 4.0, verified 2026-12 | Credit required (see section 7). Supports Claude Code, Codex, Google Antigravity |
| mrdoob/three.js | 3D engine for the web | MIT expected, re-verify | WebGL scenes, models, shaders |
| pmndrs/react-three-fiber | React renderer for three.js | MIT (confirmed on the pmndrs repo listing), re-verify | Declarative 3D in React |
| pmndrs/drei | Helpers for react-three-fiber | MIT (confirmed on the pmndrs repo listing), re-verify | Controls, loaders, staging, text |
| greensock/GSAP | Animation, ScrollTrigger, text and SVG effects | Free including commercial use under GreenSock's "no charge" licence (verified 2026-12); source-available, not open source | Prohibited uses exist (for example tools that compete with Webflow's visual animation builders); read the licence for the user's case |
| darkroomengineering/lenis | Smooth scrolling | MIT expected, re-verify | Pair with GSAP ScrollTrigger via the GSAP ticker |

CAS must re-verify each row during research, add newer or better free options the research finds (UI kits, motion libraries, texture sources), and drop anything that fails.

## 2. Licence notes

- GSAP is free for commercial use but is not an open-source licence. State this in the plan.
- unslop requires attribution to its author and a link to its repository when you use or adapt it. The generated website skill must include that credit in its sources and in its README.
- If any step in unslop's optional visual generation uses a paid image service, decline it. Free-only applies. Offer free alternatives (the user's own images, openly licensed images, CSS/SVG art, procedural 3D).

## 3. Standard workflow

1. **Brief and reference**: purpose, audience, brand assets, 3-5 reference sites or screenshots, tone, pages, content. If no references, propose three directions.
2. **Direction**: write a one-page style lock (palette, type scale, spacing, motion feel, signature detail) from the product, not from defaults.
3. **Structure**: sitemap, section list, content outline before any code.
4. **Build**: semantic HTML, a design-token system, responsive from the start.
5. **Premium layer** (only where it serves the brand): smooth scroll, scroll-driven motion, micro-interactions, a 3D hero or product scene.
6. **Content and assets**: real copy and real images; sourcing per `asset-sourcing.md`.
7. **Audit**: screenshots at desktop and mobile widths, accessibility and performance checks.
8. **Final pass**: unslop (section 7).

## 4. When to use what

- **No 3D needed**: typography, layout, spacing, restrained colour, GSAP for purposeful motion, Lenis for scroll feel.
- **3D hero or product scene**: three.js, usually through react-three-fiber with drei in React projects. Plain three.js for non-React sites.
- **Scroll storytelling**: GSAP ScrollTrigger with Lenis.
- **Performance first**: lazy-load 3D, compress models and textures, set a bundle budget, provide a static fallback.

Each premium effect must have a reason tied to the brand. Effects used everywhere read as slop.

## 5. Quality bar and guards

- Specific type scale and spacing system; no default font stacks left unconsidered.
- A palette with one or two carrying moments, not a gradient on everything.
- Real hierarchy, whitespace, alignment on a grid, consistent states (hover, focus, empty, error, loading).
- Respect `prefers-reduced-motion`, keyboard focus, contrast, alt text.
- Mobile layout designed, not just shrunk; 3D degraded gracefully on weak devices.
- No placeholder copy, emoji icons, or stock hero blobs.

## 6. Checks (free tools)

Playwright screenshots at several widths; Lighthouse for performance and accessibility; a link and console-error check. Failing checks are fixed before the user sees the site.

## 7. Mandatory final pass: unslop

Every website skill that CAS generates must end its workflow with the unslop skill:
1. Bootstrap: check whether unslop is installed in the agent's skills folder; if not, ask approval and install it from `https://github.com/heydamir/unslop` following that repository's current README for the user's agent. Verify it is present.
2. Run it on the finished pages (it audits, proposes a direction, then fixes pass by pass). Playwright and FFmpeg are needed only for its optional live-site snapshot and story-video features and are both free.
3. Re-run the checks from section 6 and show before/after to the user.
4. Credit the unslop author and repository in the project's credits.

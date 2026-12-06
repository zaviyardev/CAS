# PC Specs and Time Estimates

## Contents
1. Collecting specs
2. Hardware tiers
3. Estimating tasks
4. Delivery-mode comparison
5. Presenting and calibrating

## 1. Collecting specs

Primary: `python scripts/detect_specs.py` (JSON). It returns OS, CPU model and cores, RAM, free disk space on the target drive, GPU (if detectable) and a tier.

Fallback: if any field is `unknown`, ask by short popup or form: OS, RAM (4/8/16/32+ GB), CPU class, GPU (none / integrated / dedicated), free disk space. Do not guess hardware.

Optional calibration: run a tiny benchmark such as encoding a 10-second test clip with FFmpeg and time it, then scale estimates from that measurement. Only run it with the user's approval.

## 2. Hardware tiers

| Tier | Typical profile |
|------|------------------|
| Entry | <= 8 GB RAM, 4 or fewer cores, no dedicated GPU |
| Mid | 16 GB RAM, 6-8 cores, integrated or modest GPU |
| High | 32 GB+ RAM, 8+ cores, dedicated GPU |

## 3. Estimating tasks

Estimate per major task, as a range, not a single number. Build each estimate from: workload size (minutes of video, number of pages, number of assets), tool throughput on the user's tier, and agent overhead (planning, tool calls, review).

Reference heuristics (rough, verify with calibration when possible):
- Video encode with FFmpeg: real-time or faster on Mid/High for 1080p H.264; slower on Entry or for 4K.
- Programmatic frame rendering (headless browser per frame): often several seconds per second of video on Mid; slower with heavy effects.
- Speech-to-text with small local models: below real time on CPU for Entry, near or above real time on GPU.
- Web page build with an agent: minutes per page; polish and review add more.
- Tool installation: minutes each, depending on download size and connection.

Always add review and revision time. State assumptions (for example "1080p, 5-minute video, Mid tier").

## 4. Delivery-mode comparison

- **Agent-chat workflow**: no build step; starts immediately; limited by the agent's session, tool timeouts and chat-based control. Best for one-off and flexible work.
- **Desktop software with UI**: needs design, build, packaging and testing first (hours to days of work depending on scope), but then offers buttons, progress bars, batch jobs and repeatable use.

Give both estimates side by side: time to first result, time per run, and one-time build time for the UI option.

## 5. Presenting and calibrating

Show a table: task, agent-chat estimate, software estimate, main factor. Label everything as an estimate. Offer to recalibrate after the first real run and record the measured times in the skill's notes.

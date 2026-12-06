# Intelligent Research Engine

Research must be broad, current and verified. Do it automatically, then show the user what you found.

## Contents
1. Six source classes
2. Method
3. Verification gate
4. Free-only gate
5. Presenting results
6. What to record in the generated skill

## 1. Six source classes

Search all six, scaled to the task. For a simple skill, a few queries each is enough; for a complex pipeline go deeper.

1. **GitHub repositories**: tools, libraries, templates, CLIs, example projects. Search by task keywords plus "open source", language and platform.
2. **Free and open-source frameworks**: the engines the skill will drive (for video: FFmpeg, programmatic video frameworks, animation libraries; for web: static-site and UI frameworks; and so on).
3. **Official documentation**: install guides, CLI references, license pages, pricing pages, system requirements. Prefer docs over blog posts.
4. **Existing skill examples**: public SKILL.md files and agent-skill collections for similar jobs. Learn structure and pitfalls; never copy text verbatim without checking its license.
5. **Community-tested solutions**: issues, discussions, forums and write-ups showing what works in practice, known bugs, workarounds, performance tips.
6. **Anti-slop quality standards**: current guidance and tools for avoiding generic, low-quality AI-looking output in the target domain. See `anti-slop.md`.

## 2. Method

1. Turn the plan's capabilities into a list of search targets.
2. Use web search and fetch tools. Open the actual pages; do not rely on snippets or memory.
3. Prefer sources from the last 12-18 months, but accept older ones that are clearly still maintained.
4. Cross-check each recommendation with at least two independent signals (docs plus community use, or repo plus recent issues).
5. Run searches in parallel if the agent supports sub-agents.
6. Keep a research log (`.cas/research.md`): query, source URL, what was learned, date.

If web access is unavailable, say so, use the starter list in `free-tools-registry.md` clearly marked "unverified, from CAS's built-in list", and ask the user whether to continue.

## 3. Verification gate (every candidate)

Confirm and record:
- The URL or package exists and opens.
- **License** (read the actual license file or pricing page).
- Last release or commit date and whether issues are being answered.
- Supported OS and runtime versions versus the user's machine.
- Install command verified against the official docs.
- Known blocking issues for the user's use case.

Candidates that fail verification are dropped or marked "unverified". Never present an unverified item as a recommendation.

## 4. Free-only gate

Reject or flag:
- Paid-only products, mandatory subscriptions, credit-card-required trials.
- Licenses that restrict the user's use case. Some popular frameworks are source-available with conditions (for example a paid company license above a certain size). Read the license and tell the user which side of the line they are on.
- Free tiers with limits that break the workflow (watermarks, tiny quotas).
- Closed tools that are free to use but not open source: allowed, but label them "free, not open source".

If all options for a required capability fail the gate, return to feasibility (verdict Go with limits or No-go).

## 5. Presenting results

Show a compact table: need, recommended pick, why, license, install effort, runner-up. Add one line each for notable repos, doc pages and skill examples that shaped the plan. Include a short "Quality standards found" list from the anti-slop search.

Then ask by popup: accept recommendations, swap specific picks, or research deeper on a named item. Never lock in picks silently.

## 6. What to record in the generated skill

In the generated skill's `references/` add a `sources.md` containing the verified picks, their license notes, install commands, links, verification date, and the anti-slop standards used, so the skill can be maintained later.

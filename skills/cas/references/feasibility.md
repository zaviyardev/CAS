# Capability and Feasibility Check

Run this after the interview and before heavy research or any setup. Be strict: it is better to disappoint early than to ship a skill that cannot work.

## The five checks

1. **Is the task possible?** Can the outcome be produced with software that exists today, by an agent working through files, shells and connectors? Separate "possible", "possible with limits" (slower, lower quality, partly manual), and "not possible".
2. **Are the required tools available?** For each capability needed (render video, transcribe audio, edit images, post to a platform), name a concrete tool and confirm it exists and runs on the user's OS and specs.
3. **Do free alternatives exist?** Every required capability needs at least one tool that is free for the user's situation. Check license text, pricing page and usage limits. Flag tools that are free only with conditions (for example free for individuals but paid for companies).
4. **Are external APIs needed?** List any API, account or key. Check for a free tier and its limits (quota, rate, watermark, commercial-use rules). If an API needs a credit card or has no free tier, it fails the free-only rule.
5. **Does the agent have the permissions?** File read/write in the chosen folder, shell execution, internet access, browser control, specific connectors, ability to install software, ability to run long jobs. Test what can be tested (write a temp file, run a trivial command, fetch a page).

## Verdict

- **Go**: all five pass.
- **Go with limits**: pass with caveats. List each limit in plain words (for example "no cloud rendering, so a 10-minute 1080p video will take about X on your machine").
- **No-go**: a core capability is impossible, not free, or lacks permission.

## Presenting the result

Show a compact table: check, result, evidence, impact. Then:
- For limits: ask by popup whether to proceed, narrow the scope, or change the goal.
- For No-go: state the blocking reason, give two or three realistic alternatives (reduced scope, manual step for the impossible part, a different free tool), and ask by popup how to continue.

Never silently downgrade the goal. Never hide a limit to keep the user happy.

## Re-check points

Re-run the relevant checks if the user changes the scope, switches delivery mode, or a research pick turns out to be unusable.

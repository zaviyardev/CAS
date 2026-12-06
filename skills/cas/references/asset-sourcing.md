# Asset Sourcing, Licensing and Handoff

Generated skills often need material they cannot invent: footage, images, sounds, fonts, brand assets. This file defines how CAS plans for that.

## Contents
1. Three asset classes
2. Where to source (always verify live)
3. Licensing rules and the asset ledger
4. Third-party content
5. Asset handoff protocol
6. Plugin and access approvals

## 1. Three asset classes

- **The skill can create it**: text, captions, vector and code-drawn graphics, charts, motion graphics, procedural animation, colour grading, audio processing, synthetic voice with a free licensed text-to-speech engine (if the user accepts synthetic voice).
- **The skill can source it**: stock footage and photos, music, sound effects, fonts, icons, textures and 3D models under open or free-to-use licences.
- **Only the user can provide it**: real footage of people or places, the user's own voice or face, product shots, brand logos and guidelines, private documents, licensed or commissioned material, any content owned by someone else.

## 2. Where to source (verify each licence page live before use)

Verified during CAS v1.1 research:
- **Pexels**: photos and videos free for personal and commercial use under the Pexels licence; attribution not required but appreciated; the free API needs a key; unmodified content may not be resold; do not use it to train AI models without permission.

Candidates to verify at research time (do not assume their terms): Pixabay, Wikimedia Commons, Openverse (search across open-licensed media), Freesound (sounds, many CC licences), Internet Archive, NASA media library, Poly Haven (CC0 textures, HDRIs and models), Google Fonts, open icon sets. For each, open the licence page, note the licence per asset (CC0, CC BY, CC BY-SA, site licence), and note whether attribution, share-alike or non-commercial limits apply.

## 3. Licensing rules and the asset ledger

- Use only user-owned, public-domain or openly licensed material that fits the intended use (commercial or not).
- Respect attribution and share-alike. Reject non-commercial-only assets for commercial projects.
- Record every external asset with `python scripts/asset_ledger.py add ...` (file, source URL, author, licence, attribution text, date). Generate the credits list with `asset_ledger.py report` and add it to the project's credits or video description.
- Keep the ledger inside the workspace (`_logs/assets-ledger.csv`).

## 4. Third-party content

Never copy, download or re-upload someone else's work (videos, music, images, text) without a licence or the owner's permission. Do not rip media from streaming or social platforms for reuse unless the user owns it or the owner allows it. When the user wants to use someone's content (a clip, a song, an article quote), the skill should: ask whether they have permission or a licence, offer to link or embed instead of copying, give source and credit, and keep the permission note in the ledger. CAS gives practical guidance, not legal advice.

## 5. Asset handoff protocol

At planning time, produce an on-screen checklist for the user:

| Asset | Who provides it | Format / specs | Drop folder | Needed by |
|-------|-----------------|----------------|-------------|-----------|

Group it as: "I will make these", "I will source these (with your approval)", "Please provide these". For each "please provide" item explain exactly what is needed (resolution, length, file type, naming) and which workspace folder to use. Build the same handoff section into the generated skill so it asks for missing assets instead of faking them, and refuses to proceed on assets that would need a licence it cannot confirm.

## 6. Plugin and access approvals

Sourcing needs capabilities such as web search, browsing, file download, API keys for free asset services. List each one in the connector gate (Phase 8), explain why, state that it is free, and ask approval. Free API keys are created by the user in their own account; CAS never stores keys in plain text in the skill, and tells the user where to put them (environment variable or the agent's secret store). If the agent has no web access, say so and fall back to user-provided assets only.

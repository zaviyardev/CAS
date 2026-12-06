# Progress Visuals

As CAS works, show diagrams so the user can see what is happening. Pick the best available option, all free:
1. The agent's own visual or diagram tool, if any.
2. A diagram connector or plugin the user already has (for example a free Canva plan if connected; check its free limits first and never require it).
3. Mermaid code blocks.
4. Plain ASCII as the last resort.

## Pipeline diagram (Mermaid)
```mermaid
flowchart LR
  A[Boot] --> B[Interview] --> C[Feasibility] --> D[Research]
  D --> E[Specs and time] --> F[Connectors] --> G[Workspace setup]
  G --> H[Plan approval] --> I[Generate] --> J[Verify] --> K[Package]
```
Mark the current step by adding a line such as `style D fill:#ffd24d` and completed steps `fill:#9be28f`.

## Folder tree
Show the tree from `setup_workspace.py --dry-run` before and after creation.

## Setup status table
| Tool | Version | Status | Notes |
|------|---------|--------|-------|
| FFmpeg | x.y | installed | verified |

## Feature pipeline of the skill being built
Draw how the new skill will work end to end (inputs, steps, tools, outputs) in the plan, for example:
```mermaid
flowchart LR
  R[Raw footage] --> T[Transcribe] --> C[Cut and caption] --> M[Mix audio] --> X[Export]
```
Update diagrams when something changes. Keep them readable: at most 10-12 nodes.

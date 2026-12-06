# Sample Plan (illustration only)

CAS PLAN - video-editor-agent
1. Goal            : Edit raw footage into captioned, mixed, exported videos from a chat request.
2. Domain / users  : Video editing, solo YouTube creator.
3. Scope           : IN: cuts, captions, audio mix, export. OUT: motion-graphics templates.
4. Delivery mode   : agent-chat
5. Tools (free)    : FFmpeg (verified), local speech-to-text (verified), Python.
6. Connectors      : file access, shell. Status: connected.
7. Workspace       : D:\VideoStudio (video-editing template)
8. Environment     : FFmpeg, Python packages, one at a time with approval.
9. Time estimates  : 5-min 1080p edit, Mid tier: 10-25 min in agent-chat (estimate).
10. Quality guard  : avoid default transitions on every cut, enforce audio loudness target, caption timing review.
11. Workflow       : raw -> transcribe -> cut -> caption -> mix -> export.
12. Defaults       : 1080p, 30 fps, H.264, English captions.
13. Risks          : long renders on entry hardware.
14. Test plan      : checklist + 3 dry-run tasks.
15. Deliverables   : zip with SKILL.md, references, scripts, README, example prompts, changelog, troubleshooting.

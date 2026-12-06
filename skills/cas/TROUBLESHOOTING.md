# Troubleshooting

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| CAS asks questions as a numbered list instead of popups | The agent has no interactive choice UI | Reply with the option number. This is expected fallback behaviour. |
| "python not found" during boot | Python not installed or named differently | Try `python3` or `py`. Otherwise approve CAS's install step or install Python from python.org. |
| Specs show `unknown` | The detection script could not read some hardware info | Enter the values manually when CAS asks. |
| CAS stops at the connector step | A required connector or permission is missing | Connect it using the steps CAS shows, then tell CAS it is connected. |
| Install fails | Network, permissions or package manager issue | Read the logged error in `_logs/setup-log.md`, retry once, then ask CAS to explain the next option. |
| Dry-run says "walkthrough only" | The agent cannot execute code | Enable code or shell access for the agent if you want real tests. |
| Research seems thin | No web access in the agent | Enable web search/fetch, then ask CAS to redo the research phase. |
| Estimated times were off | Estimates are ranges based on specs | Ask CAS to recalibrate after the first real run. |
| Skill name already exists | Name collision in your agent | Rename the folder and the `name` field to a new lowercase-hyphen name. |
| Author links show `[ADD LINK]` | Links not filled in yet | Creator: edit `config/creator.json`, then run `python scripts/apply_creator_profile.py`. |
| CAS refuses to change the creator name or credit | By design (creator protection) | Add your own name as "Skill owner" in your generated skill instead. |
| "This copy differs from the official CAS" notice | A protected file was edited, or the manifest is outdated | If you are the creator, run `python scripts/integrity.py update`. Otherwise reinstall the official copy. |
| Variety check says PASS but the video still looks repetitive | Thresholds are too loose for your style | Rerun with a lower `--distinct` value or a higher `--min-scenes`, and compare against your reference. |
| `frame_variety_check.py` asks for Pillow or FFmpeg | Not installed | Approve the install (`pip install pillow`, FFmpeg via your package manager). |
| Results look plainer than expected | The model tier limits creative judgement | Read the model profile in the generated skill; use Upgrade mode after switching to a stronger model. |

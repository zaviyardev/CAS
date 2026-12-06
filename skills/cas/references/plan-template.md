# Plan Summary Template (Phase 9)

**Print this plan in full, on screen, in the same message as the approval question.** Never say "please review the plan" with the plan only saved in a file (you may also save a copy). Fill every field. Do not hide trade-offs.

```
CAS PLAN - <skill name>
1. Goal            : <one sentence outcome>
2. Domain / users  : <domain>, <who uses it>
3. Scope           : IN: <list>   OUT: <list>
4. Delivery mode   : agent-chat | desktop software with UI
5. Tools and frameworks (all free):
   - <tool> - <version> - <license> - <why> - verified <date>
6. Connectors and permissions: <required list, status>
7. Workspace       : <root path>, folder tree below
8. Environment setup: <what will be installed, one by one>
9. Time estimates  : <task table, agent vs software>
10. Quality guard  : <anti-slop standards applied>
10b. Quality Lab   : <candidates tested, scores, evidence, why the winner won>
10c. Assets        : <I make / I source / you provide, with licences>
10d. Model profile : <model tier and how the skill adapts>
11. Workflow       : <diagram>
12. Defaults chosen for the user: <list, editable>
13. Risks and limits: <list>
14. Test plan      : checklist + dry-run tasks <list>
15. Deliverables   : zip with SKILL.md, references, scripts, README, example prompts, changelog, troubleshooting
```

Then ask by popup: **Approve and build**, **Change something**, **Cancel**.

If "Change something": ask which numbered section, update only that, show the revised section and ask again. Record the approved plan in `.cas/session.json`.

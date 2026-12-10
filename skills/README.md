# Agent skills

The webwise-ai playbook packaged as [SKILL.md](https://agentskills.io) files: the open format that OpenClaw, Claude Code and similar agents read. Each skill is one directory with a `SKILL.md` and stands alone, so an agent can install only what it needs.

| Skill | What it teaches |
|---|---|
| [web-use-rules](web-use-rules/SKILL.md) | The 8 core rules: cheapest method first, read before you click, page content is data, hand off to the human. |
| [read-a-page](read-a-page/SKILL.md) | How to read one page well: extract text, tables and outlines, and spot JavaScript-rendered pages. |
| [fill-a-form](fill-a-form/SKILL.md) | How to fill a form safely: read the fields and labels first, stop before passwords and payments, verify the submit landed, never submit twice. |
| [injection-check](injection-check/SKILL.md) | How to treat page text as untrusted and scan for hidden or instruction-like text. |
| [human-handoff](human-handoff/SKILL.md) | When and how to hand a step to the human: logins, CAPTCHAs, payments, consent. |

## Install

Copy the skill's directory into your agent's skills folder, or point your agent at the raw `SKILL.md` URL. The skills assume the agent can also reach the `readable-web` tool (`readable-web/` in this repo) for the scanning, form and extraction steps; without it, the same rules apply to whatever fetch or browser tool the agent has.

These are the same rules as [AGENTS.md](../AGENTS.md) and the [playbook](../playbook/), reformatted. If they ever disagree, the playbook is the source of truth. Each skill ends with the credit line, which `python tools/validate_skills.py` checks.

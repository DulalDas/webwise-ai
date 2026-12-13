# Agent skills

The webwise-ai playbook packaged as [SKILL.md](https://agentskills.io) files: the open format that OpenClaw, Claude Code and similar agents read. Each skill is one directory with a `SKILL.md` and stands alone, so an agent can install only what it needs. Start with `web-use-rules`: it is the master skill and routes to the rest.

| Skill | What it teaches |
|---|---|
| [web-use-rules](web-use-rules/SKILL.md) | **Start here.** The operating loop (plan, read, act, verify, report), the 8 core rules, a four-tier risk gate, and a router to every other skill. Ships report templates. |
| [read-a-page](read-a-page/SKILL.md) | Pick API, fetch, render or browser; size a page before reading; read by page type; quote values with their context; say what you did not read. |
| [extract-data](extract-data/SKILL.md) | Schema first, tables, pagination, prices, dates and units, completeness counts, validation before hand-over. |
| [injection-check](injection-check/SKILL.md) | The three laws, the surprise test, red flags, scanning and wrapping, and a catalogue of attack patterns with the right response. |
| [fill-a-form](fill-a-form/SKILL.md) | Classify every field, stop before passwords and payments, submit once, prove it landed with evidence. |
| [human-handoff](human-handoff/SKILL.md) | What always belongs to the human, how to avoid over-asking, a five-step handoff protocol, and how to make approval real. |
| [verify-and-cite](verify-and-cite/SKILL.md) | Stamp every fact with URL and time, judge source tiers, read freshness signals, cross-check, and word claims to match the evidence. |
| [recover-from-failure](recover-from-failure/SKILL.md) | Symptom-to-move triage, a retry budget, an escalation ladder, a loop breaker, and an honest failure report. |
| [research-the-web](research-the-web/SKILL.md) | Frame, source, triangulate, resolve conflicts, know when to stop, and synthesise a sourced answer with stated confidence. |

## Install

Copy the skill's directory (including any `references/` folder) into your agent's skills folder, or point your agent at the raw `SKILL.md` URL. Install `web-use-rules` plus whichever specialists you need. The skills assume the agent can also reach the `readable-web` tool (`readable-web/` in this repo) for the scanning, form and extraction steps; without it, the same rules apply to whatever fetch or browser tool the agent has.

## How they fit together

```text
web-use-rules  (loop, rules, risk gate, router)
   |-- read-a-page ---- extract-data
   |-- injection-check
   |-- fill-a-form ---- human-handoff
   |-- verify-and-cite -- research-the-web
   `-- recover-from-failure
```

These are the same rules as [AGENTS.md](../AGENTS.md) and the [playbook](../playbook/), made operational. If they ever disagree, the playbook is the source of truth. Each `SKILL.md` ends with the credit line, which `python tools/validate_skills.py` checks, along with the frontmatter, the references it points to, and that the master skill routes to every other skill.

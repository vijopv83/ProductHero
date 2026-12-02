# `/handoff` — portable context transfer

## Trigger
Use only when work must travel to another session/harness, repository/directory, colleague or bounded parallel task. If the same user, agent, repository and task continue in the same context, use `/status` or the harness's native context compaction instead.

## Handoff contents
Create one targeted file under `handoffs/` for durable transfers:
- destination and purpose of the handoff;
- current objective and status;
- work completed and work not done;
- approved decisions and their canonical file/ADR links;
- unresolved decisions, assumptions and blockers;
- relevant files, paths, URLs, branch and commit references;
- exact next action and acceptance condition;
- tests run, failed, skipped and not run, with environment details;
- recommended next workflow/skill and any required tools.

## Rules
- Reference existing specifications, decisions, research and diffs; do not duplicate their full contents.
- Redact API keys, passwords, tokens, private URLs, personal data and customer secrets. Never put credentials in a handoff.
- Do not over-summarize: preserve the reason behind open work and the evidence needed to continue.
- Use a dated, descriptive filename. For temporary handoffs, state that they are temporary and provide the exact path.
- Never claim the receiving agent has read or accepted the handoff until confirmed.

## Done when
A fresh person/agent can identify the task, inspect the authoritative artifacts and perform the next action without relying on the original chat.

# AI Hero skills — adoption assessment

Reviewed 2026-12-02. This document records concepts adapted into Product Prototype OS. It does not redistribute upstream skill text or code.

| Upstream skill | Adopted pattern | Product Prototype OS implementation | Important adaptation / limitation |
|---|---|---|---|
| `/prototype` | Question-first throwaway experiment; logic/state prototype; materially different UI variants; preserve artifact as evidence | `workflows/04-prototype-experiment.md` | Separate throwaway `/experiment` from durable stakeholder `/prototype`; the latter retains tests, baseline, themes and docs. |
| `/research` | Primary-source research, cited Markdown output, facts separated from decisions | `workflows/03-research.md` | Adds scope, stop condition, source quality, freshness index and delegation recursion guard. |
| `/wayfinder` | Destination map, decision tickets, dependencies, frontier, fog and out-of-scope | `workflows/02-wayfinder.md` | Local Markdown fallback; only decision tickets, not implementation stories. |
| `/grill-me` | Progressive user-led interview; questions ordered by dependency; distinguish discussable vs ungrillable | `workflows/01-grill-me.md` | Short rounds, no endless interrogation, persist only approved decisions. |
| `/handoff` | Portable context file for transfer; point to canonical artifacts rather than duplicate them | `workflows/06-handoff.md` | Durable project handoff path, explicit secret redaction and exact next action. |
| `/to-questionnaire` | Targeted questionnaire for information held by another person | `workflows/05-to-questionnaire.md` | One recipient, atomic questions, answer stubs and no fabricated responses. |
| `/teach` | Stateful learning workspace, cited sources, short HTML lessons, retrieval practice and learning records | `workflows/07-teach.md` | Separate from product source; manager coaching tied to real projects. |
| `/wait-what` | User-triggered re-explanation, glossary-aware plain English | `workflows/08-wait-what.md` | Never auto-invoke; restore missing premise, not just shorten. |
| `/writing-for-agents` | Context/cognitive load, progressive disclosure, no-op pruning and explicit completion criteria | `workflows/09-writing-for-agents.md` | Master skill refactored as a router; validate behavior, not word count alone. |

## Findings and caveats from the source pages

1. The upstream research page documents a recursive background-agent delegation problem and no clear built-in stop criterion. This package therefore prohibits recursive delegation, caps delegation at one level and requires a bounded research brief and stop condition.
2. Upstream Wayfinder depends on issue-tracker setup but supports local Markdown fallback. This package defaults to local Markdown and uses a remote tracker only when explicitly configured and available.
3. Upstream prototype discipline treats experimental code as evidence on a non-production branch. Product Prototype OS also needs a durable, client-shareable walkthrough prototype. The two tracks are intentionally separated to avoid treating the client demo as throwaway or hardening an experiment into production by accident.
4. Upstream handoff is for work that must travel. This package avoids creating handoff files for ordinary same-session continuation and does not duplicate canonical specs.
5. Upstream teach workspaces are persistent and source-led. This package places them outside the live application source to avoid mixing learning artifacts with product deliverables.
6. The upstream wait-what command is intentionally user-triggered. Product Prototype OS preserves that control.
7. The upstream writing-for-agents guidance emphasizes progressive disclosure and pruning. This package shortens the master router and keeps detailed methods in on-demand workflow/reference files.

## Source links

- https://www.aihero.dev/skills-prototype
- https://www.aihero.dev/skills-research
- https://www.aihero.dev/skills-wayfinder
- https://www.aihero.dev/skills-grill-me
- https://www.aihero.dev/skills-handoff
- https://www.aihero.dev/skills-to-questionnaire
- https://www.aihero.dev/skills-teach
- https://www.aihero.dev/skills-wait-what
- https://www.aihero.dev/skills-writing-for-agents
- Source collection: https://github.com/mattpocock/skills

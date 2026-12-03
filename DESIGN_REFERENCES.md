# Design references reviewed for v1.2 and design specialist integration

Most references below contribute high-level ideas only. Taste Skill is the exception: it is included as an optional, MIT-licensed Git submodule at `vendor/taste-skill`, pinned to a reviewed upstream commit. ProductHero's adapter keeps it scoped to public-facing websites; it does not replace the enterprise design system.

| Project | Ideas adapted | Boundary |
|---|---|---|
| [UI Craft](https://github.com/educlopez/ui-craft) | Design modes, persistent brief/tokens, craft knobs, state-first design, anti-generic checks, deterministic static lint vs. judged UX critique, finalization gates | No code or ruleset copied; local checker is independently written and intentionally smaller. |
| [Tasteful UI](https://github.com/DonkeyKing01/tasteful-ui-skill) | Taste-first direction exploration, variation-first workflow, separate critique-only and implementation modes, design brief and post-implementation critique | No source content copied. |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill) | Public website composition, real product UI and photography, page-kind-specific visual treatment, browser-based consistency/performance checks and a finish gate | Optional MIT submodule pinned to v2.5.1; upstream files and license remain intact. ProductHero routing and enterprise safeguards are separate. |
| [Hallmark](https://github.com/nutlope/hallmark) | Scoped app/component design, task-led page composition, tiered gates, before/after preservation and fresh-context review | Original adapter; optional external tool pinned to reviewed v2.0.0 commit; no source or assets bundled. |
| [Impeccable](https://github.com/pbakaus/impeccable) | Surface modes, targeted refinement, technical audit, hardening, detector evidence and local variants | Original adapter; optional external package 4.13.1 / engine 0.1.35; reviewed commit pinned in integration guide; no source, assets or hooks bundled. |
| [UI/UX Agent Skill System](https://github.com/sergekostenchuk/ui-ux-agent-skill-system) | Central orchestration, task-plan gate, bounded specialists, conflict resolution, workflow-compliance evidence statuses | No code or runtime adapters copied. |
| [UX Discovery Interviewer](https://github.com/JacobLinCool/ux-discovery-interviewer-skill) | Progressive discovery rounds, synthesis between rounds, journey/pain/opportunity/assumption outputs | Interview questions and format rewritten for enterprise product work. |
| [UX/UI Principles Agent Skills](https://github.com/uxuiprinciples/agent-skills) | Research-informed heuristic review, interface-smell review, flow and AI-interface review concepts | No paid API, proprietary principle library or citations bundled. |
| [Kimi: UI/UX Design Skills](https://www.kimi.ai/resources/ui-ux-design-skills-for-agents) | Screenshot-to-design-system extraction, landing-page scaffold as an optional surface archetype, design review and iterative refinement | Article is used as a discovery index; upstream skills are not copied. |
| [Figma AI Bridge](https://github.com/renfei-design/Figma-AI-Bridge) | Optional design-source integration concept: inspect components, variables, styles and reactions when a connected Figma integration is explicitly available | Figma is optional; default output remains static HTML/Tailwind. |

The package remains vendor-neutral and defaults to semantic HTML, locally compiled Tailwind CSS and vanilla JavaScript. Third-party integrations must be explicitly installed and authorized.

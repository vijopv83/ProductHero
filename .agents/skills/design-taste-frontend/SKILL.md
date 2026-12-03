---
name: design-taste-frontend
description: Use for public-facing company and product websites, SaaS/AI landing pages, brand sites, service businesses, shops and hospitality pages; or when a public website looks generic or AI-generated. Do not use as the design authority for internal BFSI, fund operations, audit, reconciliation or staff workflows.
---

# ProductHero — Taste Skill bridge

This is a thin Codex entry point for the upstream MIT-licensed `design-taste-frontend` skill.

1. Read the ProductHero workflow at `../../../workflows/10-design-taste-frontend.md` and integration reference at `../../../references/taste-skill-integration.md`.
2. Read the canonical upstream instructions at `../../../vendor/taste-skill/skills/taste-skill/SKILL.md`, then load only the upstream references needed for the task.
3. If that file is missing, do not imitate the full toolchain or claim the upstream skill is installed. Ask the user to run `git submodule update --init vendor/taste-skill`, or install the upstream skill directly with `npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"`.
4. Use this specialist for public-facing websites and marketing pages. For internal operational products, use ProductHero's native design-engineering and domain rules instead.
5. Inspect before changing; preserve the existing stack, brand, verified content and approved functionality. Critique-only requests must not edit files.
6. Use the upstream browser checker and finish gate only when Node 22+ and a supported browser are available. Report exact results and blockers; never claim a gate passed without its output.

ProductHero's requirements for accessibility, factual accuracy, privacy, security, baseline preservation, three application themes and approval-controlled deployment remain in force. The upstream submodule is pinned; do not edit its files in place.

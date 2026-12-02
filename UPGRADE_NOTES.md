# Upgrade notes — v1.3.0 to v1.3.1

## What changed

- Master `SKILL.md` is now a compact task router with progressive disclosure. It points to specialist workflow files instead of loading every method on every task.
- Added nine workflows adapted from AI Hero: `/grill-me`, `/wayfinder`, `/research`, `/experiment`, `/to-questionnaire`, `/handoff`, `/teach`, `/wait-what` and `/writing-for-agents`.
- Added a critical distinction between disposable experiments and durable client/developer/tester walkthrough prototypes.
- Added local decision-map and ticket templates, research brief/index, stakeholder questionnaire, handoff, experiment and learning templates.
- Added project glossary, ADR, wayfinding, research, handoff, experiment and learning starter folders.
- Added source adoption assessment, attribution, 12 behavioral evaluation cases and a package validator.

## What remains unchanged

All v1.3 commercial tools, templates and domain packs are retained. All design intelligence, Light/Black & White/Dark themes, static HTML/Tailwind/vanilla JavaScript conventions, feature baselines, tests and release controls are retained.

## Migration

1. Replace the previous skill folder with this version or extract it beside the old version and update your project instructions to point to the v1.3.1 `SKILL.md`.
2. Do not overwrite an active product repository with the starter. Copy only the relevant starter files or add the new workflow folders and templates.
3. Add `GLOSSARY.md`, `wayfinding/`, `research/` and `handoffs/` to the project only when useful.
4. Re-run the protected feature baseline and project tests before accepting the upgrade.

## Compatibility

The package is designed for ChatGPT Projects and compatible coding-agent runners. The commands are conversational aliases unless the host supports native skill invocation. No agent spawning, issue tracker access or deployment is assumed.

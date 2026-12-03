# Taste Skill integration

## Source and version pin

- Upstream: [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill)
- Skill: `design-taste-frontend`
- Version reviewed: **2.5.1**
- Pinned commit: `952435f63acece7d2fcb4b4d3c1786c1c43603e0`
- License: **MIT**; the upstream repository's `LICENSE` remains with the submodule.
- Repository location: `vendor/taste-skill`; skill instructions: `vendor/taste-skill/skills/taste-skill/SKILL.md`.
- Codex bridge: `.agents/skills/design-taste-frontend/SKILL.md`.

The submodule pins upstream code and assets without copying or editing them. ProductHero's wrapper, routing workflow, tests and safeguards are maintained separately.

## When to use it

Use Taste Skill for public-facing company/product websites, marketing pages, SaaS/AI landing pages, brand sites, services, shops and hospitality. Do not use it as the design authority for internal BFSI operations, fund operations, financial work queues, maker-checker screens, audit workbenches, reconciliation or surveillance command centres. Those remain under ProductHero's domain-aware design system.

## Initialize the optional submodule

From the ProductHero repository root:

```bash
git submodule update --init vendor/taste-skill
```

For a fresh clone, run the same command after cloning. Avoid recursively downloading the optional submodule when the current task does not need public-website design.

Alternative: install the upstream skill directly in a supported agent environment:

```bash
npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"
```

The upstream README also documents Codex plugin installation:

```bash
codex plugin marketplace add Leonxlnx/taste-skill
codex plugin add taste-skill@taste-skill
```

Start a new Codex session after plugin installation. These are alternatives to the ProductHero submodule bridge, not additional dependencies required for ordinary ProductHero work.

## Runtime requirements

Upstream documents Node.js **22 or newer** and an installed Chrome, Edge or Chromium browser. ffmpeg is optional. It requires no API keys; network access is used when fetching additional photographs, fonts or brand icons. Bundled assets are local. Confirm the actual local environment before claiming checks ran.

Useful upstream tools include:

- `scripts/start.mjs` — page-kind palette and typography setup.
- `scripts/copy-lint.mjs` — copy checks.
- `scripts/consistency.mjs` — real-browser visual and responsive checks.
- `assets/layout/check.mjs` — layout stress checks.
- `scripts/shoot.mjs` — browser screenshots.
- `scripts/perf.mjs` — performance checks.
- `scripts/gate.mjs` — finish gate.

Read the upstream skill and its referenced documents before running tools; do not infer flags or bypass its gate. Run browser scripts sequentially in the foreground as the upstream instructions specify.

## Update policy

1. Review the upstream changelog, current skill instructions, scripts, assets and license.
2. Inspect changes for security, runtime compatibility, tool behavior and conflicts with ProductHero safeguards.
3. Update the submodule pointer to a reviewed commit; do not float to upstream `main`.
4. Update this record, `ATTRIBUTION.md`, `DESIGN_REFERENCES.md`, relevant evaluations and `CHANGELOG.md`.
5. Re-run the ProductHero package validator and relevant design evaluations. Report browser tests separately from structural tests.

Do not modify upstream files inside the submodule. If ProductHero needs a behavior change, implement it in the bridge/workflow or propose a separately maintained fork.

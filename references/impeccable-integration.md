# Impeccable integration — scoped interface improvement

Reviewed 2026-12-03: [Impeccable](https://github.com/pbakaus/impeccable/tree/85d0df9e210df6e5f88db32fd44657a2e34ce9f8), package version 4.13.1, engine 0.1.35, commit `85d0df9e210df6e5f88db32fd44657a2e34ce9f8`. Apache-2.0; see upstream LICENSE and NOTICE.md for third-party terms. Review basis: README, README.npm.md, package metadata, skill/SKILL.src.md, operate, audit, critique, harden and live references. This independently written adapter bundles no upstream source, assets, binaries or hooks.

## Route by surface and user outcome

| Mode | Typical task | ProductHero policy |
|---|---|---|
| Persuade | Public marketing, product or pricing page | Taste Skill remains default specialist; Impeccable is an explicitly selected alternative or supplementary review. |
| Operate | Financial workflow, dashboard, work queue, settings, monitoring | Default for enterprise applications; use approved design system, dense legible data, familiar controls and state feedback. |
| Read | Documentation, training, report or long-form content | Optimize structure, navigation, readability and comprehension. |
| Experience | Showcase or immersive demo | Use only for appropriate surfaces; performance, keyboard and reduced motion remain mandatory. |

ProductHero is the design and release authority. Read [specialist routing](hallmark-integration.md). One implementation generator per surface. Use Impeccable primarily for targeted improvements, technical audit, hardening and UX critique; use Hallmark for scoped app/component anti-pattern and preservation review, Taste Skill for public-page craft. No automatic chaining, theme rotation or replacement of approved design tokens. Mixed products may have distinct modes per surface.

## Command contract

Use `/impeccable <action> <target>` as a conversational ProductHero alias (not a registered runtime command). Load the corresponding upstream playbook only if installed and authorized; otherwise use ProductHero's native equivalent and label it as such. On no argument present the menu; do not edit. Resolve a concrete route, file, component or screen first.

| Action | Output and constraints |
|---|---|
| critique | Read-only heuristic review; separate human/agent judgment from deterministic evidence. Prioritized task-impact findings and acceptance criteria. |
| audit | Read-only technical review: accessibility, performance, theming, responsive behavior, implementation integrity. |
| harden | Scoped fixes and tests for overflow, extreme/empty data, network/validation/permission errors, duplicate actions, concurrent changes and locale/date/currency formats. |
| clarify | Improve instructions, labels, validation and recovery text; preserve legal text, domain terminology and financial meaning. |
| layout, typeset, quieter, distill, colorize, bolder | Scoped visual improvements, no silent loss of fields, controls or information; approved tokens and three-theme parity. |
| adapt, optimize | Responsive and performance improvements with measured before/after evidence and unchanged business behavior. |
| onboard | First-use and empty states with actionable recovery; no fake production flows. |
| polish, animate, delight | Finish and meaningful interaction feedback; respect reduced motion and task context. |
| shape, init, document, extract | Planning or design-system documentation; reconcile with canonical ProductHero records rather than creating conflicting PRODUCT.md/DESIGN.md. Write only with approval. |
| live, generate | Explicitly opted-in local interactive variants; no production injection or automatic acceptance. |
| overdrive | Experience/Persuade only where justified; never default for operational UI. |
| craft | Upstream deprecated alias; use ProductHero's existing build workflow. |

## Native fallback and preservation

Inspect the approved baseline, requirements, business rules, roles, tokens, test IDs, data and current screenshots. Record surface mode, scope, user outcome and protected behavior before changes. Separate refinement (identity and behavior preserved) from redesign (requires explicit scope approval). All existing financial calculations, maker-checker controls, permissions, audit history, legal/consent text, navigation and Light/mono/Dark functionality are protected. Never hide mandatory controls or data to satisfy a pattern detector. Use relevant synthetic edge fixtures; test actual task completion, including invalid inputs and recovery. For critique/audit, do not modify product source, tests or baseline.

When using an independent reviewer, pass only necessary sanitized artifacts and label its independence accurately. Separate UX heuristic review, static lint, browser evidence and functional tests; never average them into a release score. A detector advisory is not automatically a defect; justify any cosmetic exception, never waive mandatory controls. An inaccessible browser or unavailable detector is NOT RUN/BLOCKED, not a pass.

## Optional external tooling (authorization required)

Upstream documents Node >=18.19 for the npm launcher, with a platform engine binary (may download to a user cache if missing). URL detection needs supported Chrome/Chromium/Edge. The reviewed package is 4.13.1; verify package availability, provenance, engine checksum and actual version before executing. Do not use an unpinned latest package. No auto-install, automatic hooks, external API calls, image generation or transmission of private customer data. Disable telemetry and catalog fetches; inspect config and network behavior, do not assume offline operation solely from a flag. For installation, the documented `--no-hooks` option avoids hook manifests; review installer and its dependencies before any user-approved execution. Example user-run commands (not executed here):

```bash
export DO_NOT_TRACK=1
npx impeccable@4.13.1 install --no-hooks --providers=codex --scope=project
npx impeccable@4.13.1 detect --list-rules
npx impeccable@4.13.1 detect --json ./src/
npx impeccable@4.13.1 detect --report-unused-ignores ./src/
```

Use actual source paths. Direct upstream invocation after verified installation is `$impeccable critique <target>` in Codex. Do not run upstream init/document over canonical project artifacts without reconciliation and approval. For authorized local browser checks, scan a verified dev-server URL; source checks alone cannot establish rendered contrast or layout. Do not weaken sandbox, browser security, CSP or production permissions. Do not install hooks or approve them automatically. Live variants require local checkout, explicit separate permission, review of validation scripts, temporary evidence kept out of public deployment, acceptance of a specific variant, diff review and regression tests. Stop any temporary server when finished. Do not expose client source/screens to third-party services.

## Detector evidence and CI

Upstream documents 62 deterministic rules at the reviewed revision. Preserve command, engine/package version, target, stdout/stderr, exit code, findings and browser status. Exit 0 means no primary findings (advisories may exist); exit 1 means scan failure (including partial scans); exit 2 means primary findings. Report statuses separately. JSON output is useful for local review; GitHub annotations and SARIF are optional, not enabled by this adapter. A SARIF upload may disclose source paths/snippets; require privacy review and explicit CI approval. Report stale ignores and record reason, scope and expiry for each approved cosmetic exception. Never suppress accessibility, security or business-control violations to get a green result. Native ProductHero release gates remain mandatory.

## Update policy

Review upstream commit, package/engine versions, license and notices, hook/telemetry/live-mode changes and dependency provenance. Update the reviewed pin and rerun routing, preservation and actual browser/functional tests before release. No automatic updates.

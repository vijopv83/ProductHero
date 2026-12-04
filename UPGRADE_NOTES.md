# Upgrade notes — ProductHero v1.4.1

From v1.4.0: update the existing skill folder to the reviewed revision. No new skill installation. Use native engineering playbook, plan/ledger templates and `/debug`, `/tdd`, `/code-review`, `/verify`. Preserve project baselines and rerun validation.

## Migration from v1.3.1 or unmerged v1.3.2

1. Check out the approved ProductHero version into a folder named `producthero`. Install the whole folder, not only SKILL.md. In Codex the personal skill directory is `~/.agents/skills/producthero`; project scope is `.agents/skills/producthero`.
2. Rename/disable any old `product-prototype-os` installation after confirming the new copy works, so there is one ProductHero router. Do not delete user-installed unrelated skills or project data.
3. Invoke `$producthero` in Codex or use ordinary natural-language instructions in another compatible agent. If using ChatGPT Projects, update the project instruction to read the new SKILL.md and relevant native references.
4. Do not overwrite existing product source, AGENTS.md, approved requirements, tests, baseline or canonical design master. Use starter files selectively.
5. Retire old external skill aliases in ProductHero prompts: website work → /website; scoped design critique → /critique; technical UI audit → /ui-audit; resilient states and inputs → /harden; local visual alternatives → /variants. No external skills need to be installed or invoked. Existing project-level external integrations are not automatically changed by this package.
6. Run the package, commercial and project-specific tests; approve actual browser/functional evidence before release.

The existing nine discovery/learning/handoff workflows, commercial calculators, domain packs, static prototype conventions and Light/Black & White/Dark application themes remain. Native design is now built in. See RELEASE_NOTES.md and VALIDATION.md.

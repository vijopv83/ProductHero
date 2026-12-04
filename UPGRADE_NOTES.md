# Upgrade notes — v1.9.2

Update existing producthero folder to reviewed revision after inspecting local changes. No external skills/dependencies. Original command aliases/domain packs remain; master now loads relevant modules rather than all references. Legacy instructions redirect to canonical stages. Use /build or /prototype for real HTML, /improve for approved changes, read-only routes for assessments. Preserve project code, decisions, baseline and tests. Run package, commercial and actual project tests before release.

New applications should reuse ui-kit components. Existing starter and product source remain unchanged; migrate only with explicit approval and regression. Compile and verify actual CSS before distributing it.


Skill maintainers: bootstrap v1.6.1 against the audited historical inventory only; subsequent revisions compare against the independently approved previous Git revision's registry. See references/capability-preservation.md. Never refresh the baseline just to clear a gate.

Use domains/README.md and scripts/select_packs.py for new material requirements. Existing pack paths and aliases remain. v1.7.0 compares against prior v1.6.1 draft; historical bootstrap approval remains pending. Run structural, regression and behavioral checks before release.

Use scripts/configure.py if a local numbered questionnaire is preferred, or ask ProductHero directly in Codex. Existing prompt and domain-selection routes remain. The comparison baseline is v1.7.0 draft; no release approval implied.

New projects may use scripts/scaffold.py with verified compiled CSS; explicitly allow original fallback only when needed. Existing app stack is unchanged. Rebuild UI kit to record the new source fingerprint. Use --fund for Fund Administration overlays. Do not replace existing app with demo.

Expressive guidance loads only for applicable public websites/demos. Existing 12 directions and operational design remain unchanged. No new dependency or migration required.

Existing applications keep approved colours; opt in to new palettes explicitly. New scaffold copies palette CSS. Rebuild local daisyUI because runtime template source changed. No new dependencies.

Optional native project intelligence uses Node standard libraries. No Graphify installation or skill needed. Existing products and UI stack remain unchanged; never publish local snapshots. Run core and native CLI tests before relying on it.

Existing domain IDs and selector unchanged. DOM-17–DOM-28 appear automatically in the catalogue-driven questionnaire. Only selected pack content loads. No application migration or new dependency required.

Rebuild any prior compiled daisyUI asset using npm install (or reviewed npm ci) and npm run build; old source fingerprints are stale. Use scripts/verify_package.py for native package verification. No application migration or external AI skill. CI does not deploy.

## v1.9.3 candidate
Existing applications and previous workbench/runtime remain unchanged. Opt into enterprise components by API, not replacement. Rebuild CSS to cover new scan inputs. See references/enterprise-components.md. New candidate CI pending.

## v1.9.4 candidate
No application migration. Keep existing approved brand, scope and evidence. Optional --extended questionnaire; new-only local audit outputs and case plans. Rebuild CSS and run existing package validation. No external skill or auto deployment.

## v1.9.5 candidate
Existing interfaces preserved. Install optional requirements-ui-audit.txt for PNG pixel comparisons and advanced browser tests; no change to legacy starter requirements. New evidence outputs only; do not overwrite baselines. Use existing runner. See references/ui-ux/advanced-verification.md.

# 04 — Build the static HTML application

**Trigger:** Build or approved implementation. This is ProductHero's core module. Follow [native engineering](../references/native-engineering.md) for workspace protection, minimal scoped edits, test-first behavior and debugging. No external skill calls.

For material implementations load prototype engineer/change guardian [contracts](../references/specialists.md) on demand; preserve approved IDs and behavior.

## Delivery track

- Durable /prototype, /build, /craft: maintained runnable static HTML. /improve: use existing approved entry point/structure; never replace an existing app with starter.
- Disposable /experiment: minimal runnable HTML/logic model answering one question, separate from durable site and not merged. Follow [experiment contract](../workflows/04-prototype-experiment.md).

## Implementation

1. Establish allowed files and entry point. New projects: `site/index.html` with local CSS/JS/assets. Existing approved entry point remains. Single-file HTML when requested or suitable; otherwise modular local files. Copy starter selectively only into product workspace.
2. Semantic HTML5, locally compiled Tailwind CSS, vanilla JavaScript, local/relative paths. New applications must use the [UI kit](../ui-kit/README.md): reuse registered component markup and scoped handlers, compile pinned daisyUI locally, store verified CSS in target site. If compilation is blocked, compliant delivery is BLOCKED. Only an explicit owner override allows a labelled alternative with separate verification; never fetch runtime CDN or fake compiled output. Recompile for new class usage. No runtime CDN, backend, external API, credentials, real data or new framework without approval. Must run on a normal static server; direct-file/offline support only if required and checked. State actual launch instructions.
3. Implement approved screen/action map: navigation, links, dialogs, tables, filters, inputs, validations, state transitions, role switches, approvals, calculations, errors, recovery, exports and resets as scoped. No dead controls, fake success or placeholder pages presented as complete. Excluded features visibly unavailable or omitted by approved scope; simulated/proposed behavior labelled.
4. Deterministic synthetic fixtures and role/scenario switches for walkthroughs. Explicit state logic and pure rule functions where practical. Browser persistence only when appropriate, with safe failure/reset; no private data. Simulated roles are not authentication; mock calculations/integrations/AI are not production validation.
5. Reuse approved tokens/components. New application prototypes support Light/mono/Dark parity, responsive layout, semantic accessibility, keyboard operation, meaningful feedback and safe rendering. Preserve form/filter/workflow state on theme switch.
6. Test-first behavioral changes: valid observed failure, minimum implementation, passing assertion and impacted regression. If environment blocked, disclose exact gap. Preserve baseline, tests, unrelated behavior; compare diff. Update impacted requirements/design/docs. Read-only requests do not authorize edits.

## Build acceptance

Return actual runnable entry point, local asset inventory and launch instructions. Map requirement → screen/action/state → test for approved in-scope behavior. Unfinished requirements have ID, reason, status and next step. Proceed to module 05. Do not stop at PRD, visual mockup, screenshot or code snippet if asked to build. Do not claim incomplete site complete.

For a new standalone workspace prefer [runtime foundation](../prototype-runtime/README.md) and optional `scripts/scaffold.py` rather than regenerating infrastructure. Scaffold only a new separate directory with explicitly authorized alternative only if CSS build is pending. Use shared pure rule/state helpers and instance-scoped UI behavior; replace illustrative rules/fixtures with approved product-specific ones. Do not impose runtime on existing approved applications. Verify actual local compile and target class coverage; new class usage requires rebuilding. No new dependencies by default.

For approved expressive pages/demos implement the selected [motion and interaction contract](../references/expressive-design.md) with original local HTML/CSS/JS and usable baseline. Do not introduce external animation/3D dependencies without approval. Semantic content and primary actions must remain available if the effect fails.

For applicable enterprise screens prefer the independently mountable [Enterprise Component Lab](../references/enterprise-components.md) (EL-101–EL-105) alongside earlier workbench/runtime patterns. Use exact decimal-string utilities with explicit approved precision/limits, preserve actual business rules, and wire callbacks to real scoped outcomes. Do not replace approved existing components automatically.

Implement the approved design contract and reuse existing component patterns. Record interaction classification and actual synthetic behavior. Follow [UI/UX lifecycle](../references/ui-ux/lifecycle.md); no dead controls or invented workflows. Reconcile fixtures and preserve approved storage.

For requested standalone HTML or portable delivery, follow [standalone delivery](../references/standalone-delivery.md): compile the actual target, preserve modular source, bundle approved local assets and verify both lanes with actual product assertions. No automatic external deployment.

For every new HTML prototype apply the [mandatory build policy](../references/prototype-build-policy.md). Run the strict gate for supported single-page static prototypes, retain its evidence, and document any explicitly approved alternate stack or unsupported packaging boundary. A scaffold or compiled CSS marker alone is not acceptance. Existing approved stacks stay intact.

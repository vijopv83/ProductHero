# ProductHero reusable prototype runtime

Original small vanilla-JavaScript foundation for new static HTML apps. Preserve existing projects' approved architecture. No backend, framework, runtime CDN, external AI skills, real authentication or accounting/AI validation.

- lib/core.js: cloned validated state, optional storage with in-memory fallback, state/role transition evaluation, append-only-in-use simulated history, validation, filter/sort/page, safe CSV text quoting/formula escaping and validated JSON parsing. These are reusable functions; application policies, storage schemas and authorization rules remain explicit and product-specific.
- lib/components.js: instance-scoped table, keyboard tabs, disclosure, live feedback, export and theme helpers. See components.json. Native dialogs/forms remain native. Use unique IDs for actual page-level associations.
- template/site/: runnable illustrative workflow starter after scaffolding. Replaces neither the existing 13-pattern UI kit nor its original workbench. Includes simulated maker/checker state, review, pagination, search/sort, history, role/theme selection, CSV export and reset with confirmation. Change fixtures and rules to approved product requirements; remove unused examples.

From the skill root:
```bash
node prototype-runtime/tests/core.test.cjs
python3 scripts/scaffold.py /path/to/new-prototype --allow-fallback
python3 -m http.server 8000 --directory /path/to/new-prototype/site
```

Prefer verified locally compiled daisyUI. The scaffold refuses absent/unverified compiled CSS unless the user explicitly permits the labelled original CSS fallback. See [UI kit](../ui-kit/README.md). Recompile for new class usage; do not copy a stale stylesheet. Existing projects do not need scaffolding.

Browser and accessibility tests remain necessary. The supplied example is not a product acceptance baseline. No claims of measured performance or time savings.

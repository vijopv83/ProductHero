# Enterprise Component Lab — initial reusable set

**Trigger:** approved new or improved enterprise application screens needing data grids, forms, selection, shell navigation or decimal entry. Read only relevant API/contracts. Keep existing approved architecture and UI; reuse the earlier 13 workbench examples and seven runtime patterns where appropriate. These five new EL patterns supplement rather than replace them. Original vanilla JS uses semantic HTML, local CSS and standard browser APIs; no external AI skill or UI framework migration.

## View and reuse

From the skill checkout, open `ui-kit/site/enterprise.html` or serve the UI kit site directory on a local server. The gallery uses synthetic fixtures, three appearances, locally compiled daisyUI if its marker is ready, otherwise labelled original fallback. Rebuild after source changes; only reuse the verified CSS output and exact source/lockfile provenance. See [registry](../ui-kit/enterprise-components.json), [gallery](../ui-kit/site/enterprise.html), [source](../ui-kit/site/assets/enterprise.js), [demo wiring](../ui-kit/site/assets/enterprise-demo.js).

For an actual product copy the required original `enterprise.js` and `enterprise.css` from the UI kit assets alongside the existing foundation and palette files. Load verified compiled CSS before foundation, then relevant component CSS; compile for the target source/class coverage. Include `enterprise.js` before the application's wiring. Mount only in empty dedicated containers. No demonstration-specific DOM IDs are required by the mount functions. Shell markup and layout CSS in the example use its own IDs; adapt the markup/CSS for your workspace. Destroy before remount, remove external listeners on lifecycle end. Use text-only values, never untrusted HTML. Product-specific business rules, data models, permission checks and actions remain explicit and outside generic components.

| ID | API | Contract and state |
|---|---|---|
| EL-101 | bindShell(toggle,nav,crumb,links) | Anchor-based section navigation, toggle, expanded state, current location and breadcrumb on link click; returns cleanup. Not an application router or full history/deep-link engine. |
| EL-102 | mountGrid(container,{columns,rows,filterKey,pageSize,label,onBulk}) | Unique string row IDs, scalar cell data, text search across all columns, one exact-value filter, sortable visible columns, column visibility, current-page selection, cross-page selection, clear and callback. Selection across filters is explicit, never assume visible-only bulk scope. Returns setRows, selectedIds, destroy. No edits, grouping, virtual scrolling or production bulk operations. |
| EL-103 | mountForm(container,{schema,onSubmit}) | text, textarea, select, decimal; unique field keys; required validation, one-level conditional sections, errors and focus first invalid. Hidden fields excluded from payload (retained locally until reset); visible field values validated before callback. Returns reset/destroy. No nested conditional chains, file uploads or remote validation. |
| EL-104 | mountChoice(container,{label,options,value,onChange}) | Native labelled search plus single select, unique option IDs, retains selected item when filtered out; getValue/destroy. Native keyboard selection, not custom combobox or multiselect. |
| EL-105 | minorUnits(value,scale), formatMinor(value,scale), mountForm | Exact decimal conversion with BigInt and string output; 0–6 fractional places, up to 15 whole digits; reject excess precision, exponent and grouping separators; no implicit rounding. Schema min/max are exact decimal strings; require explicit currency/scale and approved limits. 12.34 percent at scale 2 is 1234 basis points. No interest, allocation, currency conversion or accounting policy. |

```html
<div id="request-grid"></div>
<script src="assets/enterprise.js"></script>
<script>
const grid=PHEnterprise.mountGrid(document.getElementById("request-grid"),{
  columns:[{key:"id",label:"Reference"},{key:"state",label:"Status"}],
  rows:[{id:"REQ-001",state:"Draft"},{id:"REQ-002",state:"Approved"}],
  filterKey:"state",pageSize:5,label:"requests",
  onBulk:rows=>{ /* wire an approved action; show exact selection before confirmation */ }
});
</script>
```

Example shows callback integration only; do not ship a product button that silently does nothing. Guard action eligibility against actual approved role/record policy and verify outcomes.

## Verify

```bash
node ui-kit/tests/enterprise.test.cjs
python3 scripts/verify_package.py --mode all --build-ui
```

The four browser scenarios exercise selection across pages and filters, empty state, sort and column visibility, conditional validation/hidden payload and theme state, exact decimal bounds, retained search selection, navigation and 360px layout. Add app-specific tests for actual workflow/permissions, focus, all required appearance and viewport combinations, reset, lifecycle and failure recovery. Source/JS-isolate assertions do not establish real browser execution; no full accessibility or measured savings claim. Prior workbench and runtime suites remain mandatory. Future groups (drawers, charts, evidence, richer grids/forms, multiselect, workflow timeline, notifications, localization/spatial) are not implemented by this initial set.

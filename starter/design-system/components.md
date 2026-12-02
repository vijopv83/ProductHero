# Component contracts

All components consume generated semantic/component tokens. Implement with native HTML and vanilla JS by default. Every interactive control needs a real behavior, an accessible name and a testable state.

| Component | Variants | States to implement | Keyboard / accessibility |
|---|---|---|---|
| Button | Primary, secondary, danger, quiet, icon | Default, hover, focus, active, disabled, loading | Native button; accessible name; disabled reason where needed |
| Input | Text, number, date, search, currency | Default, focus, invalid, disabled, read-only | Visible label; hint/error via aria-describedby |
| Select | Single, multi (only if needed) | Default, focus, invalid, disabled | Native select unless custom interaction is justified |
| Badge/status | Neutral, info, success, warning, danger | Static and live update | Text plus icon; never color-only |
| Card/panel | Standard, interactive, summary | Default, hover only if actionable | Use semantic heading and avoid nested interactive controls |
| Data table | Read-only, selectable, action rows | Loading, empty, populated, filtered, error | Caption/headers; contained scroll; sort state announced |
| Dialog | Confirm, form, detail | Open, validation error, submitting | Focus trap/management, Escape, cancel, restore focus |
| Tabs | Primary, secondary | Selected, focus, disabled | Correct tablist/tab/tabpanel semantics or native links |
| Alert/toast | Info, success, warning, danger | Visible, dismissible, timed only when safe | Announce status; do not disappear before user can read |
| Workflow stepper | Linear, branching | Current, complete, blocked, rejected | State text; do not rely on color |
| Timeline | Audit, activity, event | Normal, exception, pending | Chronological labels and timestamps |
| Chart | Trend, comparison, composition, distribution | Loading, no data, error, populated | Legend, labels, textual/table alternative |

## Component acceptance rule

A component is not complete because it looks correct. Its states, keyboard behavior, theme behavior, responsive behavior, data semantics and error recovery must be tested.

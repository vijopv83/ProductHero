# Workflow routing — situation first

Load only the matching workflow and module. Explicit read-only requests never authorize edits. The master owns aliases and boundaries; this table owns selection. No external skill execution.

| User situation | Workflow | First output |
|---|---|---|
| Vague idea or feature; user holds the missing context | `/grill-me` | Decision questions and clarified choices |
| Large effort spanning sessions; route is unclear | `/wayfinder` | Decision map, dependencies and unresolved questions |
| External facts block a decision | `/research` | Bounded, cited research report |
| A client/domain expert holds missing facts | `/to-questionnaire` | Targeted questionnaire for that recipient |
| Visual/behavioral question cannot be settled by talking | `/experiment` | Small disposable, runnable evidence |
| Need a permanent stakeholder walkthrough | `/prototype` | Versioned static HTML prototype |
| Need to transfer work to another context/person | `/handoff` | Portable handoff file |
| User wants sustained capability development | `/teach` | Cited learning workspace and practice plan |
| User signals they do not understand | `/wait-what` | Plain-English re-explanation |
| Editing any document an agent must follow | `/writing-for-agents` | Tested, clear instruction artifact |
| Request is already clear and bounded | `/plan` or `/improve` | Scoped implementation plan |
| Approved HTML build | `/build`, `/prototype` | Runnable entry point and approved behavior; verify and deliver |
| Existing approved change | `/import`, `/improve` | Protected baseline, scoped diff and regression |
| Failure with uncertain cause | `/debug`, `/tdd` | Reproduction, classification and supported root cause |
| Read-only assessment | `/critique`, `/ui-audit`, `/code-review` | Findings without edits |
| New product or investment | `/viability` | Evidence, scenarios and proceed/validate/pivot/stop |
| ProductHero itself changes | capability preservation gate | Baseline comparison, disposition per ID and actual evidence |

Use [module map](../modules/README.md). For agent-readable documents always apply [writing-for-agents](../workflows/09-writing-for-agents.md). Do not force a full lifecycle on clear small changes.

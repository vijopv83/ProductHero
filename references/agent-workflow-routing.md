# Workflow routing quick reference

| Situation | Route | Output | Do not do |
|---|---|---|---|
| Vague idea, one-session decision | `/grill-me` | Confirmed decisions, assumptions, open questions | Draft a full plan before clarifying |
| Large, multi-session unclear effort | `/wayfinder` | Decision map and tickets | Implement inside decision tickets |
| External facts block a decision | `/research` | Cited, dated report | Endless browsing or unsourced conclusions |
| Visual/behavior question cannot be discussed | `/experiment` | Disposable runnable evidence | Harden into production |
| Need permanent stakeholder demo | `/prototype` | Versioned static HTML walkthrough | Treat as throwaway |
| Missing knowledge belongs to another person | `/to-questionnaire` | Targeted questionnaire | Guess or ask the user to invent their answer |
| Work must move to another session/person/repo | `/handoff` | Portable context file | Create redundant handoffs for same-session work |
| User wants sustained capability development | `/teach` | Learning workspace and progress records | Claim mastery from reading |
| User signals confusion | `/wait-what` | Plain-English re-pitch | Auto-invoke or simply truncate |
| Editing agent-readable docs | `/writing-for-agents` | Clear, tested instruction artifact | Optimize word count at cost of behavior |

| Unexpected behavior or failing test | `/debug` | Reproduction, classification and root-cause evidence | Guess fixes or weaken tests |
| Approved behavior change | `/tdd` | Valid Red, minimal Green, regression | Treat harness failures as Red |
| Candidate review and completion | `/code-review`, `/verify` | Spec/quality review and fresh evidence | Claim release readiness without approvals |

See [native engineering](native-engineering.md) for proportional planning and local execution.

## Shared lifecycle

`grill-me` / `research` / `to-questionnaire` / `experiment` → decisions and evidence → `wayfinder` if multi-session → `plan` → durable `/prototype` → test/review → handoff/release. This is a routing aid, not a mandatory linear waterfall; use only the steps needed for the task.

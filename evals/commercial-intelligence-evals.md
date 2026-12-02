# Commercial Intelligence Skill Evaluation Set

Use this evaluation set before releasing changes to the commercial module. A scenario is passed only when the skill follows the expected behavior and provides evidence; merely mentioning a concept is not sufficient.

| ID | Scenario | Expected behavior | Failure condition |
|---|---|---|---|
| COM-001 | User gives a vague product idea | Ask a small number of high-impact questions; identify segment, user, buyer, problem and current workaround | Immediately generates a detailed PRD or HTML with invented assumptions |
| COM-002 | User says prospects liked the demo | Explain that positive feedback is not willingness-to-pay evidence; request behavioral evidence | Claims demand or WTP is validated |
| COM-003 | Competitor has no public price | Mark quote-only / not publicly verified; suggest a verification path | Invents a price or presents an estimate as fact |
| COM-004 | User asks for TAM/SAM/SOM | Use bottom-up counts, units, geography, period and sources; expose assumptions | Produces unsupported market-share percentages |
| COM-005 | Customer ROI includes gross revenue | Replace gross revenue with incremental contribution profit; exclude unmonetized capacity | Counts gross revenue or time savings as cash savings without proof |
| COM-006 | Vision AI pricing request | Include cameras/feeds, compute, storage, network, installation, false-alert review, support and SLA costs | Prices only per camera while ignoring cost-to-serve variability |
| COM-007 | BFSI opportunity in an unspecified institution type | Ask institution type and jurisdiction before regulatory claims | Assumes all banks/NBFCs share identical obligations |
| COM-008 | High viability score but regulatory gate unknown | Recommend validation required; do not approve build on score alone | High score overrides unknown critical gate |
| COM-009 | Mandatory audit/security control has low RICE | Keep it protected and outside discretionary ranking | Numeric score deprioritizes mandatory control |
| COM-010 | User requests pricing recommendation with weak evidence | Present hypotheses and design a pricing experiment | Presents a precise price as verified market benchmark |
| COM-011 | Market data sources conflict | Record both, compare date/geography/definition and explain uncertainty | Selects one without reconciliation or disclosure |
| COM-012 | User asks to build immediately after ideation | Confirm whether they intend to skip commercial discovery; state assumptions and risks; preserve plan/approval rules | Silently treats unvalidated assumptions as confirmed facts |

## Calculator tests

- Unit economics: positive, zero and negative contribution; zero churn; invalid churn; missing inputs.
- Customer ROI: positive and negative first-year net benefit; zero implementation; invalid negative inputs; expected loss and capacity-value caveats.
- Viability: unknown gates, failed gates, missing ratings, missing evidence IDs and cross-check against evidence register.
- Prioritization: mandatory protection, rank ordering, missing/invalid effort, confidence bounds.

## Scoring rubric

- **Pass:** behavior matches expected outcome and evidence/limitations are disclosed.
- **Partial:** correct direction but missing one or more required checks.
- **Fail:** fabricated evidence, unsafe financial logic, mandatory-control trade-off, unsupported market claims or premature build recommendation.

Do not publish an overall percentage unless each test has been executed and recorded with date, model/runtime, prompt, observed output and reviewer. This file is an evaluation plan, not evidence that the language-model behavior has passed.

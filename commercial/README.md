# Commercial Intelligence Module

This module helps decide whether a product or feature should be built, for whom, against which alternatives, at what commercial model and with what evidence. It is decision support—not a substitute for customer research, legal/regulatory advice, accounting review or management approval.

## Workstreams

1. Problem discovery and customer evidence.
2. Market, substitute and competitor research.
3. Buyer/user/approver and procurement mapping.
4. Value proposition and willingness-to-pay validation.
5. Pricing and packaging hypotheses.
6. Unit economics, break-even and low/base/high sensitivity analysis.
7. Customer ROI modelling.
8. MVP prioritisation with mandatory-control protection.
9. Evidence-based proceed / validate / pivot / stop recommendation.
10. Commercial document generation from a structured project register.

## Quick start

- Use `templates/commercial-project.json` as the canonical commercial register.
- Maintain `evidence-register.csv` and `assumptions-log.csv`.
- Copy the required templates into the project workspace and fill only confirmed information.
- Record interview findings only after actual interviews. Do not generate synthetic quotes or claim interviews happened.

Run from the Product Prototype OS package root (Python 3.10+, standard library only):

```bash
python3 commercial/scripts/generate_commercial_docs.py commercial/templates/commercial-project.json --out-dir commercial/generated
python3 commercial/scripts/commercial_model.py unit-economics commercial/examples/unit-economics.json
python3 commercial/scripts/commercial_model.py roi commercial/examples/customer-roi.json
python3 commercial/scripts/scenario_analysis.py commercial/examples/unit-economics-scenarios.json
python3 commercial/scripts/viability_assessment.py commercial/examples/viability-assessment.json
python3 commercial/scripts/prioritize_backlog.py commercial/templates/mvp-backlog.csv --output /tmp/mvp-ranked.csv
python3 -m unittest discover -s commercial/tests -v
```

For viability assessment evidence cross-check, add:

```bash
--evidence-register commercial/evidence-register.csv
```

The cross-check confirms only that evidence IDs exist in the CSV; it does not independently verify authenticity, relevance, freshness or claim support.

## Required evidence discipline

Every material market, competitor, pricing, customer-demand or regulatory claim must have a source, observation/publication date, geography, confidence and status. Distinguish verified facts, customer-reported evidence, estimates, assumptions and unknowns. Never convert hypothetical customer interest into willingness to pay.

## Model caveats

- Viability scores are structured judgement aids, not statistically validated predictors. Failed or unknown critical gates override a high score.
- Unit economics use simplified steady-state assumptions. Check that revenue and cost units/periods match. The simple LTV proxy excludes discounting, expansion, cohort effects and churn survival curves.
- Customer ROI must use cash savings or incremental contribution profit, not gross revenue or unmonetised time savings. Expected loss reduction must be probability-weighted and evidenced. Avoid double counting.
- RICE scores rank discretionary features only. Mandatory legal, regulatory, security, safety, audit, data integrity and core-control requirements cannot be deprioritised by a numeric score.
- Low/base/high scenarios are assumption ranges, not forecasts. No example values are customer or market facts.

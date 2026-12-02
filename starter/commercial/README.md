# Project Commercial Workspace

This folder is the project-level copy of the commercial templates. Replace blank values and examples with project evidence; never copy illustrative values as if they were actual.

## Start

1. Fill `project.json` with confirmed project information. Leave unknown values blank/null.
2. Maintain `evidence-register.csv` and `assumptions-log.csv`.
3. Copy relevant templates into this folder and maintain customer discovery, competitor, market-sizing and pricing evidence.
4. Generate the commercial draft documents:

```bash
python3 scripts/commercial/generate_commercial_docs.py commercial/project.json --out-dir commercial/generated
```

5. Run calculations:

```bash
python3 scripts/commercial/commercial_model.py unit-economics commercial/examples/unit-economics.json
python3 scripts/commercial/commercial_model.py roi commercial/examples/customer-roi.json
python3 scripts/commercial/scenario_analysis.py commercial/examples/unit-economics-scenarios.json
python3 scripts/commercial/viability_assessment.py commercial/examples/viability-assessment.json --evidence-register commercial/evidence-register.csv
python3 scripts/commercial/prioritize_backlog.py commercial/templates/mvp-backlog.csv --output commercial/generated/mvp-ranked.csv
```

All values in `examples/` are illustrative. The evidence-ID checker confirms only that an ID exists, not that the evidence supports the claim. Review the formulas, assumptions, exclusions and outputs before decisions.

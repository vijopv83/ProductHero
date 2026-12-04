# ProductHero v1.4.1 — Validation record (draft)

Date: 2026-12-04. Candidate scope: standalone design and engineering discipline.

## Repository structure

- Candidate Git tree inspected: one SKILL.md, no Git submodule or retired external skill adapter paths.
- Master context: 14829 bytes in the updated skill; under the 15,000-byte limit.
- Existing v1.3.1 historical evidence is retained under evidence/. It does not prove this candidate passes.

## Candidate execution status

| Check | Status |
|---|---|
| Full Python package validator | NOT RUN |
| Python unit tests and new native scanner tests | NOT RUN |
| Commercial tests | NOT RUN |
| Starter static and browser regression | NOT RUN |
| Independent model behavior evaluations | NOT RUN |
| Product-specific browser, accessibility and performance | NOT RUN |
| Deployment and UAT | NOT RUN |

Remote GitHub source edits do not execute Python or prove visual/functional quality. The ten ND and fourteen ENG scenarios are proposed behavior evaluations, not executed model benchmarks. Structural content checks do not establish model adherence.

## Reproduce locally from repository root

```bash
python3 scripts/validate_skill_package.py
python3 -m unittest discover -s tests -v
python3 -m unittest discover -s commercial/tests -v
python3 scripts/design_scan.py starter/site --json
python3 scripts/run_checks.py starter --baseline baselines/starter-features.json --in-memory
```

Run actual browser tests in the target environment, inspect screenshots and all required themes, test negative and boundary cases and confirm no regressions before release. Static lint and HTML contract comparison do not establish WCAG compliance, dynamic behavior or business correctness. Do not promote candidate to a release until mandatory checks and stakeholder approval pass.

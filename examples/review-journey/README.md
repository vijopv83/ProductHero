# Reference journey: independent request review

This small synthetic example links idea, prototype, artifacts, planning and real application. It is not a client project or a production starter.

1. **Idea:** a maker submits a valid request; an independent reviewer approves or rejects. Ask who may see or change requests, whether rejection requires a reason, and what evidence is required.
2. **Canonical input:** [product.example.json](../../templates/artifacts/product.example.json) contains proposed requirements, screen and component contracts, estimates, milestones, tests and open decisions. Treat the synthetic fixture as a demonstration, not approval.
3. **Mock:** [mock/index.html](mock/index.html) demonstrates the same submit/review scope with simulated roles and records. Compile and bundle it with the standalone engine; the actual application replaces simulated APIs with real HTTP and persistence. It is not pixel-identical or a production UI.
4. **Artifacts:** run the commands below; generate private design contracts, docs, planning and implementation prompt.
5. **Actual application:** this folder contains a small real UI, HTTP API, SQLite schema, server-side role checks and transactional history. It implements the two reference features (submission and independent approval/rejection); resubmission in the proposed workflow is unresolved and not implemented. No real identities or production integrations.
6. **Verify:** API/integration tests and Chromium browser test. Actual CI evidence is separate from these instructions. No claim of full product or regulatory acceptance.

From the ProductHero root (new output paths):
```bash
python scripts/artifact_engine.py generate templates/artifacts/product.example.json /tmp/ph-reference-docs --mode complete
python scripts/artifact_engine.py verify templates/artifacts/product.example.json /tmp/ph-reference-docs
python scripts/artifact_engine.py package /tmp/ph-reference-docs /tmp/ph-reference.zip
cd examples/review-journey
python -m unittest -v test_app.py
python app.py --db /tmp/ph-reference.sqlite --port 8765
```
Open http://127.0.0.1:8765 and authenticate with random local credentials printed by the server. Use separate browser profiles for maker and reviewer. Do not expose this server outside localhost. Run `python browser_test.py` with approved Playwright and Chromium installed. No external AI skills are needed.

**Trace:** REQ-001/F-001/TC-001 maps to POST /api/requests; REQ-002/F-002/TC-002 maps to POST /api/decision and the forbidden maker attempt. Integration tests also cover bad amount, cross-owner visibility, repeat decision and rejection reason. Human approval and unresolved scope remain explicit.

## Build the matching offline mock

From the skill root, install the pinned UI kit dependencies as described in [standalone delivery](../../references/standalone-delivery.md). Then:

```bash
python scripts/standalone_delivery.py examples/review-journey/mock /tmp/ph-reference-mock --version synthetic-1
python scripts/verify_standalone.py /tmp/ph-reference-mock examples/review-journey/mock-parity.json /tmp/ph-reference-mock/verification-report.json
```

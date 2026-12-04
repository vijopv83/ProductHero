# Artifact Management Engine

For substantial new product work or a requested handoff, use the structured [canonical example](../templates/artifacts/product.example.json) as a separate, explicit schema. The existing starter's legacy spec/project.json and generate_docs.py remain supported; migrate only after reviewing the mapping with the owner. Do not overwrite existing specifications or invent approval references. Select the mode proportionate to the request.

## Generate and verify

```bash
python scripts/artifact_engine.py generate /private/product.json /private/new-artifacts --mode complete
python scripts/artifact_engine.py verify /private/product.json /private/new-artifacts
python scripts/artifact_engine.py compare /private/previous.json /private/product.json
python scripts/artifact_engine.py generate /private/product.json /private/new-version --mode developer --before /private/previous.json
```

Modes: experiment, client-demo, mvp, developer, qa, project-management, complete. Project-management and complete use the [project planning engine](project-planning.md) when explicit planning inputs exist. Missing inputs produce a BLOCKED planning record, not invented dates. All include a canonical snapshot, traceability CSV, tests, consistency and manifest records; selected Markdown documents, search/filter portal and release notes vary by scope. Preserve stable IDs, approval status, open questions and retired records. Approved dependencies must also be approved. Missing requirement-to-screen-to-test mappings are exposed as gaps, not silently approved. Define nonfunctional requirements in requirements, and their applicable cases; detailed data types, permissions, API details and workflows must come from reviewed product records, not generic guesses. Do not equate mapping with executed test coverage.

Changes compare exact records and traverse linked dependencies conservatively, including old links. Validate actual source dependencies, affected artifacts and tests separately. New version required when content changes; compare against the original approved snapshot. No automatic edit of canonical content, approvals or existing product. Verify regenerates expected content and checks exact bytes and manifest; semantic consistency and product behavior still need review. Keep source and private records out of public Pages.

## Actual application implementation prompt

Developer, QA, project-management and complete modes include implementation.md, a portable coding-agent prompt using the canonical definition and prototype as references. It asks for real implementation in the authorized product workspace, not another static demo. It does not authorize ProductHero itself to silently add a backend, deployment or real integrations. Confirm material architecture, roles, data and security decisions before implementation; real application development occurs in the chosen engineering environment with approved tools. See [actual application prompt](../templates/artifacts/build-actual-application.md).

## Native Office and PDF exports

Optional local dependencies: install the pinned requirements-artifacts.txt in an approved environment. Run:
```bash
python scripts/export_artifacts.py /private/new-artifacts /private/new-office --formats docx xlsx pdf pptx
```
Creates real DOCX (combined documents), XLSX (record and trace sheets), PDF (combined documents) and PPTX (summary overview) with readback report. PDF currently supports CP1252 with built-in fonts; unsupported text blocks PDF export rather than silently substituting glyphs. Review layout and pagination manually; these are not production-grade publication templates. Other language/font support is a separate task. No fake file extensions.

## Private delivery package

```bash
python scripts/artifact_engine.py package /private/new-artifacts /private/delivery.zip
python scripts/artifact_engine.py package /private/new-artifacts /private/complete.zip --product-root /private/product --attachments /private/approved-files.json
```
The optional attachment JSON is an array of records with relative path, sha256, approved_private_delivery:true and a real approval_ref. Include reviewed standalone HTML, modular files, office exports and actual test evidence explicitly; no recursive directory or secrets collection. Output includes SHA-256 inventory, not public publication approval. Human privacy review required; path/hash checks are not sensitive-data detection. Actual ZIP creation never uploads, merges or deploys anything.

## Acceptance boundaries

Run native tests and CI synthetic fixture; report all actual execution separately. Canonical test definitions default to NOT RUN and cannot assert PASS. Product approval, actual application readiness, runtime behavior, semantic artifact accuracy and independent agent evaluations remain separate. Retain previous artifact versions in separate private directories; never overwrite.

Client-demo, MVP, developer and complete modes include [design artifacts](design-artifacts.md) when explicit canonical design is supplied; otherwise a blocked design record. Existing legacy design system remains supported.

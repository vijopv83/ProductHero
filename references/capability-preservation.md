# Skill Capability Preservation Gate

**Trigger:** any change to ProductHero itself (instructions, modules, references, commands, libraries, scripts, templates, tests or release records). Not a stage for routine product HTML work. Keep the master small; load detailed methods selectively. Follow writing-for-agents. Optimize actual context and implementation effort, not word count alone.

## Baseline and stable IDs

Use an independently selected approved prior Git commit, chosen by the owner/reviewer rather than the candidate. Never compare the candidate registry to itself or replace the prior registry to clear a failure. The initial v1.6.1 bootstrap inventory reconstructs native obligations from v1.4.1 and v1.6.0; its coverage needs owner review. It is not an earlier approved release or proof of behavior. Subsequent changes use the approved prior revision's registry from Git. Prior retired IDs remain tombstones; never reuse IDs. Add newly identified obligations as new IDs; a registry is an inventory, not an exhaustive proof.

## Review procedure

1. Before editing inspect prior registry, relevant original source, current router, implementation and tests. Identify impacted and unaffected IDs and dependency routes. Confirm scope; no silent capability retirement.
2. Preserve each original contract and its activation trigger, expected artifact, acceptance, failure handling and boundaries. Route to a single canonical reference. Restore lost specifics; do not simply match words. Preserve protected tests. Record every prior ID in the candidate registry and review with a disposition: retained (same contract), improved (same or stronger obligation), equivalent (alternate implementation with prior-contract mapping), retired (explicit owner approval), added (new ID only). New retirement retains a tombstone and exact prior contract; no automatic waiver of safety/business controls. A previously retired ID stays retired unless separately approved in a later change.
3. Record rationale and previous contract for improved/equivalent/retired rows. Include source paths, meaningful anchors and scenario IDs for active capabilities. Check actual router reachability and selectivity manually; a file/anchor match cannot prove meaning.
4. Run the structural gate, then exercise the same acceptance scenarios against baseline and candidate, including negative tests and affected cross-module routes. Inspect actual output, not just model claims. Measure master bytes and actual loaded context, implementation time, acceptance coverage and regressions on matched tasks. Reuse approved evidence only if rerun/confirmed against the same full-package fingerprint; do not transfer evidence from a different candidate. Record each active ID's PASSED/FAILED/BLOCKED/NOT RUN and evidence paths under capabilities/evidence/. Document human or authorized local reviewer identity and test command, fixture, revision, expected/actual and artifact. A JSON assertion or fabricated report is not proof.
5. Run release mode. All active capabilities require PASSED and evidence bound to the current package fingerprint; structural pass alone is not release-ready. For a new retirement supply a separate owner approval record outside this repository matching exact ID, reason, baseline revision and candidate version. A reviewer must authenticate the approval and assess semantic equivalence and evidence; the script checks record structure, not identity or truth. Retirements are not allowed to weaken mandatory legal/security/privacy/business controls. Do not modify the gate or baseline to hide a regression.
6. Report counts by disposition and evidence status, unresolved items and next action. A draft may be retained with gaps. Only after owner review and mandatory validation may the reviewed candidate become the next protected baseline.

## Local gate

From skill root, initial review only:

```bash
python3 scripts/check_capabilities.py --bootstrap
python3 scripts/check_capabilities.py --bootstrap --release
```

Future reviews (replace placeholder with reviewer-selected full approved SHA):

```bash
python3 scripts/check_capabilities.py --base-ref APPROVED_PRIOR_COMMIT
python3 scripts/check_capabilities.py --base-ref APPROVED_PRIOR_COMMIT --release
```

The package validator calls --structure-only, which checks candidate schema, routes/anchors and evidence scenario IDs but does not compare a previous revision. For full comparison pass --bootstrap (v1.6.1 only) or --base-ref. For --base-ref, use a candidate checkout whose HEAD differs from the approved prior commit. Stage the intended package files before recording a fingerprint (Git index path list); `python3 scripts/check_capabilities.py --fingerprint` hashes the current tracked/staged package files except review and capability evidence. Include every intended source/test in the index. Evidence must be rechecked if package content changes; no automatic Git writes. In release mode the gate compares the fingerprint per active row and confirms evidence paths exist. It cannot authenticate execution or approval. Use --approvals /path/outside/repo/approvals.json for new retirements; schema described below. Bootstrap release also needs owner approval of the reconstructed inventory in that external file.

External approval JSON shape: schema 1, baseline_ref (full SHA), candidate_version, bootstrap_approved (true only after review), bootstrap_sha256 (the exact inventory SHA-256 printed by --bootstrap), owner, approval_ref (real decision reference), retirements array of objects with id, reason (exact review rationale), owner and approval_ref. Keep records outside candidate control; script cannot verify the signature or the owner's authority. Do not invent approval. Use the evidence template for real runs.

Exit 0 = requested structural or release-record checks pass; 1 = rejected capability/disposition/evidence; 2 = input/Git/IO error. No external skills, network or new Python dependencies.

## Preservation target

Retain intelligence of prior versions in on-demand references and the implementation efficiency of the local HTML UI kit. Six modules and one master remain. External skill engines, hooks, assets and calls were deliberately removed previously; never reintroduce them to achieve nominal parity. Actual daisyUI compile and browser evidence remain separate gates.

# Package verification and stabilization

Native, opt-in runner for the ProductHero skill package itself, distinct from a customer's product regression suite. No external AI skills, agents, cloud indexing, automatic package installation, release or deployment. Run from the skill checkout. Standard Python 3.10+, Node 22 recommended; Git for comparison; approved npm dependencies and Playwright/Chromium for compiled/browser verification.

```bash
python3 scripts/verify_package.py --mode core --report /path/to/new-core-results.json
# Independently review the comparison SHA first; add --base-ref SHA.
cd ui-kit
npm install # npm ci when a reviewed lockfile exists
cd ..
python3 -m pip install -r starter/requirements-dev.txt
python3 -m playwright install chromium
python3 scripts/verify_package.py --mode all --build-ui --report /path/to/new-results.json
```

The runner uses native subprocesses, creates only temporary synthetic scaffold folders and loopback HTTP servers, writes an optional new JSON report, and returns nonzero for FAILED or BLOCKED checks. It records command, output (bounded tail), exit status, version, revision and worktree-dirty flag. A selected scope with NOT RUN checks is not a full release pass. Missing verified daisyUI is BLOCKED; `--allow-fallback` permits testing the original fallback only, never clearing the compiled CSS gate. Browser prerequisites are checked first. Never run the runner against confidential customer source or publish private evidence. The legacy starter suite remains available separately via scripts/run_checks.py.

One [CSS build manifest](../ui-kit/build-inputs.json) records exact Tailwind scan inputs, manifest, package and lockfile. Build metadata hashes these and compiled CSS; scaffold, workbench copying and Node checks reject stale inputs. No claim of actual compilation until a real run. Generated CSS and npm lockfile must be reviewed before committing. CI executes the native core and browser jobs on the candidate checkout and uploads package-only synthetic logs/build assets; no deployment or automatic baseline approval. The CI comparison uses the review-record SHA, not an independently approved release baseline. Protect the actual release gate independently; never mark all capability evals passed from CI.

The new palette browser suite checks the 44 declared token pairs in computed browser CSS across 30 variants; it does not certify actual rendered components or WCAG conformance. Runtime and workbench scenarios assert actual loaded library and workflow behavior. More product-specific tests and human review remain required. The project-index CLI suite checks real file handling, stale detection, no overwrite and unsafe path rejection. No measured speed or full semantic dependency claim.

Native dialog result assertions must wait for the expected business result (Playwright expect), not assume a close event has already dispatched on return from click. Preserve exact outcome assertions; no arbitrary sleeps, retries to hide failure or weakened checks. See the first CI evidence in [validation](../VALIDATION.md).

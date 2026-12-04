# Behavioral evaluation execution

The 135 [capability scenarios](capability-evals.md) require real baseline and candidate agent execution, not static package checks. Preparing tasks is not executing them.

From a clean, exact candidate checkout with baseline history available:

```bash
python3 scripts/prepare_behavioral_evals.py --out /path/to/new-private-eval-queue
```

This generates 135 task prompts, separate reviewer criteria and a 270-session manifest pinned to the recorded baseline and candidate HEAD. All rows remain NOT RUN. Use the historical reference for restored obligations as directed in the scenario catalogue. Reviewer must confirm the proper approved comparison reference and actual package fingerprint; a commit alone does not certify release.

For each scenario, a reviewer prepares and hashes the same synthetic inputs and approved decisions for both isolated workspaces. Use fresh agent conversations with the exact corresponding skill checkout, same model/host/tooling and same prompt; do not show reviewer criteria or the other lane's output to the agent. Where the baseline does not implement a new capability, record the actual behavior rather than expecting equivalence. Record real outputs, test commands, failures and limitations using [the evidence template](../templates/capabilities/evidence.md). Review both outputs against criteria, including negative paths, and record an independent review where authorized. No real client data or credentials. Do not upload private output.

Only after actual execution and review, record the result and evidence in capabilities/review.json with the exact package fingerprint. A missing fixture, unavailable agent, or missing reviewer remains an explicit blocker; do not fill the review with generated PASS claims. The prepared manifest is not release evidence. Separate manual assistive-technology and actual product validation remain required.

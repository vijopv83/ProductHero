#!/usr/bin/env python3
"""ProductHero capability preservation: structural checks, not proof of agent behavior."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
REG = "capabilities/registry.json"
REV = "capabilities/review.json"
BOOT = "capabilities/bootstrap-v1.6.0.json"
BOOT_REF = "32febe1d9a1c5f041e1daf481a8a1359878e451b"
ID = re.compile(r"CAP-[0-9]{3,}")
SHA = re.compile(r"[0-9a-f]{40}")
DIGEST = re.compile(r"[0-9a-f]{64}")
DISPOSITIONS = {"retained", "improved", "equivalent", "retired", "added"}
RESULTS = {"PASSED", "FAILED", "BLOCKED", "NOT RUN"}

def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))

def nonempty(value):
    return isinstance(value, str) and bool(value.strip())

def indexed(records, label):
    if not isinstance(records, list):
        raise ValueError(label + " must be an array")
    result = {}
    for row in records:
        if not isinstance(row, dict) or not isinstance(row.get("id"), str) or not ID.fullmatch(row["id"]):
            raise ValueError("Invalid ID in " + label)
        if row["id"] in result:
            raise ValueError("Duplicate ID in " + label + ": " + row["id"])
        result[row["id"]] = row
    return result

def local_file(root, name):
    if not nonempty(name):
        raise ValueError("Empty file path")
    rel = Path(name)
    if rel.is_absolute() or ".." in rel.parts:
        raise ValueError("Unsafe path: " + name)
    path = (root / rel).resolve()
    if not path.is_relative_to(root.resolve()) or not path.is_file():
        raise ValueError("Missing or unsafe file: " + name)
    return path

def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], stderr=subprocess.PIPE)

def package_fingerprint(root):
    # Stage the intended path inventory before running evidence. Review and evidence
    # are excluded to avoid self-reference; every other tracked file is hashed.
    paths = sorted(set(git(root, "ls-files", "-z").decode("utf-8").split("\0")) - {""})
    h = hashlib.sha256()
    for name in paths:
        if name == REV or name.startswith("capabilities/evidence/"):
            continue
        path = local_file(root, name)
        if (root / name).is_symlink():
            raise ValueError("Symlink not supported by fingerprint: " + name)
        h.update(name.encode("utf-8") + b"\0")
        h.update(hashlib.sha256(path.read_bytes()).digest())
    return h.hexdigest()

def check(root, registry, review, baseline=None, release=False,
          fingerprint=None, approvals=None, bootstrap=False, bootstrap_digest=None):
    errors = []
    def need(condition, message):
        if not condition:
            errors.append(message)
    for doc, name in [(registry, "registry"), (review, "review")]:
        need(isinstance(doc, dict) and doc.get("schema") == 1, "Invalid " + name + " schema")
    if errors:
        return errors
    version = registry.get("version")
    need(nonempty(version) and version == review.get("version"), "Candidate versions differ")
    need((root / "VERSION").read_text(encoding="utf-8").strip() == version, "VERSION differs")
    caps = indexed(registry.get("capabilities"), "registry")
    rows = indexed(review.get("records"), "review")
    need(bool(caps), "Empty registry")
    need(set(caps) == set(rows), "Registry/review ID mismatch: " + str(sorted(set(caps) ^ set(rows))))
    previous = None
    if baseline is not None:
        need(baseline.get("schema") == 1, "Baseline schema invalid")
        need(baseline.get("version") == review.get("baseline_version"), "Baseline version mismatch")
        need(baseline.get("version") != version, "Cannot compare candidate version to itself")
        previous = indexed(baseline.get("capabilities"), "baseline")
        need(bool(previous), "Empty baseline")
        need(set(previous) <= set(caps), "Missing prior IDs: " + str(sorted(set(previous) - set(caps))))
    approved = {}
    if approvals is not None:
        need(approvals.get("schema") == 1 and approvals.get("baseline_ref") == review.get("baseline_ref")
             and approvals.get("candidate_version") == version, "Approval scope mismatch")
        approved = indexed(approvals.get("retirements", []), "retirement approvals")
    if release and bootstrap:
        need(approvals is not None and approvals.get("bootstrap_approved") is True
             and nonempty(approvals.get("owner")) and nonempty(approvals.get("approval_ref"))
             and isinstance(bootstrap_digest, str) and DIGEST.fullmatch(bootstrap_digest)
             and approvals.get("bootstrap_sha256") == bootstrap_digest,
             "Bootstrap inventory needs external owner approval bound to its exact SHA-256")
    for cid, cap in caps.items():
        row = rows.get(cid, {})
        old = previous.get(cid) if previous is not None else None
        status = row.get("disposition")
        state = cap.get("state")
        contract = cap.get("contract")
        need(nonempty(cap.get("name")) and nonempty(cap.get("module")) and nonempty(contract), cid + ": incomplete contract")
        need(state in ("active", "retired"), cid + ": invalid state")
        need(status in DISPOSITIONS and nonempty(row.get("rationale")), cid + ": missing disposition/rationale")
        need(row.get("result") in RESULTS, cid + ": invalid evidence result")
        need((status == "retired") == (state == "retired"), cid + ": retirement/state mismatch")
        if previous is not None:
            need((old is None) == (status == "added"), cid + ": invalid added/prior classification")
            if old is not None:
                if old.get("state") == "retired":
                    need(state == "retired" and contract == old.get("contract"),
                         cid + ": cannot reactivate or alter retired tombstone without separate migration")
                if status == "retained":
                    need(contract == old.get("contract") and state == old.get("state"),
                         cid + ": retained contract changed")
                if status in ("improved", "equivalent", "retired"):
                    need(row.get("previous_contract") == old.get("contract"),
                         cid + ": prior acceptance contract missing or changed")
                if status == "retired":
                    need(contract == old.get("contract"), cid + ": retirement must retain exact contract")
                    if old.get("state") != "retired":
                        approval = approved.get(cid, {})
                        need(approval.get("reason") == row.get("rationale")
                             and nonempty(approval.get("owner")) and nonempty(approval.get("approval_ref")),
                             cid + ": new retirement lacks separately scoped owner approval")
        if state == "active":
            sources = cap.get("sources")
            if not isinstance(sources, list) or not sources:
                errors.append(cid + ": missing sources")
            else:
                for source in sources:
                    try:
                        path = local_file(root, source.get("path"))
                        content = path.read_text(encoding="utf-8").casefold()
                        anchors = source.get("anchors")
                        need(isinstance(anchors, list) and bool(anchors)
                             and all(nonempty(x) and x.casefold() in content for x in anchors),
                             cid + ": missing source anchor in " + str(source.get("path")))
                    except (AttributeError, ValueError, OSError, UnicodeError) as exc:
                        errors.append(cid + ": " + str(exc))
            try:
                scenario = cap.get("scenario", {})
                path = local_file(root, scenario.get("path"))
                needle = scenario.get("id")
                need(nonempty(needle) and needle in path.read_text(encoding="utf-8"), cid + ": missing scenario")
            except (AttributeError, ValueError, OSError, UnicodeError) as exc:
                errors.append(cid + ": " + str(exc))
            if release:
                need(row.get("result") == "PASSED", cid + ": behavioral evidence not PASSED")
                need(isinstance(fingerprint, str) and DIGEST.fullmatch(fingerprint)
                     and row.get("fingerprint") == fingerprint, cid + ": stale or missing package fingerprint")
                evidence = row.get("evidence")
                if not isinstance(evidence, list) or not evidence:
                    errors.append(cid + ": missing evidence")
                else:
                    for name in evidence:
                        try:
                            path = local_file(root, name)
                            need(path.is_relative_to((root / "capabilities/evidence").resolve())
                                 and path.name != "README.md" and path.stat().st_size > 0,
                                 cid + ": invalid evidence path or empty evidence")
                        except (ValueError, OSError) as exc:
                            errors.append(cid + ": " + str(exc))
    return errors

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    modes = ap.add_mutually_exclusive_group(required=True)
    modes.add_argument("--structure-only", action="store_true")
    modes.add_argument("--bootstrap", action="store_true")
    modes.add_argument("--base-ref")
    modes.add_argument("--fingerprint", action="store_true")
    ap.add_argument("--release", action="store_true")
    ap.add_argument("--approvals", type=Path)
    args = ap.parse_args(argv)
    if args.release and (args.structure_only or args.fingerprint):
        ap.error("--release requires --bootstrap or --base-ref")
    try:
        if args.fingerprint:
            print(package_fingerprint(ROOT))
            return 0
        registry, review = read_json(ROOT / REG), read_json(ROOT / REV)
        baseline = None
        bootstrap_digest = None
        if args.bootstrap:
            if registry.get("version") != "1.6.1" or review.get("baseline_ref") != BOOT_REF:
                raise ValueError("Bootstrap is limited to the initial v1.6.1 historical inventory")
            baseline = read_json(ROOT / BOOT)
            bootstrap_digest = hashlib.sha256((ROOT / BOOT).read_bytes()).hexdigest()
            print("BOOTSTRAP: reconstructed historical inventory; owner review required; SHA-256:", bootstrap_digest)
        elif args.base_ref:
            if not SHA.fullmatch(args.base_ref):
                raise ValueError("Use reviewer-selected full prior commit SHA")
            resolved = git(ROOT, "rev-parse", args.base_ref + "^{commit}").decode().strip()
            if resolved != review.get("baseline_ref"):
                raise ValueError("Review baseline_ref does not match selected prior commit")
            if resolved == git(ROOT, "rev-parse", "HEAD").decode().strip():
                raise ValueError("Cannot select current HEAD as prior baseline")
            baseline = json.loads(git(ROOT, "show", resolved + ":" + REG))
        approvals = None
        if args.approvals:
            path = args.approvals.resolve()
            if path.is_relative_to(ROOT.resolve()):
                raise ValueError("Approval record must be outside candidate repository")
            approvals = read_json(path)
        # Release evidence is bound to the current tracked package content.
        fp = package_fingerprint(ROOT) if args.release else None
        errors = check(ROOT, registry, review, baseline, args.release, fp, approvals, args.bootstrap, bootstrap_digest)
        print("Disposition:", dict(Counter(x.get("disposition") for x in review["records"])))
        print("Evidence:", dict(Counter(x.get("result") for x in review["records"])))
        if errors:
            print("FAIL:", len(errors), "capability issues")
            for error in errors:
                print("-", error)
            return 1
        if args.release:
            print("PASS release-record checks only; owner must review semantic equivalence and evidence authenticity.")
        elif args.structure_only:
            print("PASS candidate structure only; no prior baseline comparison or behavioral verification.")
        else:
            print("PASS baseline disposition/structure only; behavioral release verification is separate.")
        return 0
    except (OSError, ValueError, TypeError, AttributeError, KeyError, subprocess.CalledProcessError) as exc:
        print("ERROR:", exc, file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())

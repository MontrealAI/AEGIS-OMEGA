"""AEGIS Ω: offline, synthetic resilient-change decision model.

No network, real systems, keys, credentials, scanning, or deployment actions.
Approval and health evidence are assumed inputs in this model, not signatures.
"""
from dataclasses import dataclass
from hashlib import sha256
from itertools import product, combinations
import json

def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()).hexdigest()

BASELINE = {"schema": 1, "history": ["genesis-demo", "checkpoint-demo"], "rights": {"alice-demo": 8, "bob-demo": 2}, "obligations": ["archive-preservation-demo"]}
PIN = digest(BASELINE)
CANDIDATE = {"component": "demo-reader", "version": 2, "test": "synthetic"}
CANDIDATE_PIN = digest(CANDIDATE)
NODES = {"A": "domain-1", "B": "domain-2", "C": "domain-3", "D": "domain-4"}
REVIEWERS = {"reviewer-1", "reviewer-2", "reviewer-3"}

@dataclass(frozen=True)
class Proposal:
    state: dict
    artifact: dict
    available: tuple[str, ...]
    approvals: tuple[str, ...]
    authorized: bool
    recovery_verified: bool
    regression_verified: bool

def evaluate(p):
    checks = {
        "continuity": digest(p.state) == PIN,
        "artifact_identity": digest(p.artifact) == CANDIDATE_PIN,
        "independent_domains": len({NODES[n] for n in p.available if n in NODES}) >= 3 and all(n in NODES for n in p.available),
        "distinct_reviews": len(set(p.approvals) & REVIEWERS) >= 2 and set(p.approvals) <= REVIEWERS,
        "authority_record": p.authorized is True,
        "recovery_evidence": p.recovery_verified is True,
        "regression_evidence": p.regression_verified is True,
    }
    return {"decision": "ELIGIBLE_FOR_REVIEW" if all(checks.values()) else "HOLD", "checks": checks}

def all_subsets(items):
    return [x for k in range(len(items)+1) for x in combinations(items, k)]

def run_campaign():
    # Exhaustive finite model: two state snapshots, two artifact identities,
    # all sixteen available-node subsets, eight reviewer subsets and 8 evidence combinations.
    states = [BASELINE, {**BASELINE, "rights": {"alice-demo": 7, "bob-demo": 3}}]
    artifacts = [CANDIDATE, {**CANDIDATE, "version": 3}]
    counts = {"cases": 0, "eligible": 0, "held": 0, "oracle_disagreements": 0,
              "availability_only_eligible": 0, "availability_only_invalid": 0}
    reasons = {k: 0 for k in evaluate(Proposal(BASELINE,CANDIDATE,(),(),False,False,False))["checks"]}
    for si, ai, ns, rs, (auth, recovery, regression) in product(
        range(2), range(2), all_subsets(tuple(NODES)), all_subsets(tuple(sorted(REVIEWERS))), product((False,True), repeat=3)):
        p = Proposal(states[si], artifacts[ai], ns, rs, auth, recovery, regression)
        verdict = evaluate(p)
        accepted = verdict["decision"] == "ELIGIBLE_FOR_REVIEW"
        # Independent expected set on the enumerated fixture labels; intentionally
        # tests policy conformance, not security efficacy in a real environment.
        expected = (si,ai,auth,recovery,regression) == (0,0,True,True,True) and len(ns) in (3,4) and len(rs) in (2,3)
        counts["cases"] += 1
        counts["eligible" if accepted else "held"] += 1
        counts["oracle_disagreements"] += accepted != expected
        counts["availability_only_eligible"] += len(ns) >= 3
        counts["availability_only_invalid"] += len(ns) >= 3 and not expected
        for name, passed in verdict["checks"].items():
            reasons[name] += not passed
    return {"scope":"synthetic finite conformance model; not production security or PQ verification",
            "baseline_sha256":PIN,"candidate_sha256":CANDIDATE_PIN,"counts":counts,"hold_reasons_nonexclusive":reasons}
if __name__ == "__main__":
    print(json.dumps(run_campaign(), indent=2, sort_keys=True))

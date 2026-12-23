import unittest
from dataclasses import replace
from aegis import BASELINE,CANDIDATE,Proposal,evaluate,run_campaign

class TestDecision(unittest.TestCase):
    def setUp(self):
        self.valid=Proposal(BASELINE,CANDIDATE,("A","B","C"),("reviewer-1","reviewer-2"),True,True,True)
    def test_valid_candidate_is_eligible(self):
        self.assertEqual(evaluate(self.valid)["decision"],"ELIGIBLE_FOR_REVIEW")
    def test_all_four_available(self):
        self.assertEqual(evaluate(replace(self.valid,available=("A","B","C","D")))["decision"],"ELIGIBLE_FOR_REVIEW")
    def test_unavailable_quorum(self):
        self.assertEqual(evaluate(replace(self.valid,available=("A","B")))["decision"],"HOLD")
    def test_duplicate_nodes(self):
        self.assertEqual(evaluate(replace(self.valid,available=("A","A","B")))["decision"],"HOLD")
    def test_unrecognized_node(self):
        self.assertEqual(evaluate(replace(self.valid,available=("A","B","C","unknown")))["decision"],"HOLD")
    def test_duplicate_reviews(self):
        self.assertEqual(evaluate(replace(self.valid,approvals=("reviewer-1","reviewer-1")))["decision"],"HOLD")
    def test_unrecognized_reviewer(self):
        self.assertEqual(evaluate(replace(self.valid,approvals=("reviewer-1","reviewer-2","unknown")))["decision"],"HOLD")
    def test_changed_rights(self):
        self.assertEqual(evaluate(replace(self.valid,state={**BASELINE,"rights":{"alice-demo":9,"bob-demo":1}}))["decision"],"HOLD")
    def test_missing_obligations(self):
        self.assertEqual(evaluate(replace(self.valid,state={**BASELINE,"obligations":[]}))["decision"],"HOLD")
    def test_changed_artifact(self):
        self.assertEqual(evaluate(replace(self.valid,artifact={**CANDIDATE,"version":3}))["decision"],"HOLD")
    def test_missing_authority(self):
        self.assertEqual(evaluate(replace(self.valid,authorized=False))["decision"],"HOLD")
    def test_missing_recovery(self):
        self.assertEqual(evaluate(replace(self.valid,recovery_verified=False))["decision"],"HOLD")
    def test_missing_regression(self):
        self.assertEqual(evaluate(replace(self.valid,regression_verified=False))["decision"],"HOLD")
    def test_exhaustive_oracle(self):
        report=run_campaign()["counts"]
        self.assertEqual(report["cases"],4096)
        self.assertEqual(report["eligible"],20)
        self.assertEqual(report["held"],4076)
        self.assertEqual(report["oracle_disagreements"],0)

if __name__ == "__main__":
    unittest.main(verbosity=2)

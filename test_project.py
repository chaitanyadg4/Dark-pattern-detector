
import unittest
import tempfile
from pathlib import Path

from scorer import ComplianceScorer


class TestDarkPatternProject(unittest.TestCase):

    def setUp(self):
        self.scorer = ComplianceScorer()

    # Test 1: F1 Score
    def test_f1_score(self):

        actual = [1, 0, 0, 1, 0, 1, 0, 0]
        predicted = [1, 0, 1, 1, 0, 1, 0, 1]

        result = self.scorer.calculate_f1(
            actual,
            predicted
        )

        self.assertEqual(result, 0.75)

    # Test 2: Drip Pricing
    def test_drip_pricing(self):

        result = self.scorer.calculate_drip_pricing(
            2499,
            3146
        )

        self.assertEqual(result, 25.89)

    # Test 3: Fake Urgency Prevalence
    def test_urgency_prevalence(self):

        result = self.scorer.calculate_urgency_prevalence(
            2,
            4
        )

        self.assertEqual(result, 50.0)

    # Test 4: False Positive Rate
    def test_false_positive_rate(self):

        result = self.scorer.calculate_false_positive_rate(
            2,
            5
        )

        self.assertEqual(result, 40.0)

    # Test 5: Domain Compliance Index
    def test_domain_compliance(self):

        violations = [
            {"severity": "High"},
            {"severity": "Medium"}
        ]

        result = self.scorer.calculate_domain_compliance(
            violations,
            1
        )

        self.assertEqual(result, 66.67)

    # Test 6: Evidence Archival Integrity
    def test_evidence_integrity(self):

        violations = [
            {
                "evidence": {
                    "text": "Only 2 left",
                    "id": "stock-warning"
                }
            },
            {
                "evidence": {
                    "text": "Limited stock",
                    "id": "stock-message"
                }
            }
        ]

        with tempfile.TemporaryDirectory() as temp_dir:

            snapshot = Path(temp_dir) / "sample.html"

            snapshot.write_text(
                '<div id="stock-warning">Only 2 left</div>',
                encoding="utf-8"
            )

            result = self.scorer.calculate_evidence_integrity(
                violations,
                snapshot
            )

            self.assertEqual(result, 50.0)


if __name__ == "__main__":

    print("\n===================================")
    print(" DARK PATTERN PROJECT TESTING")
    print("===================================\n")

    unittest.main(verbosity=2)

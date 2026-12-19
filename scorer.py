
import pandas as pd
import numpy as np
from pathlib import Path


class ComplianceScorer:

    def __init__(self, report_dir="reports"):

        self.report_dir = Path(report_dir)
        self.report_dir.mkdir(parents=True, exist_ok=True)

        self.report_file = (
            self.report_dir / "compliance_report.csv"
        )

    # 1. F1 Score
    def calculate_f1(self, actual, predicted):

        if actual is None or predicted is None:
            return "Not Available"

        if len(actual) != len(predicted) or len(actual) == 0:
            return "Not Available"

        actual = np.array(actual)
        predicted = np.array(predicted)

        tp = np.sum((actual == 1) & (predicted == 1))
        fp = np.sum((actual == 0) & (predicted == 1))
        fn = np.sum((actual == 1) & (predicted == 0))

        precision = tp / (tp + fp) if tp + fp else 0
        recall = tp / (tp + fn) if tp + fn else 0

        if precision + recall == 0:
            return 0.0

        return round(
            2 * precision * recall / (precision + recall),
            4
        )

    # 2. Drip Pricing Delta
    def calculate_drip_pricing(self, listed_price, final_total):

        if listed_price is None or final_total is None:
            return "Not Available"

        if listed_price <= 0:
            return "Not Available"

        return round(
            ((final_total - listed_price) / listed_price) * 100,
            2
        )

    # 3. Fake Urgency Prevalence
    def calculate_urgency_prevalence(
        self, pages_with_scarcity, total_pages
    ):

        if total_pages <= 0:
            return "Not Available"

        return round(
            (pages_with_scarcity / total_pages) * 100,
            2
        )

    # 4. False Positive Audit Rate
    def calculate_false_positive_rate(
        self, benign_flagged, total_flagged
    ):

        if benign_flagged is None or total_flagged is None:
            return "Not Available"

        if total_flagged <= 0:
            return "Not Available"

        return round(
            (benign_flagged / total_flagged) * 100,
            2
        )

    # 5. Domain Compliance Index
    def calculate_domain_compliance(
        self, violations, total_pages
    ):

        if total_pages <= 0:
            return "Not Available"

        weights = {
            "Low": 1,
            "Medium": 2,
            "High": 3
        }

        weighted_sum = sum(
            weights.get(
                item.get("severity", "Low"), 1
            )
            for item in violations
        )

        # Calculate weighted violations per page
        weighted_per_page = weighted_sum / total_pages

        # Smooth penalty formula
        score = 100 / (
            1 + (weighted_per_page / 10)
        )

        return round(score, 2)

    # 6. Evidence Archival Integrity
    def calculate_evidence_integrity(
        self, violations, snapshot_path
    ):

        if not violations:
            return "Not Applicable"

        if not snapshot_path:
            return 0.0

        snapshot = Path(snapshot_path)

        if not snapshot.is_file():
            return 0.0

        matching_evidence = 0

        try:

            snapshot_content = snapshot.read_text(
                encoding="utf-8"
            )

            for violation in violations:

                evidence = violation.get("evidence", "")

                # Check whether the evidence is present
                # in the saved HTML snapshot
                if isinstance(evidence, dict):

                    evidence_text = evidence.get(
                        "text", ""
                    )

                    evidence_id = evidence.get(
                        "id", ""
                    )

                    if (
                        evidence_text and
                        evidence_text in snapshot_content
                    ) or (
                        evidence_id and
                        evidence_id in snapshot_content
                    ):

                        matching_evidence += 1

                else:

                    if str(evidence) and str(evidence) in snapshot_content:
                        matching_evidence += 1

            return round(
                (matching_evidence / len(violations)) * 100,
                2
            )

        except Exception:

            return 0.0

    # Generate final compliance report
    def generate_report(
        self,
        violations,
        total_pages=1,
        pages_with_scarcity=0,
        listed_price=None,
        final_total=None,
        actual_labels=None,
        predicted_labels=None,
        benign_flagged=None,
        total_flagged=None,
        snapshot_path=None
    ):

        print("\n========== COMPLIANCE SCORING ==========")

        metrics = {

            "Metric": [

                "Dark Pattern Detection F1",

                "Drip Pricing Delta (%)",

                "Fake Urgency Prevalence (%)",

                "False Positive Audit Rate (%)",

                "Domain Compliance Index (%)",

                "Evidence Archival Integrity (%)"

            ],

            "Result": [

                self.calculate_f1(
                    actual_labels,
                    predicted_labels
                ),

                self.calculate_drip_pricing(
                    listed_price,
                    final_total
                ),

                self.calculate_urgency_prevalence(
                    pages_with_scarcity,
                    total_pages
                ),

                self.calculate_false_positive_rate(
                    benign_flagged,
                    total_flagged
                ),

                self.calculate_domain_compliance(
                    violations,
                    total_pages
                ),

                self.calculate_evidence_integrity(
                    violations,
                    snapshot_path
                )

            ]
        }

        report = pd.DataFrame(metrics)

        print(report.to_string(index=False))

        report.to_csv(
            self.report_file,
            index=False
        )

        print("\nCompliance report saved successfully!")

        print("Report location:", self.report_file)

        return report

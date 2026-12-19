
import pandas as pd

from crawler import AuditCrawler

from detectors import (
    UrgencyDetector,
    HiddenCostDetector,
    SneakBasketDetector
)

from hidden_detector import HiddenElementDetector

from logger import RegulatoryFileLogger
from scorer import ComplianceScorer


class DarkPatternApplication:

    def __init__(self):
        self.crawler = AuditCrawler()
        self.logger = RegulatoryFileLogger()
        self.scorer = ComplianceScorer()

        self.detectors = [
            UrgencyDetector(),
            HiddenCostDetector(),
            SneakBasketDetector(),
            HiddenElementDetector()
        ]

    def load_test_dataset(self):
        try:
            df = pd.read_csv("reports/labeled_test_dataset.csv")
            actual = df["actual_label"].tolist()
            predicted = df["predicted_label"].tolist()
            return actual, predicted

        except Exception as error:
            print("Dataset loading error:", error)
            return None, None

    def audit_website(self, url, listed_price=None, final_total=None):

        print("\n===================================")
        print(" DARK PATTERN & DECEPTIVE UX DETECTOR")
        print("===================================")

        website_data = self.crawler.crawl_page(url)

        html = website_data["html"]
        dom_data = website_data["dom_data"]

        all_violations = []

        print("\nScanning website...")

        for detector in self.detectors:

            if isinstance(detector, HiddenElementDetector):
                results = detector.detect(dom_data, url)
            else:
                results = detector.detect(html, url)

            all_violations.extend(results)

        print("\n========== AUDIT RESULTS ==========")

        for number, violation in enumerate(all_violations, start=1):
            print(f"\nViolation {number}")
            print("Detector:", violation["detector"])
            print("Pattern:", violation["pattern"])
            print("Evidence:", violation["evidence"])
            print("Severity:", violation["severity"])

        if not all_violations:
            print("No suspicious elements detected.")

        # Save evidence and JSON audit log
        audit_record = self.logger.save_audit(
            url,
            html,
            all_violations
        )

        snapshot_path = audit_record["snapshot"]

        # Calculate fake urgency prevalence for this page
        pages_with_scarcity = int(
            any(
                item["pattern"] in ["Fake Urgency", "Countdown Timer"]
                for item in all_violations
            )
        )

        # Load manually labeled evaluation dataset
        actual_labels, predicted_labels = self.load_test_dataset()

        benign_flagged = None
        total_flagged = None

        if actual_labels is not None and predicted_labels is not None:

            benign_flagged = sum(
                1
                for actual, predicted in zip(
                    actual_labels,
                    predicted_labels
                )
                if actual == 0 and predicted == 1
            )

            total_flagged = sum(
                predicted == 1
                for predicted in predicted_labels
            )

        # Validate manually entered prices
        if (
            listed_price is not None
            and final_total is not None
            and (listed_price <= 0 or final_total < 0)
        ):
            listed_price = None
            final_total = None

        # Generate six evaluation metrics
        report = self.scorer.generate_report(
            violations=all_violations,
            total_pages=1,
            pages_with_scarcity=pages_with_scarcity,
            actual_labels=actual_labels,
            predicted_labels=predicted_labels,
            benign_flagged=benign_flagged,
            total_flagged=total_flagged,
            listed_price=listed_price,
            final_total=final_total,
            snapshot_path=snapshot_path
        )

        print("\n===================================")
        print("             AUDIT SUMMARY")
        print("===================================")
        print("Website:", url)
        print("DOM Elements:", len(dom_data))
        print("Visible Elements:", len(website_data["visible_elements"]))
        print("Hidden Elements:", len(website_data["hidden_elements"]))
        print("Total Violations:", len(all_violations))
        print("Evidence Snapshot:", snapshot_path)
        print("Audit Log: evidence/violations.json")
        print("Compliance Report: reports/compliance_report.csv")
        print("\nAudit Completed Successfully!")
        print("===================================")

        return {
            "url": url,
            "violations": all_violations,
            "audit_record": audit_record,
            "website_data": website_data,
            "compliance_report": report
        }


def get_price_details():

    print("\n========== PRICE DETAILS ==========")

    try:
        listed_price = float(
            input("Enter listed product price (₹): ")
        )

        final_total = float(
            input("Enter final checkout price (₹): ")
        )

        if listed_price <= 0 or final_total < 0:
            raise ValueError("Invalid price")

        return listed_price, final_total

    except ValueError:
        print("Invalid price. Drip pricing will be unavailable.")
        return None, None


if __name__ == "__main__":

    application = DarkPatternApplication()

    url = input("\nEnter E-Commerce Website URL: ").strip()

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    listed_price, final_total = get_price_details()

    try:
        application.audit_website(
            url,
            listed_price,
            final_total
        )

    except Exception as error:
        print("\nError during website audit:", error)

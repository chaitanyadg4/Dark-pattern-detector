
from scorer import ComplianceScorer

scorer = ComplianceScorer()

sample_violations = [
    {
        "detector": "Urgency Detector",
        "pattern": "Fake Urgency",
        "evidence": "Only 2 left",
        "severity": "Medium",
        "url": "https://example.com"
    },
    {
        "detector": "Hidden Cost Detector",
        "pattern": "Potential Hidden Cost",
        "evidence": "Handling fee",
        "severity": "High",
        "url": "https://example.com"
    }
]

scorer.generate_report(
    violations=sample_violations,
    total_pages=1,
    pages_with_scarcity=1,
    listed_price=1000,
    final_total=1150,
    actual_labels=[1, 1, 0, 0],
    predicted_labels=[1, 1, 1, 0],
    benign_flagged=1,
    total_flagged=3,
    snapshot_path="evidence/snapshots"
)

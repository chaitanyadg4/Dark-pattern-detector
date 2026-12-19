
from logger import RegulatoryFileLogger

# Sample HTML
sample_html = """
<html>
<body>
<h2>Special Product</h2>
<p>Only 2 left in stock!</p>
<div class="countdown-timer">
    Offer ends soon!
</div>
<p>Additional handling fee applies.</p>
</body>
</html>
"""

# Sample violations
sample_violations = [
    {
        "detector": "Urgency Detector",
        "pattern": "Fake Urgency",
        "evidence": "Only 2 left",
        "severity": "Medium",
        "url": "sample-ecommerce-product"
    },
    {
        "detector": "Hidden Cost Detector",
        "pattern": "Potential Hidden Cost",
        "evidence": "handling fee",
        "severity": "High",
        "url": "sample-ecommerce-product"
    }
]

# Create logger object
logger = RegulatoryFileLogger()

# Save evidence
logger.save_audit(
    "https://sample-ecommerce-product.com",
    sample_html,
    sample_violations
)

print("\nEvidence logging test completed!")

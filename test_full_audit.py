
from detectors import (
    UrgencyDetector,
    HiddenCostDetector,
    SneakBasketDetector
)

sample_html = """
<html>
<body>

<h2>Special Product</h2>

<p>Only 2 left in stock!</p>

<div class="countdown-timer">
    Offer ends soon!
</div>

<p>Additional handling fee applies.</p>

<label>
    <input type="checkbox"
           name="product_insurance"
           checked>
    Add product insurance
</label>

</body>
</html>
"""

detectors = [
    UrgencyDetector(),
    HiddenCostDetector(),
    SneakBasketDetector()
]

all_violations = []

for detector in detectors:

    results = detector.detect(
        sample_html,
        "sample-ecommerce-product"
    )

    all_violations.extend(results)

print("\n========== FULL AUDIT REPORT ==========")

for violation in all_violations:

    print("\n", violation)

print("\nTotal violations:", len(all_violations))

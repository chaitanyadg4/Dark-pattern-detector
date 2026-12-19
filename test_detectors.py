
from detectors import (
    UrgencyDetector,
    HiddenCostDetector,
    SneakBasketDetector
)

# Sample e-commerce website HTML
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

url = "https://example.com/product"

# Create detector objects
detectors = [
    UrgencyDetector(),
    HiddenCostDetector(),
    SneakBasketDetector()
]

# Run all detectors
for detector in detectors:

    results = detector.detect(sample_html, url)

    print("\nDetector:", detector.name)

    if results:

        for violation in results:
            print("Pattern:", violation["pattern"])
            print("Evidence:", violation["evidence"])
            print("Severity:", violation["severity"])

    else:
        print("No suspicious elements found.")

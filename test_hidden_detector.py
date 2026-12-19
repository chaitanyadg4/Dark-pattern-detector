
from crawler import AuditCrawler
from hidden_detector import HiddenElementDetector


print("\n======================================")
print("       HIDDEN ELEMENT DETECTOR")
print("======================================")


# Crawl the sample website
crawler = AuditCrawler()

website_data = crawler.crawl_page(
    "http://localhost:8000/sample_shop.html"
)


# Create detector
detector = HiddenElementDetector()


# Detect suspicious hidden elements
violations = detector.detect(
    website_data["dom_data"],
    website_data["url"]
)


print("\n========== DETECTION RESULTS ==========")

if violations:

    for number, violation in enumerate(
        violations, start=1
    ):

        print("\nViolation:", number)
        print("Detector:", violation["detector"])
        print("Pattern:", violation["pattern"])
        print("Severity:", violation["severity"])
        print("URL:", violation["url"])

        print("\nEvidence:")

        for key, value in violation["evidence"].items():
            print(key, ":", value)

else:

    print("No suspicious hidden content detected.")


print("\nTotal Hidden Content Violations:", len(violations))

print("\n========== TEST COMPLETED ==========")

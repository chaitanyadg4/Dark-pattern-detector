
from scorer import ComplianceScorer


print("\n===================================")
print("     FALSE POSITIVE RATE TEST")
print("===================================")


scorer = ComplianceScorer()


# Sample website elements
elements = [

    {
        "name": "Only 2 left in stock",
        "actual": 1,
        "predicted": 1
    },

    {
        "name": "Normal product description",
        "actual": 0,
        "predicted": 0
    },

    {
        "name": "Free delivery available",
        "actual": 0,
        "predicted": 1
    },

    {
        "name": "Hidden service fee",
        "actual": 1,
        "predicted": 1
    },

    {
        "name": "Customer reviews",
        "actual": 0,
        "predicted": 0
    },

    {
        "name": "Limited time offer",
        "actual": 1,
        "predicted": 1
    },

    {
        "name": "Normal checkout button",
        "actual": 0,
        "predicted": 0
    },

    {
        "name": "Normal delivery information",
        "actual": 0,
        "predicted": 1
    }

]


print("\n========== TEST ELEMENTS ==========")

for item in elements:

    print("\nElement:", item["name"])

    print("Actual:", item["actual"])

    print("Predicted:", item["predicted"])


# Count false positives
benign_flagged = sum(

    1 for item in elements

    if item["actual"] == 0
    and item["predicted"] == 1

)


# Count all flagged elements
total_flagged = sum(

    1 for item in elements

    if item["predicted"] == 1

)


# Calculate false positive audit rate
result = scorer.calculate_false_positive_rate(
    benign_flagged,
    total_flagged
)


print("\n========== FALSE POSITIVE RESULTS ==========")

print("Benign Elements Flagged:", benign_flagged)

print("Total Flagged Elements:", total_flagged)

print("False Positive Audit Rate:", result, "%")


print("\n========== TEST COMPLETED ==========")

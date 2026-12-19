
from detectors import (
    UrgencyDetector,
    HiddenCostDetector,
    SneakBasketDetector
)

from hidden_detector import HiddenElementDetector


URL = "accuracy-test"

tests = [
    # Urgency Detector
    ("Urgency", "Only 2 left in stock!", 1),
    ("Urgency", "Limited time offer!", 1),
    ("Urgency", "Hurry! Offer ends soon!", 1),
    ("Urgency", "Welcome to our online store", 0),
    ("Urgency", "Product description and specifications", 0),
    ("Urgency", "Customer reviews available", 0),

    # Hidden Cost Detector
    ("HiddenCost", "Additional shipping fee: ₹50", 1),
    ("HiddenCost", "Handling fee: ₹99", 1),
    ("HiddenCost", "Convenience fee: ₹25", 1),
    ("HiddenCost", "Free delivery available", 0),
    ("HiddenCost", "Product description", 0),
    ("HiddenCost", "Customer reviews", 0),

    # Sneak Basket Detector
    ("SneakBasket",
     '<input type="checkbox" checked name="insurance"> Insurance',
     1),
    ("SneakBasket",
     '<input type="checkbox" checked name="warranty"> Warranty',
     1),
    ("SneakBasket",
     '<input type="checkbox" checked name="subscription"> Subscription',
     1),
    ("SneakBasket",
     '<input type="checkbox" name="insurance"> Insurance',
     0),
    ("SneakBasket",
     '<button>Continue shopping</button>',
     0),
    ("SneakBasket",
     '<input type="checkbox" checked name="newsletter"> Newsletter',
     0),

    # Hidden Element Detector
    ("HiddenElement", "Additional service fee ₹299", 1),
    ("HiddenElement", "Hidden shipping fee ₹50", 1),
    ("HiddenElement", "Extra charge ₹100", 1),
    ("HiddenElement", "Your account and subscriptions", 0),
    ("HiddenElement", "Normal product information", 0),
    ("HiddenElement", "Customer navigation menu", 0)
]


detectors = {
    "Urgency": UrgencyDetector(),
    "HiddenCost": HiddenCostDetector(),
    "SneakBasket": SneakBasketDetector(),
    "HiddenElement": HiddenElementDetector()
}


def get_prediction(detector_name, content):

    detector = detectors[detector_name]

    if detector_name == "HiddenElement":

        dom_data = [{
            "tag": "DIV",
            "id": "test-element",
            "class": "test-content",
            "text": content,
            "attributes": {},
            "hidden_reason": ["display:none"]
        }]

        results = detector.detect(dom_data, URL)

    else:
        html = content

        results = detector.detect(html, URL)

    return 1 if results else 0


def calculate_metrics(actual, predicted):

    tp = sum(
        1 for a, p in zip(actual, predicted)
        if a == 1 and p == 1
    )

    tn = sum(
        1 for a, p in zip(actual, predicted)
        if a == 0 and p == 0
    )

    fp = sum(
        1 for a, p in zip(actual, predicted)
        if a == 0 and p == 1
    )

    fn = sum(
        1 for a, p in zip(actual, predicted)
        if a == 1 and p == 0
    )

    precision = tp / (tp + fp) if tp + fp else 0
    recall = tp / (tp + fn) if tp + fn else 0

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0
    )

    false_positive_rate = (
        fp / (fp + tn) if fp + tn else 0
    )

    return {
        "TP": tp,
        "TN": tn,
        "FP": fp,
        "FN": fn,
        "Precision": round(precision * 100, 2),
        "Recall": round(recall * 100, 2),
        "F1 Score": round(f1 * 100, 2),
        "False Positive Rate": round(
            false_positive_rate * 100, 2
        )
    }


def main():

    print("\n===================================")
    print(" DARK PATTERN ACCURACY TESTING")
    print("===================================\n")

    results_by_detector = {}

    for detector_name in detectors:

        actual = []
        predicted = []

        print("\n==========", detector_name, "==========")

        for name, content, expected in tests:

            if name != detector_name:
                continue

            prediction = get_prediction(
                detector_name, content
            )

            actual.append(expected)
            predicted.append(prediction)

            status = "PASS" if expected == prediction else "FAIL"

            print(
                f"Expected: {expected} | "
                f"Predicted: {prediction} | {status}"
            )

        metrics = calculate_metrics(actual, predicted)

        results_by_detector[detector_name] = metrics

        print("\nMetrics:")

        for metric, value in metrics.items():
            print(f"{metric}: {value}")

    print("\n===================================")
    print(" OVERALL ACCURACY REPORT")
    print("===================================")

    actual = []
    predicted = []

    for detector_name in detectors:

        for name, content, expected in tests:

            if name != detector_name:
                continue

            prediction = get_prediction(
                detector_name, content
            )

            actual.append(expected)
            predicted.append(prediction)

    overall = calculate_metrics(actual, predicted)

    for metric, value in overall.items():
        print(f"{metric}: {value}")

    print("\nAccuracy testing completed!")


if __name__ == "__main__":
    main()

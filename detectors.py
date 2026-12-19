
import re
from bs4 import BeautifulSoup

from auditor import WebPageAuditor


# 1. Detect Fake Urgency
class UrgencyDetector(WebPageAuditor):

    def __init__(self):
        super().__init__("Urgency Detector")

        self.patterns = [
            r"only\s+\d+\s+left",
            r"limited\s+stock",
            r"selling\s+fast",
            r"limited\s+time\s+offer",
            r"offer\s+ends\s+soon"
        ]

    def detect(self, html, url):

        violations = []
        soup = BeautifulSoup(html, "html.parser")

        page_text = soup.get_text(" ", strip=True)

        for pattern in self.patterns:

            matches = re.findall(
                pattern,
                page_text,
                re.IGNORECASE
            )

            for match in matches:

                violations.append(
                    self.create_violation(
                        "Fake Urgency",
                        match,
                        "Medium",
                        url
                    )
                )

        # Check for countdown timer elements
        timers = soup.select(
            '[class*="countdown"], '
            '[id*="countdown"], '
            '[data-countdown]'
        )

        for timer in timers:

            violations.append(
                self.create_violation(
                    "Countdown Timer",
                    str(timer)[:300],
                    "Medium",
                    url
                )
            )

        return violations


# 2. Detect Potential Hidden Costs
class HiddenCostDetector(WebPageAuditor):

    def __init__(self):
        super().__init__("Hidden Cost Detector")

        self.patterns = [
            r"shipping\s+fee",
            r"handling\s+fee",
            r"service\s+charge",
            r"convenience\s+fee",
            r"packaging\s+charge",
            r"delivery\s+charge"
        ]

    def detect(self, html, url):

        violations = []
        soup = BeautifulSoup(html, "html.parser")

        page_text = soup.get_text(" ", strip=True)

        for pattern in self.patterns:

            matches = re.findall(
                pattern,
                page_text,
                re.IGNORECASE
            )

            for match in matches:

                violations.append(
                    self.create_violation(
                        "Potential Hidden Cost",
                        match,
                        "High",
                        url
                    )
                )

        return violations


# 3. Detect Sneak Basket
class SneakBasketDetector(WebPageAuditor):

    def __init__(self):
        super().__init__("Sneak Basket Detector")

        self.keywords = [
            "insurance",
            "warranty",
            "protection",
            "subscription",
            "donation",
            "membership"
        ]

    def detect(self, html, url):

        violations = []
        soup = BeautifulSoup(html, "html.parser")

        checkboxes = soup.find_all(
            "input",
            {"type": "checkbox"}
        )

        for checkbox in checkboxes:

            is_checked = (
                checkbox.has_attr("checked")
                or checkbox.get("aria-checked") == "true"
            )

            if not is_checked:
                continue

            details = " ".join([
                checkbox.get("name", ""),
                checkbox.get("id", ""),
                checkbox.get("value", ""),
                checkbox.get("aria-label", "")
            ]).lower()

            parent = checkbox.parent

            if parent:
                details += " " + parent.get_text(
                    " ",
                    strip=True
                ).lower()

            for keyword in self.keywords:

                if keyword in details:

                    violations.append(
                        self.create_violation(
                            "Pre-selected Add-on",
                            details[:300],
                            "High",
                            url
                        )
                    )

                    break

        return violations

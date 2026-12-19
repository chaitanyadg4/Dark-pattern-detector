
from auditor import WebPageAuditor
import re


class HiddenElementDetector(WebPageAuditor):

    def __init__(self):
        super().__init__("Hidden Element Detector")

        self.suspicious_keywords = [
            "hidden fee",
            "additional fee",
            "service fee",
            "handling fee",
            "delivery fee",
            "shipping fee",
            "extra charge",
            "additional charge",
            "hidden charge",
            "insurance charge",
            "subscription fee",
            "processing fee",
            "convenience fee"
        ]

        self.ignored_tags = [
            "HEAD", "META", "TITLE", "STYLE",
            "SCRIPT", "NOSCRIPT", "LINK", "BR"
        ]

        self.ignored_ui_keywords = [
            "navigation",
            "nav-",
            "menu",
            "header",
            "footer",
            "flyout",
            "account",
            "dropdown",
            "sidebar",
            "search",
            "cookie",
            "modal"
        ]

    def detect(self, dom_data, url):

        violations = []

        for element in dom_data:

            tag = element.get("tag", "").upper()

            if tag in self.ignored_tags:
                continue

            hidden_reasons = element.get("hidden_reason", [])

            actual_hidden_reasons = [
                reason for reason in hidden_reasons
                if reason != "zero dimensions"
            ]

            if not actual_hidden_reasons:
                continue

            element_id = str(element.get("id", ""))
            element_class = str(element.get("class", ""))
            text = str(element.get("text", ""))

            ui_details = (
                element_id + " " + element_class
            ).lower()

            # Ignore ordinary navigation and interface elements
            if any(
                keyword in ui_details
                for keyword in self.ignored_ui_keywords
            ):
                continue

            searchable_text = text.lower()

            matched_keywords = [
                keyword
                for keyword in self.suspicious_keywords
                if keyword in searchable_text
            ]

            # Require meaningful fee-related evidence
            if not matched_keywords:
                continue

            money_pattern = r"(₹|rs\.?|inr)\s*[\d,]+"

            has_money = bool(
                re.search(money_pattern, searchable_text)
            )

            evidence_text = text.strip()

            if not evidence_text:
                continue

            evidence = {
                "tag": tag,
                "id": element_id,
                "class": element_class,
                "text": evidence_text,
                "hidden_reasons": actual_hidden_reasons,
                "matched_keywords": matched_keywords,
                "contains_money": has_money
            }

            violation = self.create_violation(
                pattern="Suspicious Hidden Content",
                evidence=evidence,
                severity="High",
                url=url
            )

            violations.append(violation)

        return violations

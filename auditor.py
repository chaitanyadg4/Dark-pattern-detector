
from abc import ABC, abstractmethod


class WebPageAuditor(ABC):

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def detect(self, html, url):
        pass

    def create_violation(self, pattern, evidence, severity, url):
        return {
            "detector": self.name,
            "pattern": pattern,
            "evidence": evidence,
            "severity": severity,
            "url": url
        }

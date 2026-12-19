

import json
import re
from pathlib import Path
from datetime import datetime
from urllib.parse import urlparse


class RegulatoryFileLogger:

    def __init__(self, base_dir="evidence"):

        self.base_dir = Path(base_dir)

        self.snapshot_dir = self.base_dir / "snapshots"

        self.snapshot_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        self.log_file = self.base_dir / "violations.json"

    def save_audit(self, url, html, violations):

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S_%f"
        )

        domain = urlparse(url).netloc or "sample_website"

        safe_domain = re.sub(
            r"[^a-zA-Z0-9_-]",
            "_",
            domain
        )

        # Save HTML snapshot
        snapshot_name = f"{safe_domain}_{timestamp}.html"

        snapshot_path = self.snapshot_dir / snapshot_name

        snapshot_path.write_text(
            html,
            encoding="utf-8"
        )

        # Create audit record
        audit_record = {
            "timestamp": datetime.now().isoformat(),
            "url": url,
            "snapshot": str(snapshot_path),
            "total_violations": len(violations),
            "violations": violations
        }

        # Read existing records
        if self.log_file.exists():

            with self.log_file.open(
                "r",
                encoding="utf-8"
            ) as file:

                audit_logs = json.load(file)

        else:

            audit_logs = []

        # Append new record
        audit_logs.append(audit_record)

        # Save JSON file
        with self.log_file.open(
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                audit_logs,
                file,
                indent=4
            )

        print("\n========== EVIDENCE SAVED ==========")

        print("HTML Snapshot:", snapshot_path)

        print("JSON Log:", self.log_file)

        print("Total Violations:", len(violations))

        return audit_record

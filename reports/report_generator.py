
import json
import csv
from pathlib import Path
from datetime import datetime, timezone


class ReportGenerator:

    def __init__(self):
        self.report_dir = Path("reports/generated")
        self.report_dir.mkdir(parents=True, exist_ok=True)

    def generate_json(self, report_data):

        timestamp = datetime.now(timezone.utc).strftime(
            "%Y%m%d_%H%M%S"
        )

        file_path = self.report_dir / f"analysis_{timestamp}.json"

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(report_data, file, indent=4, default=str)

        return file_path

    def generate_csv(self, events):

        timestamp = datetime.now(timezone.utc).strftime(
            "%Y%m%d_%H%M%S"
        )

        file_path = self.report_dir / f"cloudtrail_{timestamp}.csv"

        columns = [
            "event_time",
            "actor",
            "event_name",
            "bucket_name",
            "source_ip"
        ]

        with open(file_path, "w", newline="", encoding="utf-8") as file:

            writer = csv.DictWriter(file, fieldnames=columns)
            writer.writeheader()
            writer.writerows(events)

        return file_path

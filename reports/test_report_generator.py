
import json

from reports.report_generator import ReportGenerator


def test_json_report_generation():

    generator = ReportGenerator()

    report = {
        "scenario": "s3_bucket_policy_change",
        "coverage": 90,
        "missing_evidence": ["source_ip"]
    }

    file_path = generator.generate_json(report)

    assert file_path.exists()

    with open(file_path, encoding="utf-8") as file:
        saved_report = json.load(file)

    assert saved_report["coverage"] == 90


def test_csv_report_generation():

    generator = ReportGenerator()

    events = [
        {
            "event_time": "2026-12-22T10:30:00Z",
            "actor": "test-user",
            "event_name": "PutBucketPolicy",
            "bucket_name": "test-bucket",
            "source_ip": "192.0.2.10"
        }
    ]

    file_path = generator.generate_csv(events)

    assert file_path.exists()
    assert file_path.stat().st_size > 0

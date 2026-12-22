
import json

from evidence_engine.evidence_analyzer import EvidenceAnalyzer
from evidence_engine.scenario_registry import SCENARIOS, get_scenario
from optimization_engine.evidence_optimizer import EvidenceOptimizer
from optimization_engine.source_catalog import AWS_EVIDENCE_SOURCES
from simulator.gap_simulator import EvidenceGapSimulator
from evidence_collector.cloudtrail_collector import CloudTrailCollector
from reports.report_generator import ReportGenerator


def main():

    print("\n========== CLOUDTRACEABILITY COMPILER ==========")

    analyzer = EvidenceAnalyzer()
    optimizer = EvidenceOptimizer()
    simulator = EvidenceGapSimulator()
    report_generator = ReportGenerator()

    # 1. Load synthetic incident
    with open("datasets/sample_incident.json", encoding="utf-8") as file:
        incident = json.load(file)

    scenario = get_scenario(incident["scenario"])
    requirements = scenario["requirements"]

    # 2. Analyze evidence
    original = analyzer.analyze(requirements, incident["evidence"])

    print("\n--- SYNTHETIC EVIDENCE ANALYSIS ---")
    print(f"Scenario: {incident['scenario']}")
    print(f"Coverage: {original['sufficiency_score']}%")
    print(f"Missing: {original['missing_requirements']}")

    # 3. Simulate evidence gaps
    simulated = simulator.simulate(
        incident["evidence"],
        ["actor", "source_ip"]
    )

    gap_report = analyzer.analyze(
        requirements,
        simulated["simulated_evidence"]
    )

    print("\n--- EVIDENCE GAP SIMULATION ---")
    print(f"Coverage: {gap_report['sufficiency_score']}%")
    print(f"Missing: {gap_report['missing_requirements']}")

    # 4. Optimize sources
    recommendation = optimizer.optimize(
        requirements,
        AWS_EVIDENCE_SOURCES,
        minimum_coverage=90
    )

    print("\n--- SOURCE OPTIMIZATION ---")

    if recommendation:
        print(recommendation)
    else:
        print("No suitable source combination found.")

    # 5. Collect actual AWS events
    print("\n--- LIVE AWS CLOUDTRAIL ---")

    try:
        collector = CloudTrailCollector()
        events = collector.collect_s3_policy_events()

        print(f"Real S3 policy events: {len(events)}")

    except Exception as error:
        print(f"AWS collection error: {error}")
        events = []

    # 6. Generate reports
    report_data = {
        "synthetic_incident": {
            "scenario": incident["scenario"],
            "evidence_analysis": original,
            "gap_simulation": gap_report
        },
        "optimization": recommendation,
        "live_aws_cloudtrail": {
            "event_type": "S3 bucket policy changes",
            "events_found": len(events),
            "events": events
        }
    }

    json_path = report_generator.generate_json(report_data)
    csv_path = report_generator.generate_csv(events)

    print("\n--- REPORTS GENERATED ---")
    print(f"JSON: {json_path}")
    print(f"CSV: {csv_path}")

    print("\n========== ANALYSIS COMPLETE ==========")


if __name__ == "__main__":
    main()

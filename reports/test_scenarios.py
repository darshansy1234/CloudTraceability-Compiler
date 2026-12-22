
from evidence_engine.evidence_analyzer import EvidenceAnalyzer
from evidence_engine.scenario_registry import SCENARIOS


def test_all_scenarios_detect_missing_evidence():

    analyzer = EvidenceAnalyzer()

    incomplete_evidence = {
        "cloudtrail": {
            "event_time": "2026-12-22T10:30:00Z",
            "event_name": "TestEvent"
        },
        "config": {}
    }

    for name, scenario in SCENARIOS.items():

        report = analyzer.analyze(
            scenario["requirements"],
            incomplete_evidence
        )

        assert report["sufficiency_score"] < 100, name
        assert len(report["missing_requirements"]) > 0, name

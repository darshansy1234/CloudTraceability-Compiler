from evidence_engine.evidence_analyzer import EvidenceAnalyzer
from evidence_engine.scenario_registry import get_scenario
from simulator.gap_simulator import EvidenceGapSimulator
import json


def test_evidence_gap_detection():
    with open("datasets/sample_incident.json", encoding="utf-8") as file:
        incident = json.load(file)

    scenario = get_scenario(incident["scenario"])
    analyzer = EvidenceAnalyzer()
    simulator = EvidenceGapSimulator()

    result = simulator.simulate(
        incident["evidence"],
        ["actor", "source_ip"]
    )

    report = analyzer.analyze(
        scenario["requirements"],
        result["simulated_evidence"]
    )

    assert report["sufficiency_score"] == 76.0
    assert "actor" in report["missing_requirements"]
    assert "source_ip" in report["missing_requirements"]
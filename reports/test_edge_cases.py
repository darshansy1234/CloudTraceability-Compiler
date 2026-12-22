
from evidence_engine.evidence_analyzer import EvidenceAnalyzer
from evidence_engine.evidence_analyzer import EvidenceRequirement
from optimization_engine.evidence_optimizer import EvidenceOptimizer
from simulator.gap_simulator import EvidenceGapSimulator


def test_optimizer_returns_none_when_coverage_impossible():

    requirements = [
        EvidenceRequirement("secret_field", "cloudtrail", "Test", 10)
    ]

    sources = {
        "cloudtrail": {
            "fields": ["event_time"],
            "estimated_cost_units": 2
        }
    }

    optimizer = EvidenceOptimizer()

    result = optimizer.optimize(
        requirements,
        sources,
        minimum_coverage=90
    )

    assert result is None


def test_analyzer_handles_empty_requirements():

    analyzer = EvidenceAnalyzer()

    result = analyzer.analyze([], {})

    assert result["sufficiency_score"] == 0
    assert result["total_requirements"] == 0


def test_simulator_preserves_original_evidence():

    evidence = {
        "cloudtrail": {
            "actor": "test-user",
            "source_ip": "192.0.2.10"
        }
    }

    simulator = EvidenceGapSimulator()

    result = simulator.simulate(evidence, ["actor"])

    assert "actor" in evidence["cloudtrail"]
    assert "actor" not in result["simulated_evidence"]["cloudtrail"]

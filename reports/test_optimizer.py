
from evidence_engine.scenario_registry import SCENARIOS
from optimization_engine.evidence_optimizer import EvidenceOptimizer
from optimization_engine.source_catalog import AWS_EVIDENCE_SOURCES


def test_optimizer_all_scenarios():

    optimizer = EvidenceOptimizer()

    for name, scenario in SCENARIOS.items():

        result = optimizer.optimize(
            scenario["requirements"],
            AWS_EVIDENCE_SOURCES,
            minimum_coverage=90
        )

        assert result is not None, name
        assert result["coverage"] >= 90, name

        print(
            f"\n{name}: "
            f"{result['selected_sources']} | "
            f"Coverage: {result['coverage']}% | "
            f"Cost units: {result['estimated_cost_units']}"
        )

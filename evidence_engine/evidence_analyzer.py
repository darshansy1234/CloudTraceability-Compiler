from dataclasses import dataclass
from typing import Any


@dataclass
class EvidenceRequirement:
    field: str
    source: str
    description: str
    weight: int


class EvidenceAnalyzer:

    def analyze(self, requirements: list[EvidenceRequirement],
                evidence: dict[str, Any]) -> dict:

        results = []
        total_weight = 0
        covered_weight = 0

        for requirement in requirements:
            total_weight += requirement.weight

            source_data = evidence.get(requirement.source, {})
            is_available = requirement.field in source_data

            if is_available:
                covered_weight += requirement.weight

            results.append({
                "field": requirement.field,
                "source": requirement.source,
                "available": is_available,
                "weight": requirement.weight
            })

        score = (
            round((covered_weight / total_weight) * 100, 2)
            if total_weight else 0
        )

        return {
            "sufficiency_score": score,
            "total_requirements": len(requirements),
            "available_requirements": sum(
                item["available"] for item in results
            ),
            "missing_requirements": [
                item["field"] for item in results
                if not item["available"]
            ],
            "details": results
        }
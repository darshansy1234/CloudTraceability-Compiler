
from itertools import combinations


class EvidenceOptimizer:

    def optimize(self, requirements, sources, minimum_coverage=90):

        total_weight = sum(item.weight for item in requirements)

        if total_weight <= 0:
            return None

        best_solution = None
        best_cost = float("inf")

        source_names = list(sources.keys())

        for size in range(1, len(source_names) + 1):

            for selected in combinations(source_names, size):

                covered_fields = set()

                for source in selected:
                    covered_fields.update(sources[source]["fields"])

                covered_weight = sum(
                    item.weight
                    for item in requirements
                    if item.field in covered_fields
                )

                coverage = covered_weight / total_weight * 100

                cost = sum(
                    sources[source]["estimated_cost_units"]
                    for source in selected
                )

                if coverage >= minimum_coverage and cost < best_cost:

                    best_cost = cost

                    best_solution = {
                        "selected_sources": list(selected),
                        "coverage": round(coverage, 2),
                        "estimated_cost_units": best_cost,
                        "cost_type": "Illustrative relative units"
                    }

        return best_solution

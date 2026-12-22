import copy


class EvidenceGapSimulator:

    def simulate(self, evidence, missing_fields):

        simulated_evidence = copy.deepcopy(evidence)

        removed = []

        for source, source_data in simulated_evidence.items():
            for field in missing_fields:
                if field in source_data:
                    del source_data[field]
                    removed.append(field)

        return {
            "simulated_evidence": simulated_evidence,
            "removed_fields": removed,
            "total_removed": len(removed)
        }
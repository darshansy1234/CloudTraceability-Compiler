
AWS_EVIDENCE_SOURCES = {

    "cloudtrail": {
        "fields": [
            "event_time",
            "actor",
            "bucket_name",
            "instance_id",
            "event_name",
            "policy_arn",
            "source_ip"
        ],
        "estimated_cost_units": 2
    },

    "config": {
        "fields": [
            "old_policy",
            "new_policy",
            "configuration_time",
            "instance_state"
        ],
        "estimated_cost_units": 3
    },

    "cloudwatch": {
        "fields": [
            "event_time",
            "instance_state"
        ],
        "estimated_cost_units": 1
    }
}

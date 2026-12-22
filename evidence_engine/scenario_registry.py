
from .evidence_analyzer import EvidenceRequirement


SCENARIOS = {

    "s3_bucket_policy_change": {
        "description": "Detect changes to an S3 bucket policy",

        "requirements": [
            EvidenceRequirement("event_time", "cloudtrail", "Event timestamp", 10),
            EvidenceRequirement("actor", "cloudtrail", "Identity responsible", 10),
            EvidenceRequirement("bucket_name", "cloudtrail", "Affected bucket", 10),
            EvidenceRequirement("event_name", "cloudtrail", "Action performed", 10),
            EvidenceRequirement("source_ip", "cloudtrail", "Source IP address", 8),
            EvidenceRequirement("old_policy", "config", "Previous bucket policy", 10),
            EvidenceRequirement("new_policy", "config", "Updated bucket policy", 10),
            EvidenceRequirement("configuration_time", "config", "Configuration timestamp", 7)
        ]
    },

    "ec2_instance_state_change": {
        "description": "Analyze EC2 instance state changes",

        "requirements": [
            EvidenceRequirement("event_time", "cloudtrail", "Event timestamp", 10),
            EvidenceRequirement("actor", "cloudtrail", "Identity responsible", 10),
            EvidenceRequirement("instance_id", "cloudtrail", "Affected instance", 10),
            EvidenceRequirement("event_name", "cloudtrail", "Action performed", 10),
            EvidenceRequirement("source_ip", "cloudtrail", "Source IP address", 8),
            EvidenceRequirement("instance_state", "config", "Instance state", 10)
        ]
    },

    "iam_policy_change": {
        "description": "Analyze IAM policy changes",

        "requirements": [
            EvidenceRequirement("event_time", "cloudtrail", "Event timestamp", 10),
            EvidenceRequirement("actor", "cloudtrail", "Identity responsible", 10),
            EvidenceRequirement("event_name", "cloudtrail", "Policy action", 10),
            EvidenceRequirement("policy_arn", "cloudtrail", "Affected policy", 10),
            EvidenceRequirement("source_ip", "cloudtrail", "Source IP address", 8),
            EvidenceRequirement("old_policy", "config", "Previous policy", 10),
            EvidenceRequirement("new_policy", "config", "Updated policy", 10)
        ]
    }
}


def get_scenario(scenario_name):
    return SCENARIOS.get(scenario_name)

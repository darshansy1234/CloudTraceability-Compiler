
import boto3
import json


class CloudTrailCollector:

    def __init__(self, profile_name="ctc-readonly",
                 region_name="ap-south-1"):

        session = boto3.Session(
            profile_name=profile_name,
            region_name=region_name
        )

        self.client = session.client("cloudtrail")

    def collect_s3_policy_events(self):

        all_events = []

        for event_name in ["PutBucketPolicy", "DeleteBucketPolicy"]:

            response = self.client.lookup_events(
                LookupAttributes=[
                    {
                        "AttributeKey": "EventName",
                        "AttributeValue": event_name
                    }
                ],
                MaxResults=50
            )

            for event in response.get("Events", []):

                details = json.loads(event["CloudTrailEvent"])

                identity = details.get("userIdentity", {})
                request = details.get("requestParameters") or {}

                all_events.append({
                    "event_time": event.get("EventTime"),
                    "actor": (
                        identity.get("arn")
                        or event.get("Username")
                        or "Unknown"
                    ),
                    "event_name": details.get("eventName"),
                    "bucket_name": request.get("bucketName"),
                    "source_ip": details.get("sourceIPAddress")
                })

        return all_events


if __name__ == "__main__":

    collector = CloudTrailCollector()
    events = collector.collect_s3_policy_events()

    print("\n========== S3 POLICY EVENTS ==========")
    print(f"Events found: {len(events)}")

    for event in events:
        print(event)

    print("======================================")

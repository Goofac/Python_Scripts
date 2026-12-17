import csv

import boto3
from botocore.exceptions import ClientError


def fetch_running_instances():
       
    print("Fetching live instances...")
    ec2 = boto3.client("ec2")
    try:
        response = ec2.describe_instances(
            Filters=[
                {"Name": "instance-state-name", "Values": ["running"]}
            ]
        )
    except ClientError as error:
        print(f"Error describing instances: {error}")
        return
    target_servers = []
    for reservation in response["Reservations"]:
        for instance in reservation["Instances"]:
            instance_id = instance.get("InstanceId")
            state = instance.get("State").get("Name")
            tags = {tag["Key"]: tag["Value"] for tag in instance.get("Tags", [])}
            name = tags.get("Name")
            if state == "running":
                target_servers.append({"Instance_ID": instance_id, "Name": name})
    if not target_servers:
        print(f"Connected successfully! {len(target_servers)} running servers found.")
        return
    try:
        with open("live_servers_report.csv", "w", newline="") as csv_file:
            colunms = ["Instance_ID", "Name"]
            writer = csv.DictWriter(csv_file, fieldnames=colunms)
            writer.writeheader()
            writer.writerows(target_servers)
            print(f"Success! {len(target_servers)} running servers saved in 'live_servers_report.csv'")
    except ClientError as error:
        print(f"Error occurred {error}")
        return

fetch_running_instances()

























































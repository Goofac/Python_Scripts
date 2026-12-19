import time

import boto3
from botocore.exceptions import ClientError, WaiterError


def start_stopped_dev_servers():
    ec2 = boto3.client("ec2")
    print("Fetching stopped server(s)...")

    time.sleep(5)

    try:
        response = ec2.describe_instances(
            Filters=[
                {"Name": "instance-state-name", "Values": ["stopped"]},
                {"Name": "tag:Environment", "Values": ["Dev"]}
            ]
        )    
    except ClientError as error:
        print(f"Error describing instances: {error}")
        return
    target_servers = []

    time.sleep(5)

    for reservation in response["Reservations"]:
        for instance in reservation["Instances"]:
            state = instance.get("State", {}).get("Name")
            tags = {tag["Key"]: tag["Value"] for tag in instance.get("Tags", [])}
            env = tags.get("Environment", "Unknown Environment")
            if state == "stopped" and env == "Dev":
                target_servers.append(instance["InstanceId"])
    if not target_servers:
        print(f"{len(target_servers)} stopped server(s) found, nothing to start.")
        return
    print(f"{len(target_servers)} stopped server(s) found to start.")

    time.sleep(5)

    try:
        ec2.start_instances(InstanceIds=target_servers)
        print(f"Starting {len(target_servers)} stopped server(s)...")
    except ClientError as error:
        print(f"Error: {error}")

    time.sleep(5)
    
    try:
        waiter = ec2.get_waiter("instance_running")
        waiter.wait(InstanceIds=target_servers)
        print(f"Successfully start {len(target_servers)} stopped server(s).")
    except WaiterError as error:
        print(f"Error waiting for server(s): {error}")
start_stopped_dev_servers()
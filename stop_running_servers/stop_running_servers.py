import time

import boto3
from botocore.exceptions import ClientError, WaiterError


def stop_running_dev_servers():

    # Call the AWS API client
    ec2 = boto3.client("ec2")

    print("Fetching live server(s)...")

    time.sleep(5)

    # Describe and filter the instances on the server side.
    try:
        response = ec2.describe_instances(
            Filters=[
                {"Name": "instance-state-name", "Values": ["running"]},
            ]
        )
    except ClientError as error:
        print(f"Error describing instance(s): {error}")
        return

    # Empty list to store the filtered instances 
    target_servers = []

    time.sleep(5)

    # Extract the details of the filtered instances and load them onto the empty list
    for reservation in response["Reservations"]:
        for instance in reservation["Instances"]:
            state = instance.get("State", {}).get("Name")
            if state == "running":
                target_servers.append(instance["InstanceId"])

    # Display a message to the user if there are no running servers found
    if not target_servers:
        print(f"Connected Successfully! {len(target_servers)} running server(s) found, nothing to stop.")
        return

    # Display a message to the user if there are running servers found
    print(f"{len(target_servers)} running server(s) found to stop.")

    time.sleep(5)

    # Initiate the actuall stop command
    try:
        ec2.stop_instances(InstanceIds=target_servers)
        print(f"Stoping {len(target_servers)} running server(s)...")
    except ClientError as error:
        print(f"Error occurred while trying to stop server(s): {error}")
        return
    
    time.sleep(5)

    # Wait for the instances to reach the desired state, then display a message
    try:
        waiter = ec2.get_waiter("instance_stopped")
        waiter.wait(InstanceIds=target_servers)
        print(f"Successfully stopped {len(target_servers)} running server(s).")
    except WaiterError as error:
        print(f"Error occurred while waiting for server(s): {error}")
        return

stop_running_dev_servers()
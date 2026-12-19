import csv
import json


def filter_dev_servers():
    target_servers = []
    try:
        with open("Dummy-servers/servers.json", "r") as file:
            servers = json.load(file)
    except FileNotFoundError as error:
        print(f"{error}")
        return
    for server in servers:
        state = server["State"]
        env = server["Tags"]["Environment"]
        if state == "running" and env == "Dev":
            target_servers.append({
                "Instance_ID": server["InstanceId"],
                "Name": server["Tags"]["Name"]
            })
    try:
        with open("dev_report.csv", "w", newline="") as csv_file:
            columns = ["Instance_ID", "Name"]
            writer = csv.DictWriter(csv_file, fieldnames=columns)
            writer.writeheader()
            writer.writerows(target_servers)
        print("\nSuccess! result saved in 'dev_report.csv'\n")
    except csv.Error as error:
        print(f"{error}")
        return 

filter_dev_servers()
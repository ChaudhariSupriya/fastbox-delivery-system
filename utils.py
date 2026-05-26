import json
import math
import csv


def load_json(file_path):
    """
    Load JSON data from file
    """
    with open(file_path, "r") as file:
        return json.load(file)


def normalize_data(data):
    """
    Supports both dictionary and list JSON formats
    """

    # Warehouses
    if isinstance(data["warehouses"], list):
        warehouses = {
            w["id"]: w["location"]
            for w in data["warehouses"]
        }
    else:
        warehouses = data["warehouses"]

    # Agents
    if isinstance(data["agents"], list):
        agents = {
            a["id"]: a["location"]
            for a in data["agents"]
        }
    else:
        agents = data["agents"]

    # Packages
    packages = []

    for p in data["packages"]:

        warehouse_key = (
            p.get("warehouse")
            or p.get("warehouse_id")
        )

        packages.append({
            "id": p["id"],
            "warehouse": warehouse_key,
            "destination": p["destination"]
        })

    return warehouses, agents, packages


def calculate_distance(point1, point2):
    """
    Calculate Euclidean distance
    """

    return math.sqrt(
        (point2[0] - point1[0]) ** 2 +
        (point2[1] - point1[1]) ** 2
    )


def find_nearest_agent(warehouse_location, agents):
    """
    Find nearest available agent
    """

    sorted_agents = sorted(agents.keys())

    nearest_agent = min(
        sorted_agents,
        key=lambda agent:
        calculate_distance(
            agents[agent],
            warehouse_location
        )
    )

    return nearest_agent


def save_report(report, output_path):
    """
    Save report as JSON
    """

    with open(output_path, "w") as file:
        json.dump(report, file, indent=4)


def export_csv(report, output_path):
    """
    Export agent performance to CSV
    """

    with open(output_path, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Agent",
            "Packages Delivered",
            "Total Distance",
            "Efficiency"
        ])

        for agent, details in report.items():

            if agent == "best_agent":
                continue

            writer.writerow([
                agent,
                details["packages_delivered"],
                details["total_distance"],
                details["efficiency"]
            ])
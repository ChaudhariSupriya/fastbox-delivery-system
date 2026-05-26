import sys

from utils import (
    load_json,
    normalize_data,
    calculate_distance,
    find_nearest_agent,
    save_report,
    export_csv
)


def main():

    # Check command line argument
    if len(sys.argv) < 2:
        print("Usage: python main.py <json_file_path>")
        return

    input_file = sys.argv[1]

    try:

        # Load JSON data from file
        data = load_json(input_file)

        # Convert JSON into common structure
        warehouses, agents, packages = normalize_data(data)

        # Report dictionary
        report = {}

        # Initialize report for each agent
        for agent in agents.keys():

            report[agent] = {
                "packages_delivered": 0,
                "total_distance": 0
            }

        print("\n====================================")
        print("FASTBOX DELIVERY SYSTEM")
        print("====================================\n")

        print("Processing Packages...\n")

        # Process each package one by one
        for package in packages:

            package_id = package["id"]
            warehouse_id = package["warehouse"]
            destination = package["destination"]

            # Skip invalid warehouse references
            if warehouse_id not in warehouses:

                print(f"Skipping {package_id} - Invalid warehouse")
                continue

            warehouse_location = warehouses[warehouse_id]

            # Find nearest agent to warehouse
            nearest_agent = find_nearest_agent(
                warehouse_location,
                agents
            )

            # Current agent position
            agent_location = agents[nearest_agent]

            # Calculate total travel distance
            # Agent -> Warehouse -> Destination

            distance_to_warehouse = calculate_distance(
                agent_location,
                warehouse_location
            )

            warehouse_to_destination = calculate_distance(
                warehouse_location,
                destination
            )

            total_trip_distance = (
                distance_to_warehouse +
                warehouse_to_destination
            )

            # Update report statistics
            report[nearest_agent]["packages_delivered"] += 1

            report[nearest_agent]["total_distance"] += (
                total_trip_distance
            )

            # Update agent position after delivery
            # to simulate real-world movement
            agents[nearest_agent] = destination

            print(
                f"{package_id} assigned to {nearest_agent}"
            )

        print("\n====================================")
        print("DELIVERY REPORT")
        print("====================================\n")

        # Efficiency calculation
        best_agent = None
        best_efficiency = float("inf")

        for agent, details in report.items():

            packages_delivered = details["packages_delivered"]

            if packages_delivered > 0:

                total_distance = details["total_distance"]

                # Efficiency = average distance
                # traveled per package
                efficiency = (
                    total_distance /
                    packages_delivered
                )

                details["total_distance"] = round(
                    total_distance,
                    2
                )

                details["efficiency"] = round(
                    efficiency,
                    2
                )

                # Best agent logic
                if efficiency < best_efficiency:

                    best_efficiency = efficiency
                    best_agent = agent

            else:

                details["efficiency"] = 0

            print(f"{agent}")

            print(
                f"Packages Delivered: "
                f"{details['packages_delivered']}"
            )

            print(
                f"Total Distance: "
                f"{details['total_distance']}"
            )

            print(
                f"Efficiency: "
                f"{details['efficiency']}"
            )

            print()

        # Add best agent
        report["best_agent"] = best_agent

        print("====================================")
        print(f"BEST AGENT: {best_agent}")
        print("====================================\n")

        # Validate package count

        total_delivered = sum(
            details["packages_delivered"]
            for agent, details in report.items()
            if agent != "best_agent"
        )

        expected_packages = len(packages)

        print(f"Expected Packages : {expected_packages}")
        print(f"Delivered Packages: {total_delivered}")

        if total_delivered == expected_packages:
            print("All packages delivered successfully!")
        else:
            print("Package delivery mismatch detected!")

        # Save final report as JSON
        save_report(
            report,
            "output/report.json"
        )

        # Export agent performance to CSV
        export_csv(
            report,
            "output/top_agent.csv"
        )

        print("\nReport saved successfully!")
        print("CSV exported successfully!")

    except Exception as error:

        print("\nError occurred:")
        print(error)


if __name__ == "__main__":
    main()
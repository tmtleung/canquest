from data import build_graph
from algorithms import (
    bfs_find_opportunities,
    dijkstra_shortest_path,
    reconstruct_path,
)


def main():
    graph = build_graph()

    print("\nWelcome to CanQuest!")
    print("Urban aluminum opportunity explorer\n")

    hubs = [v for v in graph.vertices.values() if v.node_type == "hub"]

    while True:
        print("Available starting locations:\n")
        for i, hub in enumerate(hubs, 1):
            print(f"{i}. {hub.value}")
        print("0. Exit")

        try:
            choice = int(input("\nChoose a starting location (number): "))
        except ValueError:
            print("\nInvalid selection. Please try again.\n")
            continue

        if choice == 0:
            print("\nThanks for using CanQuest. Stay resourceful!\n")
            break

        if choice < 1 or choice > len(hubs):
            print("\nInvalid selection. Please try again.\n")
            continue

        start_vertex = hubs[choice - 1]
        start_location = start_vertex.value

        print(f"\nScanning from {start_location}...\n")

        results = bfs_find_opportunities(graph, start_location)

        if not results:
            print("No recycling opportunities found nearby.\n")
            continue

        distances, previous = dijkstra_shortest_path(graph, start_location)

        results = sorted(results, key=lambda r: distances[r.value])

        print("\nNearby recycling bins:\n")

        for r in results:
            distance = distances[r.value]
            path = reconstruct_path(previous, start_vertex, r)
            route = " → ".join(path) if path else "Route unavailable"

            print(f"• {r.value} — {distance:.2f} miles away")
            print(f"  Route: {route}\n")


if __name__ == "__main__":
    main()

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

    while True:

        print("\nAvailable starting locations:\n")

        hubs = []

        for vertex in graph.vertices.values():
            if vertex.node_type == "hub":
                hubs.append(vertex)

        for i, hub in enumerate(hubs, 1):
            print(f"{i}. {hub.value}")

        print("0. Exit")

        try:
            choice = int(input("\nChoose a starting location (number): "))

            if choice == 0:
                print("\nThanks for using CanQuest. Stay resourceful!\n")
                break

            start_vertex = hubs[choice - 1]
            start_location = start_vertex.value

        except (ValueError, IndexError):
            print("\nInvalid selection. Please try again.\n")
            continue

        results = bfs_find_opportunities(graph, start_location)

        distances, previous = dijkstra_shortest_path(graph, start_location)

        results = sorted(results, key=lambda r: distances[r])

        print("\nScanning nearby recycling bins...\n")

        for r in results:
            distance = distances[r]

            path = reconstruct_path(previous, start_vertex, r)

            route = " → ".join([v.value for v in path])

            print(f"• {r.value} — {distance:.2f} miles away")
            print(f"  Route: {route}\n")


if __name__ == "__main__":
    main()

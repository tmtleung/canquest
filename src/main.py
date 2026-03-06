from data import build_graph
from algorithms import bfs_find_opportunities


def main():
    graph = build_graph()

    print("\n Welcome to CanQuest!")
    print("Urban aluminum opportunity explorer\n")

    print("Available starting locations:")

    hubs = []

    for vertex in graph.vertices.values():
        if vertex.node_type == "hub":
            hubs.append(vertex)

    for i, hub in enumerate(hubs, 1):
        print(f"{i}. {hub.value}")

    choice = int(input("\nChoose a starting location (number): "))

    start_location = hubs[choice - 1].value

    results = bfs_find_opportunities(graph, start_location)

    print("\nScanning nearby aluminum zones...\n")

    for r in results:
        print(f"• {r.value}")


if __name__ == "__main__":
    main()

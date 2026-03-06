from collections import deque
import heapq


def bfs_find_opportunities(graph, start_value):
    visited = set()
    queue = deque()

    start_vertex = graph.vertices.get(start_value)

    if not start_vertex:
        return []

    queue.append(start_vertex)
    visited.add(start_vertex)

    opportunities = []

    while queue:
        current = queue.popleft()

        for neighbor in current.edges:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

                if neighbor.node_type == "opportunity":
                    opportunities.append(neighbor)

    return opportunities


def dijkstra_shortest_path(graph, start_value):
    distances = {vertex: float("inf") for vertex in graph.vertices.values()}
    previous = {}

    start_vertex = graph.vertices.get(start_value)

    if not start_vertex:
        return {}, {}

    distances[start_vertex] = 0

    pq = [(0, start_vertex)]

    while pq:
        current_distance, current_vertex = heapq.heappop(pq)

        # Skip outdated queue entries
        if current_distance > distances[current_vertex]:
            continue

        for neighbor, weight in current_vertex.edges.items():
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_vertex
                heapq.heappush(pq, (distance, neighbor))

    return distances, previous


def reconstruct_path(previous, start_vertex, target_vertex):
    path = []
    current = target_vertex

    while current != start_vertex:
        path.append(current)
        current = previous.get(current)

        if current is None:
            return []

    path.append(start_vertex)
    path.reverse()

    return path

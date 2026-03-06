from collections import deque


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

from collections import deque
import heapq
import math


def bfs_find_opportunities(graph, start_value):
    visited = set()
    queue = deque()

    start_vertex = graph.vertices.get(start_value)
    if not start_vertex:
        return []

    visited.add(start_vertex.value)
    queue.append(start_vertex)

    opportunities = []

    while queue:
        current = queue.popleft()

        for neighbor in current.edges.keys():
            if neighbor.value not in visited:
                visited.add(neighbor.value)
                queue.append(neighbor)

                if neighbor.node_type == "opportunity":
                    opportunities.append(neighbor)

    return opportunities


def dijkstra_shortest_path(graph, start_value):
    if start_value not in graph.vertices:
        return {}, {}

    distances = {name: float("inf") for name in graph.vertices.keys()}
    previous = {}

    distances[start_value] = 0.0
    pq = [(0.0, start_value)]

    while pq:
        current_distance, current_name = heapq.heappop(pq)

        if current_distance > distances[current_name]:
            continue

        current_vertex = graph.vertices[current_name]

        for neighbor, weight in current_vertex.edges.items():
            neighbor_name = neighbor.value
            new_distance = current_distance + weight

            if new_distance < distances[neighbor_name]:
                distances[neighbor_name] = new_distance
                previous[neighbor_name] = current_name
                heapq.heappush(pq, (new_distance, neighbor_name))

    return distances, previous


def reconstruct_path(previous, start_vertex, target_vertex):
    start_name = start_vertex.value
    target_name = target_vertex.value

    path = [target_name]
    current = target_name

    while current != start_name:
        current = previous.get(current)
        if current is None:
            return []
        path.append(current)

    path.reverse()
    return path


def heuristic(a, b):
    """Euclidean distance heuristic for A*"""
    return math.sqrt((a.x - b.x) ** 2 + (a.y - b.y) ** 2)


def a_star_search(graph, start_value, goal_value):
    if start_value not in graph.vertices or goal_value not in graph.vertices:
        return {}, {}

    start_vertex = graph.vertices[start_value]
    goal_vertex = graph.vertices[goal_value]

    open_set = [(0, start_value)]

    came_from = {}

    g_score = {name: float("inf") for name in graph.vertices}
    g_score[start_value] = 0

    f_score = {name: float("inf") for name in graph.vertices}
    f_score[start_value] = heuristic(start_vertex, goal_vertex)

    while open_set:

        current_f, current_name = heapq.heappop(open_set)

        if current_name == goal_value:
            return came_from, g_score

        current_vertex = graph.vertices[current_name]

        for neighbor, weight in current_vertex.edges.items():

            neighbor_name = neighbor.value
            tentative_g = g_score[current_name] + weight

            if tentative_g < g_score[neighbor_name]:

                came_from[neighbor_name] = current_name
                g_score[neighbor_name] = tentative_g

                f_score[neighbor_name] = tentative_g + heuristic(neighbor, goal_vertex)

                heapq.heappush(open_set, (f_score[neighbor_name], neighbor_name))

    return {}, g_score
